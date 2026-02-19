# app.py

import streamlit as st
import pandas as pd
from services.promo_generator import generate_promotion
from services.segmentation import segment_customer
from utils.exporter import export_to_csv

st.title("Retail Personalized Promotion Generator")

customers = pd.read_csv("data/customers.csv")
products = pd.read_csv("data/products.csv")

customer_id = st.selectbox("Select Customer", customers["customer_id"])
product_id = st.selectbox("Select Product", products["product_id"])

if st.button("Generate Promotion"):
    
    customer = customers[customers["customer_id"] == customer_id].iloc[0]
    product = products[products["product_id"] == product_id].iloc[0]
    
    result = generate_promotion(customer, product)
    
    st.subheader("Generated Promotion")
    st.write(result)
    
    export_to_csv([{
        "customer_id": customer_id,
        "product_id": product_id,
        "promotion_text": result
    }])
    
    st.success("Saved to CSV!")