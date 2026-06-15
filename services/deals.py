from database.deals import Deals
from database.deals import db

class DealService:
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
        Returns: A list of all Deals model instances.
        """
    

        return Deals.query.all()

    
    @staticmethod

    def get_deal_by_id(id):
        """
         Handles GET requests to retrieve a single travel deal by ID
         args : deal ID
         return: single Deals model instance 
        """

        return Deals.query.get(id)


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