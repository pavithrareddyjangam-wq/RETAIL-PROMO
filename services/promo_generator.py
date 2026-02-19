# services/promo_generator.py

from config import get_llm
from services.retrieval import retrieve_context
from utils.prompt_templates import build_prompt

llm = get_llm()

def generate_promotion(customer, product):

    # Retrieve brand voice / style context
    retrieved_context = retrieve_context(product["category"])

    # Build structured marketing prompt
    prompt = build_prompt(customer, product, retrieved_context)

    # Generate promotion using LLM
    response = llm.invoke(prompt)

    return response.content