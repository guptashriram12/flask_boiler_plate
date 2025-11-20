from google import genai

# client = genai.Client(api_key="AIzaSyDT9Zd50u2Bz4_SK9cdPdweRPIAS3QHb6g")

# response = client.models.generate_content(
#     model="gemini-2.5-flash", contents="Explain how AI works in a few words"
# )
# print(response.text)

GEMINI_API_KEY = "AIzaSyDT9Zd50u2Bz4_SK9cdPdweRPIAS3QHb6g"

def llm_model(query, model_name = "gemini-2.5-flash"):
    client = genai.Client(api_key = GEMINI_API_KEY)
    response = client.models.generate_content(
    model= model_name, contents=query)
    return response.text

query = "Hi, how are you?"
print(llm_model(query=query))