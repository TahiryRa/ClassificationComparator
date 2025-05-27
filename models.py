"""
Module de gestion des modèles de classification.
"""
from abc import ABC, abstractmethod
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
# Ajout XGBoost
try:
    from xgboost import XGBClassifier
    _xgb_available = True
except ImportError:
    _xgb_available = False

class Model(ABC):
    """
    Interface abstraite pour les modèles de classification.
    """
    @abstractmethod
    def fit(self, X_train, y_train):
        pass

    @abstractmethod
    def predict(self, X_test):
        pass

    @abstractmethod
    def predict_proba(self, X_test):
        pass

class LogisticRegressionModel(Model):
    def __init__(self, **params):
        self.model = LogisticRegression(**params)
    def fit(self, X_train, y_train):
        self.model.fit(X_train, y_train)
    def predict(self, X_test):
        return self.model.predict(X_test)
    def predict_proba(self, X_test):
        return self.model.predict_proba(X_test)

class KNNModel(Model):
    def __init__(self, **params):
        self.model = KNeighborsClassifier(**params)
    def fit(self, X_train, y_train):
        self.model.fit(X_train, y_train)
    def predict(self, X_test):
        return self.model.predict(X_test)
    def predict_proba(self, X_test):
        return self.model.predict_proba(X_test)

class DecisionTreeModel(Model):
    def __init__(self, **params):
        self.model = DecisionTreeClassifier(**params)
    def fit(self, X_train, y_train):
        self.model.fit(X_train, y_train)
    def predict(self, X_test):
        return self.model.predict(X_test)
    def predict_proba(self, X_test):
        return self.model.predict_proba(X_test)

class RandomForestModel(Model):
    def __init__(self, **params):
        self.model = RandomForestClassifier(**params)
    def fit(self, X_train, y_train):
        self.model.fit(X_train, y_train)
    def predict(self, X_test):
        return self.model.predict(X_test)
    def predict_proba(self, X_test):
        return self.model.predict_proba(X_test)

class SVCModel(Model):
    def __init__(self, **params):
        self.model = SVC(probability=True, **params)
    def fit(self, X_train, y_train):
        self.model.fit(X_train, y_train)
    def predict(self, X_test):
        return self.model.predict(X_test)
    def predict_proba(self, X_test):
        return self.model.predict_proba(X_test)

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

def get_model(name: str, **params):
    """
    Retourne une instance de la classe modèle choisie avec paramètres.
    """
    if name == 'logreg':
        return LogisticRegressionModel(**params)
    elif name == 'knn':
        return KNNModel(**params)
    elif name == 'dt':
        return DecisionTreeModel(**params)
    elif name == 'rf':
        return RandomForestModel(**params)
    elif name == 'svc':
        return SVCModel(**params)
    elif name == 'xgb':
        return XGBoostModel(**params)
    else:
        raise ValueError("Modèle inconnu.")

def train_model(model: Model, X_train, y_train):
    """
    Entraîne le modèle (interface commune).
    """
    model.fit(X_train, y_train)
    return model

def predict_model(model: Model, X_test):
    """
    Prédit les classes sur X_test (interface commune).
    """
    return model.predict(X_test)

def predict_proba_model(model: Model, X_test):
    """
    Prédit les probabilités (interface commune).
    """
    return model.predict_proba(X_test)
