from .base import BaseRegressor
from sklearn.linear_model import LinearRegression

class LinearRegressor(BaseRegressor):
    def __init__(
        self,
        fit_intercept: bool = True,

    ):
        # Forward provided parameters to sklearn's LinearRegression
        self.model = LinearRegression(
            fit_intercept=fit_intercept,

        )

    def fit(self, X, y):
        self.model.fit(X, y)
        return self

    def predict(self, X):
        return self.model.predict(X)

    def regressor_metrics(self, y_true, y_pred):
        from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
        return {
            'mse': mean_squared_error(y_true, y_pred),
            'mae': mean_absolute_error(y_true, y_pred),
            'r2': r2_score(y_true, y_pred)
        }
