try:
    from xgboost import XGBRegressor
    _xgb_available = True
except ImportError:
    _xgb_available = False

from .base import BaseRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score


class XGBoostRegressorModel(BaseRegressor):
    """
    Wrapper pour XGBoost Regressor
    """
    def __init__(self, n_estimators: int = 100, max_depth: int = 3, learning_rate: float = 0.1):
        if not _xgb_available:
            raise ImportError("xgboost n'est pas installé. Faites 'pip install xgboost'.")
        
        self.n_estimators = n_estimators
        self.max_depth = max_depth
        self.learning_rate = learning_rate
        self.model = XGBRegressor(
            n_estimators=self.n_estimators,
            max_depth=self.max_depth,
            learning_rate=self.learning_rate
        )

    def fit(self, X, y):
        self.model.fit(X, y)

    def predict(self, X):
        return self.model.predict(X)

    def regressor_metrics(self, y_true, y_pred):
        return {
            'mse': mean_squared_error(y_true, y_pred),
            'mae': mean_absolute_error(y_true, y_pred),
            'r2': r2_score(y_true, y_pred)
        }
