
from .base import BaseRegressor
from .linear_regressor import LinearRegressor
from .ridge_regressor import RidgeRegressor
from .random_forest_regressor import RandomForestRegressorModel
from .lasso_regressor import LassoRegressor
from .elasticnet_regressor import ElasticNetRegressor
from .svr_regressor import SVRegressor
from .gradient_boosting_regressor import GradientBoostingRegressorModel
from .lightgbm_regressor import LightGBMRegressorModel
from .catboost_regressor import CatBoostRegressorModel
from .xgboost_regressor import XGBoostRegressorModel
from .mlp_regressor import MLPRegressorModel

# Ajoutez ici d'autres modèles de régression si besoin
REGRESSOR_MODELS = {
    'linear': LinearRegressor,
    'ridge': RidgeRegressor,
    'rf_reg': RandomForestRegressorModel,
    'lasso': LassoRegressor,
    'elasticnet': ElasticNetRegressor,
    'svr': SVRegressor,
    'gb_reg': GradientBoostingRegressorModel,
    'lgbm_reg': LightGBMRegressorModel,
    'catboost_reg': CatBoostRegressorModel,
    'xgb_reg': XGBoostRegressorModel,
    'mlp_reg': MLPRegressorModel,
}


def get_regressor(name: str, **params):
    # Gérer le cas spécial de hidden_layer_sizes pour mlp_reg
    if name == 'mlp_reg' and 'hidden_layer_sizes' in params:
        if isinstance(params['hidden_layer_sizes'], int):
            params['hidden_layer_sizes'] = (params['hidden_layer_sizes'],)
    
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
