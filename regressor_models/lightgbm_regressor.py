try:
    from lightgbm import LGBMRegressor
    _lgbm_available = True
except ImportError:
    _lgbm_available = False

from .base import BaseRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score


class LightGBMRegressorModel(BaseRegressor):
    """
    Wrapper pour LightGBM Regressor
    """
    def __init__(self, n_estimators: int = 100, max_depth: int = -1, learning_rate: float = 0.1, num_leaves: int = 31):
        if not _lgbm_available:
            raise ImportError("lightgbm n'est pas installé. Faites 'pip install lightgbm'.")
        
        self.n_estimators = n_estimators
        self.max_depth = max_depth
        self.learning_rate = learning_rate
        self.num_leaves = num_leaves
        self.model = LGBMRegressor(
            n_estimators=self.n_estimators,
            max_depth=self.max_depth,
            learning_rate=self.learning_rate,
            num_leaves=self.num_leaves,
            verbosity=-1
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
