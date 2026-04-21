import sys
import os

# Ensure the root directory is in the sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from ml.segregation_model import SegregationModel

class SegregationAgent:
    def __init__(self):
        self.model = SegregationModel()

    def classify_waste(self, image_path: str) -> str:
        """
        Receives an image of the waste and returns the classified category.
        """
        return self.model.predict(image_path)
