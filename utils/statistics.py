from collections import Counter
def calculate_api_metrics(logs, highest_viewed_deal):

    """
    Calculates overall API traffic statistics from raw log entries.
    args: Converts row logs into numbers like successful and failed counts.
    Returns :  a dictionary payload displaying complete operational summaries.
    """

    total_requests = len(logs)
    successful_requests = sum(1 for log in logs if log.is_success)
    failed_requests = sum(1 for log in logs if not log.is_success)

     # Gather all destination text words typed by users from the search logs
    search_terms = [log.searched_destination for log in logs if log.searched_destination]
    
    if search_terms:
        # Counters calculate the most common destination string
        most_searched_destination = Counter(search_terms).most_common(1)[0][0]
    else:
        most_searched_destination = "No search queries recorded yet"

    # set up the popular deal variable as empty by default
    most_viewed_deal_info = None

    # if a popular deal exists and has actually been viewed at least once
    if highest_viewed_deal and highest_viewed_deal.view_count > 0:


         #a smalldictionary with the details of that popular deal
        most_viewed_deal_info = {
            "id": highest_viewed_deal.id,
            "destination": highest_viewed_deal.destination,
            "view_count": highest_viewed_deal.view_count
        }

    # Return the final organized summary
    return {
        "total_api_requests": total_requests,
        "successful_requests": successful_requests,
        "failed_requests": failed_requests,
        "most_searched_destination": most_searched_destination,
        "most_viewed_deal": most_viewed_deal_info
    }