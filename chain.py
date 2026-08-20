from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.runnables import RunnableLambda

from llm import llm
from prompt import prompt
from parse_output_to_json import parse_output_to_json, json


def _normalize_image_value(value):
    if value is None or value == "":
        return None

    if isinstance(value, (list, tuple)):
        value = value[0] if value else None

    if isinstance(value, dict):
        if "url" in value:
            value = value["url"]
        elif "base64" in value:
            value = value["base64"]
        else:
            return None

    if not isinstance(value, str):
        return None

    cleaned = value.strip()
    if not cleaned:
        return None

    if cleaned.startswith("http://") or cleaned.startswith("https://") or cleaned.startswith("data:image/"):
        return cleaned

    if cleaned.startswith("iVBOR") or cleaned.startswith("/9j/"):
        return f"data:image/png;base64,{cleaned}"

    return cleaned


def _build_messages(inputs):
    description = str(inputs.get("description", "")).strip()
    response_type = str(inputs.get("response_type", "")).strip()
    image_value = _normalize_image_value(
        inputs.get("image")
        or inputs.get("image_url")
        or inputs.get("imageUrl")
    )

    image_context = "No image provided. Use only the description text as context." if not image_value else (
        "An image/screenshot is provided. Read the screenshot conversation carefully and reply to what she actually said."
    )

    formatted = prompt.format(
        description=description,
        response_type=response_type,
        image_context=image_context,
    )

    system_message = SystemMessage(content="You are Rizzler, a pickup-line and flirt generator that reads the real conversation context when an image is provided.")

    if image_value:
        return [
            system_message,
            HumanMessage(
                content=[
                    {"type": "text", "text": formatted},
                    {"type": "image_url", "image_url": {"url": image_value}},
                ]
            ),
        ]

    return [
        system_message,
        HumanMessage(content=formatted),
    ]


def _invoke_rizz(inputs):
    messages = _build_messages(inputs)
    response = llm.invoke(messages)
    return parse_output_to_json(response.content if hasattr(response, "content") else response)


chain = RunnableLambda(_invoke_rizz)

if __name__ == "__main__":
    response = chain.invoke(
        {
            "description": "Aditi is a cute girl from Kolkata; she is witty and loves memes.",
            "response_type": "Funny, Flirty, Desi",
            "image": None,
        }
    )

    print(json.dumps(response))
