import json
import re


def _content_to_text(response):
    text = response.content if hasattr(response, "content") else response
    if isinstance(text, str):
        return text
    if isinstance(text, list):
        return "\n".join(
            item.get("text", "") if isinstance(item, dict) else str(item)
            for item in text
        )
    return str(text)


def _json_candidate(text):
    fenced = re.search(r"```(?:json)?\s*(.*?)\s*```", text, re.IGNORECASE | re.DOTALL)
    if fenced:
        try:
            return json.loads(fenced.group(1).strip())
        except json.JSONDecodeError as error:
            raise ValueError("The model returned an invalid JSON code block.") from error

    decoder = json.JSONDecoder()
    for index, character in enumerate(text):
        if character not in "[{":
            continue
        try:
            value, _ = decoder.raw_decode(text[index:])
            return value
        except json.JSONDecodeError:
            continue
    raise ValueError("The model did not return valid JSON.")

def parse_output_to_json(response):
    value = _json_candidate(_content_to_text(response).strip())
    if isinstance(value, dict):
        value = value.get("responses", value.get("lines", value.get("replies")))

    if not isinstance(value, list) or not all(isinstance(line, str) for line in value):
        raise ValueError("The model JSON must contain an array of response strings.")

    return [line.strip() for line in value if line.strip()]