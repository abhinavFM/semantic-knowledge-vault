from fastapi import APIRouter
from app.retrieval.retriever import retrieve
from app.generation.generator import generate

router = APIRouter()

@router.get("/ask")
def ask(query: str):
    results = retrieve(query)
    texts = [r['metadata']['text'] for r in results['matches'][:5]]
    context = "\n\n".join(texts)
    answer = generate(query, context)

    return {
        "answer": answer,
        "sources": texts
    }
