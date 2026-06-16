import enum
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# SQLAlchemy object
db = SQLAlchemy()

class TravelType(enum.Enum):
    """
    enum represents provided travel types the assignment
    """

    Budget = "Budget"
    Luxury = "Luxury"
    Adventure = "Adventure"
    Family = "Family"

class Deals(db.Model):
    """
    deals table
    """

    __tablename__ = "deals"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    destination = db.Column(
        db.String(100),
        nullable= False
    )

    price= db.Column(
        db.Float,
        nullable = False
    )

    platform = db.Column(
        db.String(100),
        nullable= False
    )

    rating= db.Column(
        db.Float,
        nullable = False
    )

    travel_type= db.Column(
        db.Enum(TravelType),
        nullable = False
    )

    # SQLite permanent tracking column for deal view counts
    view_count = db.Column(db.Integer, default=0, nullable=False)


    def to_dict(self):
        """
        coneverting model into python dictionary
        Returns:The key-value representation of the travel deal (dictionary)

        """

        return{
            "id": self.id,
            "destination": self.destination,
            "price": self.price,
            "platform": self.platform,
            "rating": self.rating,
            "travel_type" : self.travel_type.value if self.travel_type else None,
            "view_count": self.view_count
        }


class RecentView(db.Model):
    """
    Tracks individual deal view chronological actions permanently inside SQLite.
    """
    __tablename__ = "recent_views"
    
    id = db.Column(db.Integer, primary_key=True)
    deal_id = db.Column(db.Integer, db.ForeignKey("deals.id", ondelete="CASCADE"), nullable=False)
    viewed_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    # object-level relationship between RecentView and Deals.
    deal = db.relationship("Deals", backref=db.backref("recent_views", cascade="all, delete-orphan"))



class ApiRequestLog(db.Model):
    """
    Stores metrics for every single API endpoint hit for metrics calculations.
    """
    __tablename__ = "api_request_logs"
    
    id = db.Column(db.Integer, primary_key=True)
    endpoint = db.Column(db.String(100), nullable=False)
    status_code = db.Column(db.Integer, nullable=False)
    is_success = db.Column(db.Boolean, nullable=False)
    searched_destination = db.Column(db.String(100), nullable=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)


    