import json
from bs4 import BeautifulSoup

def parse_output_to_json(response):
    text = response.content if hasattr(response, "content") else response

    # Parse HTML and extract code block if present
    html = BeautifulSoup(text, "html.parser")
    code = html.find("code")

    if code is not None:
        text = code.get_text().replace("json\n", "").strip()
    else:
        text = text.strip().strip("`").strip()

    # Remove leading "json" if it exists
    if text.startswith("json"):
        text = text[4:].strip()

    # Convert JSON string to Python object
    data = json.loads(text)

    # Return "responses" key if present, otherwise return the whole object
    return data.get("responses", data)