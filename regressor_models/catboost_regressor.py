try:
    from catboost import CatBoostRegressor
    _catboost_available = True
except ImportError:
    _catboost_available = False

from .base import BaseRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score


class CatBoostRegressorModel(BaseRegressor):
    """
    Wrapper pour CatBoost Regressor
    """
    def __init__(self, iterations: int = 100, depth: int = 6, learning_rate: float = 0.1):
        if not _catboost_available:
            raise ImportError("catboost n'est pas installé. Faites 'pip install catboost'.")
        
        self.iterations = iterations
        self.depth = depth
        self.learning_rate = learning_rate
        self.model = CatBoostRegressor(
            iterations=self.iterations,
            depth=self.depth,
            learning_rate=self.learning_rate,
            verbose=False
        )

    def fit(self, X, y):
        self.model.fit(X, y, verbose=False)

    def predict(self, X):
        return self.model.predict(X)

    def regressor_metrics(self, y_true, y_pred):
        return {
            'mse': mean_squared_error(y_true, y_pred),
            'mae': mean_absolute_error(y_true, y_pred),
            'r2': r2_score(y_true, y_pred)
        }
