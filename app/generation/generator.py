from app.generation.llm import get_llm
from app.generation.prompt import build_prompt

llm = get_llm()

def generate(query, context):
    prompt = build_prompt(context, query)
    response = llm.invoke(prompt)
    return response.content
