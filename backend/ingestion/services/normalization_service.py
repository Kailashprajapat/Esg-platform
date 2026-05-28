def normalize_unit(value, unit):
    if unit == "L":
        return value, "liters"
    if unit == "KG":
        return value, "kg"
    if unit == "MWh":
        return value, unit