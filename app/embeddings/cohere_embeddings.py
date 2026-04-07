from langchain_cohere import CohereEmbeddings
from config.settings import COHERE_API_KEY

def get_embeddings():
    return CohereEmbeddings(model="embed-english-v3.0", cohere_api_key=COHERE_API_KEY)
