from app.retrieval.retriever import retrieve

results = retrieve("What is this document about?")
for r in results['matches'][:3]:
    print(r['metadata']['text'][:300])
