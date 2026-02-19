# utils/prompt_templates.py

def build_prompt(customer, product, retrieved_context):

    return f"""
You are a retail marketing AI.

Customer Details:
Age: {customer['age']}
Segment: {customer['segment']}
Preferred Category: {customer['preferred_category']}
Avg Purchase Value: {customer['avg_purchase_value']}

Product Details:
Name: {product['name']}
Category: {product['category']}
Price: {product['price']}

Brand Voice Guidelines:
{retrieved_context}

Generate:
1. Email promotional message
2. SMS version (short)
3. Social media caption
4. Provide 2 variations for each
5. Annotate which target segment this suits best.
"""