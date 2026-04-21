from sqlalchemy.orm import Session
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from database.models import WasteReport

class MonitoringAgent:
    def get_area_status(self, db: Session, area_lat: float, area_lon: float, radius: float = 0.1) -> str:
        """
        Determines the status (low, medium, high, overflow risk) of a specific area
        based on recent waste reports.
        In this dummy implementation, we'll just count total reports in the DB for simplicity,
        or mock it based on total volume.
        """
        # A simple mock: sum of all quantity in the DB (in a real app, filter by lat/lon radius and time)
        total_quantity = db.query(WasteReport).with_entities(db.func.sum(WasteReport.quantity)).scalar() or 0.0
        
        if total_quantity < 50:
            return "Low"
        elif total_quantity < 150:
            return "Medium"
        elif total_quantity < 300:
            return "High"
        else:
            return "Overflow Risk"
