from google import genai
from dotenv import load_dotenv
load_dotenv()

import os

API_KEY = os.environ.get('GEMINI_API_KEY')

def llm_model(query, model_name = "gemini-2.5-flash"):
    client = genai.Client(api_key = API_KEY)
    response = client.models.generate_content(
    model= model_name, contents=query)
    return response.text

query = "Hi, how are you?"
print(llm_model(query=query))