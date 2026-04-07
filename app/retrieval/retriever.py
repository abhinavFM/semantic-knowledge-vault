from app.embeddings.cohere_embeddings import get_embeddings
from app.embeddings.pinecone_store import query_vectors

embeddings = get_embeddings()

def retrieve(query):
    vector = embeddings.embed_query(query)
    return query_vectors(vector)
