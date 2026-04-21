import numpy as np
from sklearn.linear_model import LinearRegression

class PredictionModel:
    def __init__(self):
        self.model = LinearRegression()
        self._train_dummy_model()

    def _train_dummy_model(self):
        """
        Trains a simple LinearRegression model on dummy historical data.
        X: Day of the week (0=Monday, 6=Sunday)
        Y: Amount of waste collected (in kg)
        """
        X = np.array([[0], [1], [2], [3], [4], [5], [6]])
        # Weekends generally have higher waste generation
        y = np.array([100, 110, 105, 120, 115, 150, 160])
        self.model.fit(X, y)

    def predict_future(self, day_of_week: int) -> float:
        """
        Predicts future waste generation based on day of the week.
        """
        pred = self.model.predict(np.array([[day_of_week % 7]]))
        return float(pred[0])
