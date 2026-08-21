import json
import re


def content_to_text(response):
    text = response.content if hasattr(response, "content") else response

    if isinstance(text, str):
        return text

    if isinstance(text, list):
        return "\n".join(
            item.get("text", "") if isinstance(item, dict) else str(item)
            for item in text
        )

    return str(text)


def extract_json(text):
    fenced = re.search(
        r"```(?:json)?\s*(.*?)\s*```",
        text,
        re.IGNORECASE | re.DOTALL,
    )

    if fenced:
        text = fenced.group(1)

    decoder = json.JSONDecoder()

    for i, ch in enumerate(text):
        if ch in "[{":
            try:
                value, _ = decoder.raw_decode(text[i:])
                return value
            except json.JSONDecodeError:
                continue

    return None


def parse_output_to_json(response):
    text = content_to_text(response).strip()
    value = extract_json(text)

    if isinstance(value, dict):
        for key in ("responses", "replies", "lines", "options"):
            if isinstance(value.get(key), list):
                value = value[key]
                break
        else:
            raise ValueError("JSON object missing an array of responses.")

    if not isinstance(value, list):
        raise ValueError("Could not find a JSON array in the model output.")

    lines = [str(x).strip() for x in value if str(x).strip()]

    if not lines:
        raise ValueError("The model returned an empty list.")

    return lines