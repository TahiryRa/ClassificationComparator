
from .base import BaseRegressor
from .linear_regressor import LinearRegressor
from .ridge_regressor import RidgeRegressor
from .random_forest_regressor import RandomForestRegressorModel

# Ajoutez ici d'autres modèles de régression si besoin
REGRESSOR_MODELS = {
    'linear': LinearRegressor,
    'ridge': RidgeRegressor,
    'rf_reg': RandomForestRegressorModel,
}


def get_regressor(name: str, **params):
    if name in REGRESSOR_MODELS:
        return REGRESSOR_MODELS[name](**params)
    raise ValueError(f"Modèle de régression inconnu: {name}")


def train_regressor(model: BaseRegressor, X_train, y_train):
    model.fit(X_train, y_train)
    return model


def predict_regressor(model: BaseRegressor, X_test):
    return model.predict(X_test)


def regressor_metrics(model: BaseRegressor, y_test, y_pred):
    return model.regressor_metrics(y_test, y_pred)
