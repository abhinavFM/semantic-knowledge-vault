from app.generation.llm import get_llm

llm = get_llm()

def validate(answer, context):
    prompt = f"""
Check if answer is supported by context.

Context:
{context}

Answer:
{answer}

Return VALID or INVALID
"""
    return llm.invoke(prompt).content
