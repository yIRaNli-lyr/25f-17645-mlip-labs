print("[DEBUG] hit /api/v1/analyze")
from google import genai
from PIL import Image
import io
import os

# api_key = os.getenv("GEMINI_API_KEY")

# gemini_client = genai.Client(api_key=api_key)

def get_llm_response(image_data: bytes) -> str:
    api_key = os.getenv("GEMINI_API_KEY")
    gemini_client = genai.Client(api_key=api_key)
    print(f"API Key loaded: {bool(os.getenv('GEMINI_API_KEY'))}")

    image = Image.open(io.BytesIO(image_data))
    response = gemini_client.models.generate_content(
    model="gemini-1.5-flash",
    contents=[image, "Tell me about the image"]
)
    return response.text
