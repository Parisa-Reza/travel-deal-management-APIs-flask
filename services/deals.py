from database.deals import Deals
from database.deals import db

class DealService:
    # A temporary in-memory list tracking recently viewed deal primary keys
    _recently_viewed_ids = []
    # an empty dictionary to store the view counts for each deal ID {deal_id: count}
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
        Returns: A list of all Deals model instances.
        """
    

        return Deals.query.all()

    
    @staticmethod

    def get_deal_by_id(id):
        """
         Handles GET requests to retrieve a single travel deal by ID and tracks browsing history.
         args : deal ID
         return: single Deals model instance 
        """

        deal= Deals.query.get(id)

        if deal:
            # for most recent viewed feature
            if id in DealService._recently_viewed_ids:
                DealService._recently_viewed_ids.remove(id)  #  remove duplication

            # for LIFO behaviour
            DealService._recently_viewed_ids.insert(0,id)


            # for most popular feature
            # If the id is not in the dictionary yet, initialize it at 0
            if id not in DealService._view_counts:
                DealService._view_counts[id] = 0
            # Increment the counter by 1 for every view
            DealService._view_counts[id] += 1
        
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
        Gathers all recently viewed travel deals sorted newest to oldest.
        Args:None 
        Returns: A collection containing the recently viewed Deals database model instances.
        """

        recent_deals=[]

        # tracking list of IDs in the storage list
        for deal_id in DealService._recently_viewed_ids:
            deal= Deals.query.get(deal_id)
            if deal:
                recent_deals.append(deal)
        
        return recent_deals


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
        Gathers all travel deals organized from most viewed to least viewed.
        Args: None.
        Returns: a collection containing Deals database model instances in popularity order.
        """

        # fetch all queries
        all_deals= Deals.query.all()

       
        sorted_deals= sorted(all_deals,
        key=lambda deal: DealService._view_counts.get(deal.id,0), # searches the id inside our _view_counts (default 0 if never clicked)
        reverse= True  # for descending order
        )

        return sorted_deals
