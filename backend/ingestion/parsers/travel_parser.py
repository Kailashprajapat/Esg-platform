import pandas as pd
def parse_travel_csv(file_path):
    df = pd.read_csv(file_path)
    records =[]
    for _, row in df.iterrows():
        records.append({
            "category":
                "business_travel",
                "quantity": 1,
                "unit": "trip",
                "employee": row["employee"],
                "from_airport":
                    row["from_airport"],
                    "to_airport":
                        row["to_airport"],
                        "travel_class":
                        row["class"],
                        
        })
        return records