from pinecone import Pinecone, ServerlessSpec
from config.settings import PINECONE_API_KEY, PINECONE_INDEX

pc = Pinecone(api_key=PINECONE_API_KEY)

# ✅ Create index if it doesn't exist
existing_indexes = [index.name for index in pc.list_indexes()]

if PINECONE_INDEX not in existing_indexes:
    print(f"Creating Pinecone index: {PINECONE_INDEX}")

    pc.create_index(
        name=PINECONE_INDEX,
        dimension=1024,  # Cohere embedding size
        metric="cosine",
        spec=ServerlessSpec(
            cloud="aws",
            region="us-east-1"
        )
    )

# ✅ Connect to index
index = pc.Index(PINECONE_INDEX)


def upsert_vectors(vectors):
    index.upsert(vectors=vectors)


def query_vectors(vector, top_k=10):
    return index.query(
        vector=vector,
        top_k=top_k,
        include_metadata=True
    )