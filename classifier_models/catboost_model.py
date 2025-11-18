try:
    from catboost import CatBoostClassifier
    _catboost_available = True
except ImportError:
    _catboost_available = False

from .base import Model


class CatBoostModel(Model):
    """
    Wrapper pour CatBoost Classifier
    """
    def __init__(self, iterations: int = 100, depth: int = 6, learning_rate: float = 0.1):
        if not _catboost_available:
            raise ImportError("catboost n'est pas installé. Faites 'pip install catboost'.")
        
        self.iterations = iterations
        self.depth = depth
        self.learning_rate = learning_rate
        self._model = CatBoostClassifier(
            iterations=self.iterations,
            depth=self.depth,
            learning_rate=self.learning_rate,
            verbose=False
        )

    def fit(self, X_train, y_train):
        self._model.fit(X_train, y_train, verbose=False)
        return self

    def predict(self, X_test):
        return self._model.predict(X_test)

    def predict_proba(self, X_test):
        return self._model.predict_proba(X_test)
