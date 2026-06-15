from database.deals import TravelType

def validate_filter_args(args):
    """
    Validates the incoming query parameters for budget filtering checks.
    Args: URL query parameters containing min_price and max_price boundaries.
    Returns: A structural tuple  (True, None) if valid, or (False, error_message) if invalid.
    """

    min_price_str= args.get("min_price")
    max_price_str= args.get("max_price")

    if min_price_str :
        try:
            min_price= float(min_price_str)
            if min_price<0 :
                return False, "min_price cannot be (-ve)"
        
        except ValueError:
            # cannot be strings, special symbols or unparseable text entries
            return False, "min_price must be a valid number."

    if max_price_str :
        try:
            max_price=float(max_price_str)
            if max_price<0:
                 return False, "max_price cannot be (-ve)"
        
        except ValueError:
            # cannot be strings, special symbols, or unparseable text entries
            return False, "max_price must be a valid number."
    
    if min_price_str and max_price_str:
        if float(max_price_str) < float(min_price_str):
            return False, "max_price cannot be smaller than min_price."
    
    return True, None