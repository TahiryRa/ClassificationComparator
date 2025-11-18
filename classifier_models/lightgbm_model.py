try:
    from lightgbm import LGBMClassifier
    _lgbm_available = True
except ImportError:
    _lgbm_available = False

from .base import Model


class LightGBMModel(Model):
    """
    Wrapper pour LightGBM Classifier
    """
    def __init__(self, n_estimators: int = 100, max_depth: int = -1, learning_rate: float = 0.1, num_leaves: int = 31):
        if not _lgbm_available:
            raise ImportError("lightgbm n'est pas installé. Faites 'pip install lightgbm'.")
        
        self.n_estimators = n_estimators
        self.max_depth = max_depth
        self.learning_rate = learning_rate
        self.num_leaves = num_leaves
        self._model = LGBMClassifier(
            n_estimators=self.n_estimators,
            max_depth=self.max_depth,
            learning_rate=self.learning_rate,
            num_leaves=self.num_leaves,
            verbosity=-1
        )

    def fit(self, X_train, y_train):
        self._model.fit(X_train, y_train)
        return self

    def predict(self, X_test):
        return self._model.predict(X_test)

    def predict_proba(self, X_test):
        return self._model.predict_proba(X_test)
