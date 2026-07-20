import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def extract_prescription(image_path: str):

    file = client.files.upload(
        file=image_path
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=[
            file,
            """
You are an expert medical prescription reader.

Extract the prescription.

Return ONLY valid JSON.

{
    "patient": {
        "name": "",
        "age": "",
        "sex": ""
    },

    "medicines": [
        {
            "name": "",
            "strength": "",
            "dosage": "",
            "frequency": "",
            "duration": "",
            "instructions": ""
        }
    ]
}
"""
        ]
    )

    return response.text