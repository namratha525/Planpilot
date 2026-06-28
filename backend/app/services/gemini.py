import google.generativeai as genai
import os
import json

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.0-flash")


def chat_with_gemini(prompt: str, system_instruction: str = "") -> str:
    full_prompt = f"{system_instruction}\n\n{prompt}" if system_instruction else prompt
    response = model.generate_content(full_prompt)
    return response.text


def chat_with_gemini_json(prompt: str, system_instruction: str = "") -> dict:
    full_prompt = f"{system_instruction}\n\nRespond ONLY with valid JSON, no markdown.\n\n{prompt}"
    response = model.generate_content(full_prompt)
    text = response.text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1].rsplit("```", 1)[0]
    return json.loads(text)
