from .base import BaseRegressor
from sklearn.svm import SVR
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score


class SVRegressor(BaseRegressor):
    """
    Wrapper pour sklearn.svm.SVR (Support Vector Regression)
    """
    def __init__(self, C: float = 1.0, kernel: str = 'rbf', gamma: str = 'scale'):
        self.C = C
        self.kernel = kernel
        self.gamma = gamma
        self.model = SVR(C=self.C, kernel=self.kernel, gamma=self.gamma)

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
