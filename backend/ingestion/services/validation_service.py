def validate_record(record):
    
    errors = []
    
    if record.get("quantity",1)<=0:
        errors.append("Quantity must be positive")
        return errors