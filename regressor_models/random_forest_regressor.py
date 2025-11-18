from .base import BaseRegressor


class RandomForestRegressorModel(BaseRegressor):
    """
    Wrapper minimal autour de sklearn.ensemble.RandomForestRegressor
    Expose `n_estimators` et `max_depth`.
    """
    def __init__(self, n_estimators: int = 100, max_depth: int = None, random_state: int = 42):
        try:
            from sklearn.ensemble import RandomForestRegressor
        except Exception as e:
            raise ImportError("scikit-learn is required for RandomForestRegressorModel") from e

        self.n_estimators = n_estimators
        self.max_depth = max_depth
        self.random_state = random_state
        self._model = RandomForestRegressor(n_estimators=self.n_estimators,
                                           max_depth=self.max_depth,
                                           random_state=self.random_state)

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
