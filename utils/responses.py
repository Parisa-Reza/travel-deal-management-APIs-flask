from flask import jsonify

def success_response(data=None, message="Success", status_code=200):
    """
    Generates a consistent JSON success response structure.
    """
    payload = {
        "success": True,
        "message": message
    }
    if data is not None:
        payload["data"] = data
        
    return jsonify(payload), status_code


def error_response(message="An error occurred", status_code=400):
    """
    Generates a consistent JSON error response structure.
    """
    return jsonify({
        "success": False,
        "message": message
    }), status_code