# services/segmentation.py

def segment_customer(customer):
    
    if customer["avg_purchase_value"] > 8000:
        return "High Value Customer"
    
    elif customer["avg_purchase_value"] > 3000:
        return "Mid Value Customer"
    
    else:
        return "Budget Customer"