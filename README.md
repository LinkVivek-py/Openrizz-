
# OpenRizz API Documentation

## Overview
OpenRizz is a simple API that provides pickup lines and flirt lines. It allows you to generate a response based on the input provided.

## Usage

### HTTP Request

*   **Method:** `POST`
*   **URL:** `http://localhost:8000/rizz/invoke`
*   **Headers:** `Content-Type: application/json`
*   **Body:** A JSON object with the following structure:
```json
{
    "input": {
        "description": "Your pickup line or flirt line",
        "response_type": "Funny, Flirty, Seductive"
    }
}
```
### Examples

#### curl
```bash
curl --location --request POST 'http://localhost:8000/rizz/invoke' \
     --header 'Content-Type: application/json' \
     --data-raw '{
        "input" : {
          "description":"Her name is Shreya. She looks cute and has a Heart of Gold (metaphor)!",
          "response_type":"Funny, Flirty, Seductive"
     }'
```
#### Python
```python
import requests

url = "http://localhost:8000/rizz/invoke"

payload = "{\"input\": {\"description\": \"Her name is Shreya. She looks cute and has a Heart of Gold (metaphor)!\",\"response_type\": \"Funny, Flirty, Seductive\"}}"
headers = { 'Content-Type': 'application/json' }
response = requests.request("POST", url, headers=headers, data=payload)
```
#### Go
```go
package main

import (
	"fmt"
	"io"
	"log"
	"net/http"
	"strings"
)

func main() {
	client := &http.Client{}
	var data = strings.NewReader(`{
        "input" : {
          "description":"Her name is Shreya. She looks cute and has a Heart of Gold (metaphor)!",
          "response_type":"Funny, Flirty, Seductive"}
     }`)
	req, err := http.NewRequest("POST", "http://localhost:8000/rizz/invoke", data)
	if err != nil {
		log.Fatal(err)
	}
	req.Header.Set("Content-Type", "application/json")
	resp, err := client.Do(req)
	if err != nil {
		log.Fatal(err)
	}
	defer resp.Body.Close()
	bodyText, err := io.ReadAll(resp.Body)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Printf("%s\n", bodyText)
}
```
#### JavaScript
```javascript
fetch('http://localhost:8000/rizz/invoke', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    'input': {
      'description': 'Her name is Shreya. She looks cute and has a Heart of Gold (metaphor)!',
      'response_type': 'Funny, Flirty, Seductive'
    }
  })
});
```
### Response
The API will return a response based on the input provided. The response will be in the same format as the input.

# OpenRizz

OpenRizz is an AI-powered reply generator for real conversations. Paste a chat screenshot or describe the situation, choose a vibe, and generate three context-aware flirty, funny, or seductive reply options.

## Features

- Reads chat screenshots to understand conversation context, tone, and the latest message.
- Accepts text descriptions when no screenshot is available.
- Generates three personalized reply options.
- Supports Funny, Flirty, Seductive, and Hinglish/Desi vibes.
- Includes a responsive single-page web interface with image upload and paste support.
- Provides a FastAPI endpoint at `/rizz/invoke`.

## Tech Stack

- Python
- FastAPI
- LangChain and LangServe
- Groq API
- `qwen/qwen3.6-27b` multimodal model
- Vanilla HTML, CSS, and JavaScript

## Run Locally

### 1. Create a virtual environment

```powershell
python -m venv .venv
```

### 2. Activate the virtual environment

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

Set your Groq API key in a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key_here
```

### 4. Start the application

```bash
uvicorn app:app --port 8000
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser.

## API Usage

Send a request to `POST /rizz/invoke`:

```json
{
  "input": {
    "description": "She said she loves coffee and has a playful sense of humor.",
    "response_type": "Flirty",
    "image_base64": "data:image/jpeg;base64,..."
  }
}
```

The `image_base64` field is optional. Use `image_url` instead when providing a publicly accessible image URL.

## License

Copyright (C) 2026 LinkVivek-py
