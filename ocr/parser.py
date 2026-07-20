import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def parse_prescription(ocr_text):

    prompt = f"""
You are an expert medical prescription parser.

The OCR text may contain spelling mistakes.

Extract only the information that is reasonably certain.

If a value is missing or unreadable, return null.

Return ONLY valid JSON.

JSON format:

{{
  "patient": {{
    "name": "",
    "age": "",
    "sex": ""
  }},
  "medicines": [
    {{
      "name": "",
      "strength": "",
      "dosage": "",
      "frequency": "",
      "duration": "",
      "instructions": ""
    }}
  ]
}}

OCR TEXT:

{ocr_text}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    return response.text