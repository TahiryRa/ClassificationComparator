from .base import Model


class MLPClassifierModel(Model):
    """
    Wrapper pour sklearn.neural_network.MLPClassifier
    """
    def __init__(self, hidden_layer_sizes: tuple = (100,), max_iter: int = 200, learning_rate_init: float = 0.001):
        try:
            from sklearn.neural_network import MLPClassifier
        except Exception as e:
            raise ImportError("scikit-learn is required for MLPClassifierModel") from e

        self.hidden_layer_sizes = hidden_layer_sizes
        self.max_iter = max_iter
        self.learning_rate_init = learning_rate_init
        self._model = MLPClassifier(
            hidden_layer_sizes=self.hidden_layer_sizes,
            max_iter=self.max_iter,
            learning_rate_init=self.learning_rate_init,
            random_state=42
        )

    def fit(self, X_train, y_train):
        self._model.fit(X_train, y_train)
        return self

    def predict(self, X_test):
        return self._model.predict(X_test)

    def predict_proba(self, X_test):
        return self._model.predict_proba(X_test)
