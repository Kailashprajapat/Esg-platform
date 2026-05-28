import pandas as pd
def parse_sap_csv(file_path):
    df = pd.red_csv(file_path)
    records = []
    for _, row in df.iterrows():
        records.append({
            "category": row["Materialgruppe"],
            "quantity": row["Menge"],
            "unit": row["Einheit"],
            "date":
                row["Buchungsdatum"],
                "plant": row["werk"],
        })
        return records
            
        
    