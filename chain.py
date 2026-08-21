from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.runnables import RunnableLambda
from pydantic import BaseModel, Field
from typing import List, Optional

from llm import llm
from prompt import prompt
from parse_output_to_json import parse_output_to_json, json


class RizzInput(BaseModel):
    description: str = Field(default="")
    response_type: str = Field(default="Flirty")
    image_base64: Optional[str] = Field(default=None)
    image_url: Optional[str] = Field(default=None)
    image: Optional[str] = Field(default=None)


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

    if cleaned.startswith("iVBOR"):
        return f"data:image/png;base64,{cleaned}"

    if cleaned.startswith("/9j/"):
        return f"data:image/jpeg;base64,{cleaned}"

    return cleaned


def _build_messages(inputs):
    if isinstance(inputs, BaseModel):
        inputs = inputs.model_dump()

    description = str(inputs.get("description", "")).strip()
    response_type = str(inputs.get("response_type", "") or "Flirty").strip() or "Flirty"
    image_value = _normalize_image_value(
        inputs.get("image")
        or inputs.get("image_base64")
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

    system_message = SystemMessage(content="You are Rizzler, a respectful, context-aware chat reply writer.")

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


chain = RunnableLambda(_invoke_rizz).with_types(input_type=RizzInput, output_type=List[str])

if __name__ == "__main__":
    response = chain.invoke(
        {
            "description": "Aditi is a cute girl from Kolkata; she is witty and loves memes.",
            "response_type": "Funny, Flirty, Desi",
            "image": None,
        }
    )

    print(json.dumps(response))
