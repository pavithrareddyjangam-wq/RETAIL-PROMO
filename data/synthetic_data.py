# data/synthetic_data.py

import pandas as pd
import random

def generate_customers(n=50):
    segments = ["Budget Shopper", "Premium Buyer", "Frequent Buyer", "Occasional Buyer"]
    
    data = []
    for i in range(n):
        data.append({
            "customer_id": i,
            "age": random.randint(18, 60),
            "segment": random.choice(segments),
            "preferred_category": random.choice(["Electronics", "Fashion", "Home", "Beauty"]),
            "avg_purchase_value": random.randint(500, 10000)
        })
    
    df = pd.DataFrame(data)
    df.to_csv("data/customers.csv", index=False)
    return df

def generate_products():
    products = [
        {"product_id": 1, "name": "Wireless Earbuds", "category": "Electronics", "price": 2999},
        {"product_id": 2, "name": "Luxury Watch", "category": "Fashion", "price": 14999},
        {"product_id": 3, "name": "Air Fryer", "category": "Home", "price": 4999}
    ]
    df = pd.DataFrame(products)
    df.to_csv("data/products.csv", index=False)
    return df