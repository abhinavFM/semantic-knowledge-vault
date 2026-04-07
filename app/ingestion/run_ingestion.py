from app.ingestion.pdf_loader import load_pdf
from app.ingestion.chunking import split_docs
from app.embeddings.cohere_embeddings import get_embeddings
from app.embeddings.pinecone_store import upsert_vectors

embeddings = get_embeddings()

def ingest_pdf(file_path):
    docs = load_pdf(file_path)
    chunks = split_docs(docs)

    vectors = []
    for i, chunk in enumerate(chunks):
        vectors.append({
            "id": f"pdf-{i}",
            "values": embeddings.embed_query(chunk.page_content),
            "metadata": {
                "text": chunk.page_content,
                "source": file_path,
                "type": "pdf"
            }
        })

    upsert_vectors(vectors)
    print("Ingestion complete!")

if __name__ == "__main__":
    ingest_pdf("data/pdf/usig_sports_rules_-_cricket.pdf")
