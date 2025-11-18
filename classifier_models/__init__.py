from .base import Model
from .logistic_regression import LogisticRegressionModel
from .knn import KNNModel
from .decision_tree import DecisionTreeModel
from .random_forest import RandomForestModel
from .svc import SVCModel
from .xgboost_model import XGBoostModel
from .gaussian_nb import GaussianNBModel
from .gradient_boosting import GradientBoostingModel
from .adaboost import AdaBoostModel
from .lightgbm_model import LightGBMModel
from .catboost_model import CatBoostModel
from .mlp_classifier import MLPClassifierModel
from .neural_network import NeuralNetworkModel


# Fonctions utilitaires pour l'accès direct depuis le package classifier_models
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
    elif name == 'nb':
        return GaussianNBModel(**params)
    elif name == 'gb':
        return GradientBoostingModel(**params)
    elif name == 'adaboost':
        return AdaBoostModel(**params)
    elif name == 'lgbm':
        return LightGBMModel(**params)
    elif name == 'catboost':
        return CatBoostModel(**params)
    elif name == 'mlp':
        # Convertir hidden_layer_sizes en tuple
        if 'hidden_layer_sizes' in params and isinstance(params['hidden_layer_sizes'], int):
            params['hidden_layer_sizes'] = (params['hidden_layer_sizes'],)
        return MLPClassifierModel(**params)
    elif name == 'nn':
        return NeuralNetworkModel(**params)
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


def classifier_metrics(model: Model, y_true, y_pred, y_proba=None, average='binary'):
    """
    Interface commune pour obtenir les métriques d'un modèle.
    Utilise la fonction centralisée dans `evaluation` pour éviter duplication
    et problèmes d'import circulaire.
    """
    from evaluation import default_classifier_metrics
    return default_classifier_metrics(y_true, y_pred, y_proba, average=average)