import os
from google import genai

genai_client = genai.Client(
    api_key=os.getenv('GEMINI_API_KEY')
)


user_input = input("Ask Gemini..? ")

genai_response = genai_client.models.generate_content(
    model='gemini-3.1-flash-lite',
    contents=user_input
)

print(f"{genai_response.text}")