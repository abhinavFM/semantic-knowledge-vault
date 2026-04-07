from langchain_google_genai import ChatGoogleGenerativeAI
from config.settings import GOOGLE_API_KEY

def get_llm():
    # model_name = 'gemini-2.0-flash'
    model_name = "gemini-1.5-flash-latest"
    return ChatGoogleGenerativeAI(model=model_name, google_api_key=GOOGLE_API_KEY)
