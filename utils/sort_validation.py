from database.deals import TravelType

def validate_sort_args(args):
    """
    Validates incoming query parameters for the deal sorting endpoint.
    Args: URL query string parameters containing sort_by and order metrics.
    Returns: A tuple (True, None) if valid, or (False, error_message) if invalid.
    """

    allowed_sort_fields= ["destination", "price", "platform", "rating", "travel_type"]
    allowed_orders = ["asc","desc"]

    sort_by= args.get("sort_by")
    order=args.get("order")

    if not sort_by :
        return False, "The sort_by parameter is required"
    
    if sort_by.lower() not in allowed_sort_fields:
        return False , f"the sorting field is invald. Allowed fields are: {', '.join(allowed_sort_fields)}."

    if order and order.lower() not in allowed_orders:
        return False , "invalid sorting order. order must either 'asc' or 'desc'"

    return True, None