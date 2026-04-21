import sys
import os
import datetime
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from ml.prediction_model import PredictionModel

class PredictionAgent:
    def __init__(self):
        self.model = PredictionModel()

    def predict_demand(self, target_date: datetime.date) -> float:
        """
        Predicts the expected waste volume for a future date.
        """
        day_of_week = target_date.weekday()
        return self.model.predict_future(day_of_week)
