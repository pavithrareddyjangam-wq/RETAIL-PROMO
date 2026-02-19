# services/retrieval.py

brand_texts = {
    "electronics": "Use a modern, tech-savvy, innovation-focused tone.",
    "fashion": "Use trendy, stylish, and aspirational messaging.",
    "grocery": "Focus on freshness, savings, and family value."
}

def retrieve_context(category):
    return brand_texts.get(category.lower(), "Use a persuasive marketing tone.")