from .base import BaseRegressor


class RidgeRegressor(BaseRegressor):
    """
    Wrapper minimal autour de sklearn.linear_model.Ridge
    Expose `alpha` et `fit_intercept`.
    """
    def __init__(self, alpha: float = 1.0, fit_intercept: bool = True):
        try:
            from sklearn.linear_model import Ridge
        except Exception as e:
            raise ImportError("scikit-learn is required for RidgeRegressor") from e

        self.alpha = alpha
        self.fit_intercept = fit_intercept
        self._model = Ridge(alpha=self.alpha, fit_intercept=self.fit_intercept)

    def fit(self, X, y):
        self._model.fit(X, y)
        return self

    def predict(self, X):
        return self._model.predict(X)

    def regressor_metrics(self, y_true, y_pred):
        from sklearn.metrics import mean_squared_error, r2_score
        return {
            'mse': mean_squared_error(y_true, y_pred),
            'r2': r2_score(y_true, y_pred)
        }
