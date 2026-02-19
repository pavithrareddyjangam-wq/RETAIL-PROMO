# create_index.py

from embeddings.vector_store import create_vector_store

brand_texts = [
    "Our brand voice is friendly, youthful and energetic.",
    "We focus on value driven messaging for budget customers.",
    "Premium buyers prefer luxury and exclusivity tone.",
    "Frequent buyers respond well to loyalty rewards."
]

create_vector_store(brand_texts)

print("Vector store created successfully!")