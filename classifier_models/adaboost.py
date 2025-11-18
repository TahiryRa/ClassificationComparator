from .base import Model


class AdaBoostModel(Model):
    """
    Wrapper pour sklearn.ensemble.AdaBoostClassifier
    """
    def __init__(self, n_estimators: int = 50, learning_rate: float = 1.0):
        try:
            from sklearn.ensemble import AdaBoostClassifier
        except Exception as e:
            raise ImportError("scikit-learn is required for AdaBoostModel") from e

        self.n_estimators = n_estimators
        self.learning_rate = learning_rate
        self._model = AdaBoostClassifier(
            n_estimators=self.n_estimators,
            learning_rate=self.learning_rate
        )

    def fit(self, X_train, y_train):
        self._model.fit(X_train, y_train)
        return self

    def predict(self, X_test):
        return self._model.predict(X_test)

    def predict_proba(self, X_test):
        return self._model.predict_proba(X_test)
