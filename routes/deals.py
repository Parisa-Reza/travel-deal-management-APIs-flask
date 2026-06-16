import logging
from flask import Blueprint,  request
from services.deals import DealService
from utils.deal_validation import validate_deal_data
from utils.search_validation import validate_search_args
from utils.filter_validation import validate_filter_args
from utils.sort_validation import validate_sort_args
from utils.responses import success_response, error_response


# deals blueprint

travel_deals_bp = Blueprint(
    "deals",
    __name__
)

logger = logging.getLogger(
    __name__
)

@travel_deals_bp.route(
    "/",
    methods=["POST"]
)

def create_deal():
    """

    Handles POST requests to create and store a new travel deal.

    Returns:A JSON response and an HTTP status code (201 for success, client or server errro).
    """

    # extract request data
    data = request.get_json()
    
    # validation
    is_valid, error_message = validate_deal_data(data)


    if not is_valid:

         return error_response(message=error_message, status_code=400) 
    try:
        # service layer calling
        deal = DealService.create_deal(data)
        
        logger.info(
         f"deal created at travel destination : { deal.destination}"
        )


        return success_response(
            data=deal.to_dict(), 
            message="Travel deal created successfully.", 
            status_code=201
        )
        
    except Exception as e:
        logger.error(f"Error during deal creation: {str(e)}")
        return error_response(message="An error occurred while creating the deal.", status_code=500)


@travel_deals_bp.route("/", methods=["GET"])
def get_all_deals():
    """
    Handles GET requests to retrieve all travel deals.
    Returns: A JSON list of all deals and an HTTP 200 status code.
    """
    try:
        # service layer calling
        deals = DealService.get_all()
        
        # Convert every SQLAlchemy object in the list into pyhton dictionary
        dict_deals = [deal.to_dict() for deal in deals]
        

        return success_response(data=dict_deals, message="Deals retrieved successfully.", status_code=200)
        
    except Exception as e:
        logger.error(f"Error while fetching deals: {str(e)}")
        return error_response(message="An error occurred while retrieving deals.", status_code=500)




@travel_deals_bp.route("/<int:id>", methods=["GET"])

def get_deal(id):
    """
    Fetch a travel deal by its unique database ID.
    arg : The unique integer ID of the deal.
    return: A JSON response containing the deal data or a 404 error message.
    """

    one_deal = (DealService.get_deal_by_id(id))

    if not one_deal:

        return error_response(message="deal not found in the database", status_code=404)

  # single db instance -> python dict -> jsonify
  

    return success_response(data=one_deal.to_dict(), message="Deal retrieved successfully.", status_code=200)


@travel_deals_bp.route("/search", methods=["GET"])

def search_deals():

    """
    GET requests to search travel deals via dynamic query parameters.
    Args:None    
    Returns:A JSON list of matching deals on success or a structured error payload.
    """
    args = request.args

    #parameter validation

    is_valid,error_message = validate_search_args(args)
    if not is_valid :
        logger.warning(f"Invalid search parameters: {error_message}") 
        return error_response(message=error_message, status_code=400)
    
    try:
        # search operation to the service layer
        results= DealService.search_deals(args)

        # Convert the list of SQLAlchemy model instances into a list of standard Python dictionaries
        dict_results = [deal.to_dict() for deal in results]

        logger.info("Search successful.") 
        return success_response(data=dict_results, message="Search executed successfully.", status_code=200)
    
    except Exception as e :
        logger.error(f"Failed to execute : {str(e)}") 
        return error_response(message="An error occurred while searching .", status_code=500)


@travel_deals_bp.route("/filter", methods=["GET"])

def filter_deals():
    
    """
    GET requests to filter travel deals by budget conditions.
    Args:None 
    Returns:A JSON list of filtered items on success, or an error payload structure.
    """

    # tracking user's typing

    args= request.args
    logger.info(f"Incoming filter request with criteria: {dict(args)}")

    # budget validation
    is_valid,error_message = validate_filter_args(args)

     # If the user input fails validation
    if not is_valid:
        logger.warning(f"Invalid filter parameters rejected: {error_message}")
        return error_response(message=error_message, status_code=400)
    
    try:
        # filter operation in service layer
        results= DealService.filter_deals(args)

        # Convert the list of SQLAlchemy model instances into a list of  Python dictionaries
        dict_results = [deal.to_dict() for deal in results]

        logger.info("filter successful.") 
        return success_response(data=dict_results, message="filter executed successfully.", status_code=200)
    
    except Exception as e :
        logger.error(f"Failed to execute : {str(e)}") 
        return error_response(message="An error occurred while filtering .", status_code=500)



@travel_deals_bp.route("/sort", methods=["GET"])

def sort_deals():

    """
    GET requests to organize travel deals by sorting.
    Args:None 
    Returns: A JSON list of sorted items on success, or an error payload structure.
    """

    args =request.args
    logger.info (f"Incoming sort request with criteria: {dict(args)}")

    # sort validation
    is_valid,error_message = validate_sort_args(args)

    if not is_valid:
        logger.warning(f"Invalid sorting parameters rejected: {error_message}")
        return error_response(message=error_message, status_code=400)

    try:
         # sort operation in service layer
        results= DealService.sort_deals(args)

        # Convert the list of SQLAlchemy model instances into a list of  Python dictionaries
        dict_results = [deal.to_dict() for deal in results]

        logger.info("filter successful.") 
        return success_response(data=dict_results, message="sort executed successfully.", status_code=200)
    
    except Exception as e :
        logger.error(f"Failed to execute : {str(e)}") 
        return error_response(message="An error occurred while sorting .", status_code=500)


@travel_deals_bp.route("/recent", methods=["GET"])
def get_recent_deals():
    """ GET requests to retrieve a list of recently viewed travel deals.
    Args:None 
    Returns:A JSON list of recently viewed deals or an error payload structure.
    """

    logger.info("Received request to fetch recently viewed travel deals.")

    try:
        # retriving recently viewed deals
        results= DealService.get_recent_deals()
         # Convert the list of SQLAlchemy model instances into a list of  Python dictionaries
        dict_results = [deal.to_dict() for deal in results]

        logger.info(f"recently viewed retrived successful.Total records: {len(dict_results)}")
        return success_response(data=dict_results, message="Recent views retrieved successfully..", status_code=200)
    except Exception as e:
        logger.error(f"Failed to execute recently viewed  query : {str(e)}")
        return error_response(message="An error occurred while retriving recently viewed deal.", status_code=500)


@travel_deals_bp.route("<int:id>",methods=["PUT"])
def update_deal(id):
    """
    PUT requests to update an entire travel deal profile.
    Args:unique integer ID of the targeted travel deal.
    Returns:A JSON structural response swith HTTP codes.
    """

    data= request.get_json()
    logger.info(f" modify travel deal ID: {id}")

     # reuse deaL_validation
    is_valid, error_message = validate_deal_data(data)


    if not is_valid:

         return error_response(message=error_message, status_code=400) 
    try:
         # service layer calling
        updated_deal = DealService.update_deal(id,data)

        if not updated_deal:
            logger.warning(f"Update failed. Deal ID was not found.")
            return error_response(message="Deal not found in the database", status_code=404)

        
        logger.info(
         f"deal updated at travel destination : { updated_deal.destination}"
        )

        return success_response(
            data=updated_deal.to_dict(), 
            message="Travel deal has been updated successfully.", 
            status_code=200
        )
        
    except Exception as e:
        logger.error(f"Error during deal creation: {str(e)}")
        return error_response(message="An error occurred while updating the deal.", status_code=500)



@travel_deals_bp.route("/<int:id>", methods =["DELETE"])
def delete_deal(id) :
    """
    DELETE requests to erase a specific deal completely.
    Args:The unique integer ID of the targeted travel deal.
    Returns: A structural response payload detailing processing outcomes.
    """

    logger.info(f"request to delete travel deal id {id}")

    try:

        # calling service layer
        delete_success = DealService.delete_deal(id)
        
        if not delete_success:
            logger.warning(f"Delete operation failed.  Deal ID {id} does not exist.")
            return error_response(message="Deal not found in the database", status_code=404)

        logger.info(f"Deal ID {id} has been permanently deleted")
        return success_response(data=None, message=f"Travel deal with id {id} deleted successfully.", status_code=200)

    except Exception as e:
        logger.error(f"Failed to execute delete operation: {str(e)}")
        return error_response(message="An error occurred while deleting the deal.", status_code=500)


@travel_deals_bp.route("/popular", methods=["GET"])
def get_popular_deals():
    """
    GET requests to return the single absolute most viewed popular travel deal.
    Args:None
    Returns:A JSON list of popular items on success, or an error payload.
    """
    
    logger.info("Received request to fetch the single most viewed popular travel deal.")
    try:
        popular_deal = DealService.get_popular_deals()
        if not popular_deal or popular_deal.view_count == 0:
            return success_response(data=None, message="No popular deals tracked yet.", status_code=200)

        return success_response(data=popular_deal.to_dict(), message="Most popular deal retrieved successfully.", status_code=200)
    except Exception as e:
        logger.error(f"Failed to compile popular deal object: {str(e)}")
        return error_response(message="An error occurred while compiling popular deals.", status_code=500)



@travel_deals_bp.route("/stats", methods=["GET"])
def get_stats():
    """
    Handles GET requests to retrieve overall system statistics and analytics.
    arg : None
    returns : api statistics as json
    """
    logger.info("creating api usage statistics")
    try:
        statistic_data= DealService.get_api_statistics()

        return success_response(data=statistic_data, message="API metrics created  successfully.", status_code=200)
    except Exception as e:
        logger.error(f"Failed to process operation for creating stats {str(e)}")
        return error_response(message="An error occurred while creating your metrics.", status_code=500)



@travel_deals_bp.after_request
def intercept_and_log_api_metrics(response):
    """
    Middleware that intercepts  responses to record request metrics.
    """
    # skkipping logging requests to the statistics route itself to avoid an infinite recording loop
    if request.endpoint == "deals.get_stats":
        return response

    # Extract destination search query strings only if the search endpoint was hit
    searched_dest = request.args.get("destination") if request.endpoint == "deals.search_deals" else None

    try:
        DealService.log_request(
            endpoint=request.path,
            status_code=response.status_code,
            searched_destination=searched_dest
        )
    except Exception as e:
        logger.error(f" logging interceptor failed: {str(e)}")

    return response