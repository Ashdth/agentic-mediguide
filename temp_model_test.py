import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

models = [
    "gemini-2.0-flash",
    "gemini-2.5-flash",
    "gemini-3.5-flash",
    "gemini-flash-latest"
]

for model in models:

    print("=" * 50)
    print(f"Testing: {model}")

    try:

        response = client.models.generate_content(
            model=model,
            contents="Reply with exactly one word: Hello"
        )

        print("SUCCESS")
        print(response.text)

    except Exception as e:

        print("FAILED")
        print(type(e).__name__)
        print(e)

    print("=" * 50)