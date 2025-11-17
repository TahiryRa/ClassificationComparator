try:
    from xgboost import XGBClassifier
    _xgb_available = True
except ImportError:
    _xgb_available = False
from .base import Model

class XGBoostModel(Model):
    def __init__(self, **params):
        if not _xgb_available:
            raise ImportError("xgboost n'est pas installé. Faites 'pip install xgboost'.")
        self.model = XGBClassifier(use_label_encoder=False, eval_metric='logloss', **params)
    def fit(self, X_train, y_train):
        self.model.fit(X_train, y_train)
    def predict(self, X_test):
        return self.model.predict(X_test)
    def predict_proba(self, X_test):
        return self.model.predict_proba(X_test)

