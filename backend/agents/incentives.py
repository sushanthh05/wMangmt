from sqlalchemy.orm import Session
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from database.models import User

class IncentiveAgent:
    def __init__(self):
        self.points_map = {
            "Wet": 10,
            "Dry": 5,
            "Recyclable": 20,
            "Hazardous": 15
        }

    def assign_points(self, db: Session, user_id: int, waste_type: str) -> int:
        """
        Assigns points to a user based on the type of waste segregated.
        Returns the number of points earned.
        """
        points_earned = self.points_map.get(waste_type, 0)
        user = db.query(User).filter(User.id == user_id).first()
        if user:
            user.points += points_earned
            db.commit()
            db.refresh(user)
            return points_earned
        return 0
