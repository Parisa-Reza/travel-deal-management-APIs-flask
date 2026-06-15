from database.deals import TravelType

def validate_search_args(args):

    """
    Validates query parameters for search operations.
    Args : dictionary or MultiDict containing the request query strings.
    Returns (True, None) if valid, or (False, error_message) if invalid.
    """

    # empty search
    if not args or all(not str(v).strip() for v in args.values()):
        return False, "query parameters cannot be completely empty."
    
    # travel_type not in enum
    travel_type=args.get("travel_type")
    if travel_type:
        allowed_types = [t.value.lower() for t in TravelType]
        if travel_type.lower() not in allowed_types:
            return False, "invalid travel type"
    
    return True,None