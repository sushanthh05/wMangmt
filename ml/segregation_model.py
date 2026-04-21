import random
import os

class SegregationModel:
    def __init__(self):
        self.categories = ["Wet", "Dry", "Recyclable", "Hazardous"]
    
    def predict(self, image_path: str) -> str:
        """
        Mock prediction function.
        In a real scenario, this would load a pretrained PyTorch/TensorFlow CNN,
        preprocess the image using OpenCV, and return the predicted class.
        """
        # Ensure the file exists
        if not os.path.exists(image_path):
            pass # Just a mock, but good practice
            
        # Simulating inference time
        return random.choice(self.categories)
