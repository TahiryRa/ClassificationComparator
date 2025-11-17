from sklearn.svm import SVC
from .base import Model

class SVCModel(Model):
    def __init__(self, **params):
        self.model = SVC(probability=True, **params)
    def fit(self, X_train, y_train):
        self.model.fit(X_train, y_train)
    def predict(self, X_test):
        return self.model.predict(X_test)
    def predict_proba(self, X_test):
        return self.model.predict_proba(X_test)

