from database.deals import Deals,RecentView,ApiRequestLog
from database.deals import db
from datetime import datetime
from utils.statistics import calculate_api_metrics

class DealService:
    _view_counts = {}
    @staticmethod
    def create_deal(data):
        """    
        creating deal 

        Args: The dictionary containing the validated travel deal payload.

        Returns:SQLAlchemy database model instance.
        """

        deal = Deals(
            destination=data["destination"],
            price=data["price"],
            platform=data["platform"],
            rating=data["rating"],
            travel_type=data["travel_type"]
        )

        db.session.add(deal)
        db.session.commit()
        return deal

    @staticmethod

    def get_all():
        
        """
        Retrieves all travel deals from the database.
        args : none
        Returns: A list of all Deals model instances.
        """
    

        return Deals.query.all()

    
    @staticmethod
    def get_deal_by_id(id):
        """
        Retrieves a single deal from SQLite and commits tracking logs to database tables.
        args : deal ID
        return: single Deals model instance 
        """
        deal = Deals.query.get(id)
        if deal:
            # Increment view column parameters directly inside the deal object row
            deal.view_count += 1

            # Delete any previous view records for this deal ID to avoid history duplications
            RecentView.query.filter_by(deal_id=id).delete()

            #  for LIFO history tracking
            new_log = RecentView(deal_id=id, viewed_at=datetime.utcnow())
            db.session.add(new_log)
            db.session.commit()
        return deal


    @staticmethod 

    def search_deals(args):
        """
        Executes a case-insensitive, partial search on travel deals based on query parameters.

        Args: query parameters extracted from the request URL, which may contain 'destination', 'platform', or 'travel_type'.

        Returns: A list of all Deals database model instances matching the search filters.
        """

        query= Deals.query

        if args.get("destination"):
            query = query.filter(Deals.destination.ilike(f"%{args.get('destination')}%"))
        
        if args.get("platform"):
            query = query.filter(Deals.platform.ilike(f"%{args.get('platform')}%"))
            
        if args.get("travel_type"):
            query = query.filter(Deals.travel_type.ilike(f"%{args.get('travel_type')}%"))

        return query.all()


    @staticmethod
    def filter_deals(args):
        """
        Queries the database to filter records falling within a given price range.
        Args: Filter keys containing parsed min_price and max_price metrics.
        Returns: A collection of all Deals database model instances matching the budget range.
        """

        query = Deals.query

        if args.get("min_price"):
            query= query.filter(Deals.price>=float (args.get("min_price")))

        if args.get("max_price"):
            query=query.filter(Deals.price<= float (args.get("max_price")))
        
        return query.all()

    @staticmethod
    def sort_deals(args):

        """
        Retrieves sorted travel deal records from the database using parameters.
        Args: filtering elements containing target sort_by and order strings.
        Returns:A collection of sorted Deals database model instances.
        """
        query = Deals.query

        sort_field_name =args.get("sort_by").lower()

        # if the user leave the order blank ,by default it would be ascending "asc" order

        order_chronology=args.get("order","asc").lower()
        column_attribute= getattr(Deals,sort_field_name)

        if order_chronology== "desc" :
            query=query.order_by(column_attribute.desc())
        else :
            query=query.order_by(column_attribute.asc())

        return query.all()


    @staticmethod
    def get_recent_deals():
        """
        Queries SQLite to extract recently viewed unique travel deals ordered newest to oldest.
        Args:None 
        Returns: A collection containing the recently viewed Deals database model instances.
        """
        
        logs = RecentView.query.order_by(RecentView.viewed_at.desc()).all()
        return [log.deal for log in logs if log.deal is not None]



    @staticmethod
    def update_deal(id,data):
        
        """
        Updates an existing travel deal record inside the database 
        Args:
            id (int): The unique database primary key of the target travel deal.
            data (dict): The dictionary containing validated update modifications payload.
        Returns: The updated SQLAlchemy database model instance, or None if missing.
        """

        # fetach record by id
        deal = Deals.query.get(id)
        if not deal :
            return None
        
        # re-assign
        deal.destination= data["destination"]
        deal.price = data["price"]
        deal.platform = data["platform"]
        deal.rating = data["rating"]
        deal.travel_type = data["travel_type"]

        db.session.commit()
        return deal

    @staticmethod
    def delete_deal(id):
        """
        Deletes travel deal out of database memory using its deal id.
        Args:The unique database id of the targeted travel deal.
        Returns:True if the operation succeeded, False if data was missing.
        """

        # fetch id from db
        deal= Deals.query.get(id)
        
        if not deal:
            return False
        
        db.session.delete(deal)
        db.session.commit()
        return True


    @staticmethod
    def get_popular_deals():
        """
        Queries SQLite to retrieve ONLY the single absolute most viewed popular deal.
        Args: None.
        Returns: a collection containing Deals database model instances in popularity order.
        """
        # the most popular deal returns
        return Deals.query.order_by(Deals.view_count.desc()).first()

    @staticmethod 
    def get_api_statistics():
        """
        Gathers database log entries to build the stat report.
        args : none
        retrun : Sends everything to the statistics utility to compute final metrics.
        """
        all_logs = ApiRequestLog.query.all()
        highest_viewed_deal = Deals.query.order_by(Deals.view_count.desc()).first()
        return calculate_api_metrics(all_logs, highest_viewed_deal)

    

    @staticmethod
    def log_request(endpoint, status_code, searched_destination=None):
        """
        Creates and permanently saves a new API request row into SQLite.
        Determines automatically if the request was successful based on status code.
        Adds the record to the active database session and save.
        """
        is_success = (200 <= status_code < 300)
        log_entry = ApiRequestLog(
            endpoint=endpoint,
            status_code=status_code,
            is_success=is_success,
            searched_destination=searched_destination
        )
        # # Saving this log into SQLite database file permanently
        db.session.add(log_entry)
        db.session.commit()
