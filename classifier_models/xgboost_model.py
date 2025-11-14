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

    def classifier_metrics(self, y_true, y_pred, y_proba=None, average='binary'):
        from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
        import numpy as np
        metrics = {
            'accuracy': accuracy_score(y_true, y_pred),
            'precision': precision_score(y_true, y_pred, average=average, zero_division=0),
            'recall': recall_score(y_true, y_pred, average=average, zero_division=0),
            'f1_score': f1_score(y_true, y_pred, average=average, zero_division=0),
        }
        if y_proba is not None and len(np.unique(y_true)) == 2:
            if y_proba.ndim == 1:
                metrics['roc_auc'] = roc_auc_score(y_true, y_proba)
            else:
                metrics['roc_auc'] = roc_auc_score(y_true, y_proba[:,1])
        return metrics
