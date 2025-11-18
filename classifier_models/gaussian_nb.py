from .base import Model


class GaussianNBModel(Model):
    """
    Wrapper minimal autour de sklearn.naive_bayes.GaussianNB
    Expose `var_smoothing` comme hyperparamètre.
    """
    def __init__(self, var_smoothing: float = 1e-9):
        try:
            from sklearn.naive_bayes import GaussianNB
        except Exception as e:
            raise ImportError("scikit-learn is required for GaussianNBModel") from e

        self.var_smoothing = var_smoothing
        self._model = GaussianNB(var_smoothing=self.var_smoothing)

    def fit(self, X_train, y_train):
        self._model.fit(X_train, y_train)
        return self

    def predict(self, X_test):
        return self._model.predict(X_test)

    def predict_proba(self, X_test):
        # GaussianNB fournit predict_proba
        return self._model.predict_proba(X_test)
