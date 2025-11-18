from .base import Model


class GradientBoostingModel(Model):
    """
    Wrapper minimal autour de sklearn.ensemble.GradientBoostingClassifier
    Expose `n_estimators`, `learning_rate`, `max_depth`.
    """
    def __init__(self, n_estimators: int = 100, learning_rate: float = 0.1, max_depth: int = 3):
        try:
            from sklearn.ensemble import GradientBoostingClassifier
        except Exception as e:
            raise ImportError("scikit-learn is required for GradientBoostingModel") from e

        self.n_estimators = n_estimators
        self.learning_rate = learning_rate
        self.max_depth = max_depth
        self._model = GradientBoostingClassifier(n_estimators=self.n_estimators,
                                                 learning_rate=self.learning_rate,
                                                 max_depth=self.max_depth)

    def fit(self, X_train, y_train):
        self._model.fit(X_train, y_train)
        return self

    def predict(self, X_test):
        return self._model.predict(X_test)

    def predict_proba(self, X_test):
        # Available when n_classes > 1
        return self._model.predict_proba(X_test)
