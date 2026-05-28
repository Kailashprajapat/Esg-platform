import pandas as pd
def parse_utility_csv(file_path):
    df = pd.read_csv(file_path)
    records = []
    for _, row in df.iterrows():
        records.append({
            "category": "electricity",
            "quantity": row["kwh"],
            "unit": "kwh",
            "billing_start":
                row["billing_start"],
                "billing_end":
                    row["billing_end"],
        })
        return records