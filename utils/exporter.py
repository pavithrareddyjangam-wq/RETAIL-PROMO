# utils/exporter.py

import pandas as pd

def export_to_csv(results):
    df = pd.DataFrame(results)
    df.to_csv("generated_promotions.csv", index=False)