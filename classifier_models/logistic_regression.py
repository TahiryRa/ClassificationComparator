from sklearn.linear_model import LogisticRegression
from .base import Model

class LogisticRegressionModel(Model):
    def __init__(self, **params):
        self.model = LogisticRegression(**params)
    def fit(self, X_train, y_train):
        self.model.fit(X_train, y_train)
    def predict(self, X_test):
        return self.model.predict(X_test)
    def predict_proba(self, X_test):
        return self.model.predict_proba(X_test)

