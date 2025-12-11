"""
Module d'enregistrement des modèles et des labels pour classification et régression.
"""
from regressor_models import REGRESSOR_MODELS


DATASET_LABELS = {
    'iris': 'Iris (sklearn)',
    'wine': 'Vin (sklearn)',
    'breast_cancer': 'Cancer du sein (sklearn)',
    'csv_comma': 'Fichier CSV (virgule)',
    'csv_semicolon': 'Fichier CSV (point-virgule)',
    'svm': 'Fichier LIBSVM personnalisé'
}


REGRESSION_LABELS = {
    'linear': 'Régression Linéaire',
    'ridge': 'Ridge Regression',
    'lasso': 'Lasso Regression',
    'elasticnet': 'ElasticNet Regression',
    'svr': 'Support Vector Regression',
    'gb_reg': 'Gradient Boosting Regressor',
    'lgbm_reg': 'LightGBM Regressor',
    'catboost_reg': 'CatBoost Regressor',
    'xgb_reg': 'XGBoost Regressor',
    'mlp_reg': 'MLP Regressor'
    # Ajoutez d'autres labels ici
}
CLASSIFIER_LABELS = {
    'logreg': 'Régression Logistique',
    'knn': 'K plus proches voisins',
    'dt': 'Arbre de Décision',
    'rf': 'Forêt Aléatoire',
    'nb': 'Naive Bayes (Gaussian)',
    'gb': 'Gradient Boosting',
    'svc': 'SVM (Support Vector Classifier)',
    'xgb': 'XGBoost',
    'adaboost': 'AdaBoost',
    'lgbm': 'LightGBM',
    'catboost': 'CatBoost',
    'mlp': 'MLP Classifier',
    'nn': 'Neural Network (PyTorch)'
}
TASKS = {
    'classification': {
        'labels': CLASSIFIER_LABELS,
        'getter': 'get_model',
    },
    'regression': {
        'labels': REGRESSION_LABELS,
        'getter': 'get_regressor',
    }
}

def get_model_labels(task):
    return TASKS[task]['labels']

def get_model_getter(task):
    return TASKS[task]['getter']


# Specification of model parameters for the parameter editor UI.
# Each entry is a list of parameter specs with keys:
# - name: parameter name (str)
# - type: 'int'|'float'|'str'|'bool' (str)
# - default: default value
# - choices: optional list of allowed values (if present treated as choice)
# - min, max: optional numeric bounds
# - help: short help string
MODEL_PARAM_SPECS = {
    'knn': [
        {'name': 'n_neighbors', 'type': 'int', 'default': 5, 'min': 1, 'max': 100, 'help': "Nombre de voisins"},
        {'name': 'weights', 'type': 'str', 'default': 'uniform', 'choices': ['uniform', 'distance'], 'help': 'Poids des voisins'},
        {'name': 'algorithm', 'type': 'str', 'default': 'auto', 'choices': ['auto', 'ball_tree', 'kd_tree', 'brute'], 'help': 'Algorithme de recherche'}
    ],
    'logreg': [
        {'name': 'C', 'type': 'float', 'default': 1.0, 'min': 0.0, 'max': 1000.0, 'help': 'Inverse de la régularisation'},
        {'name': 'solver', 'type': 'str', 'default': 'lbfgs', 'choices': ['lbfgs', 'liblinear', 'saga', 'sag', 'newton-cg'], 'help': 'Solveur'}
    ],
    'dt': [
        {'name': 'max_depth', 'type': 'int', 'default': None, 'min': 1, 'max': 100, 'help': 'Profondeur maximale de l\'arbre'},
        {'name': 'criterion', 'type': 'str', 'default': 'gini', 'choices': ['gini', 'entropy'], 'help': 'Critère de séparation'}
    ],
    'rf': [
        {'name': 'n_estimators', 'type': 'int', 'default': 100, 'min': 1, 'max': 1000, 'help': 'Nombre d\'arbres'},
        {'name': 'max_depth', 'type': 'int', 'default': None, 'min': 1, 'max': 100, 'help': 'Profondeur maximale'}
    ],
    'svc': [
        {'name': 'C', 'type': 'float', 'default': 1.0, 'min': 0.0, 'max': 1000.0, 'help': 'Paramètre C'},
        {'name': 'kernel', 'type': 'str', 'default': 'rbf', 'choices': ['linear', 'rbf', 'poly', 'sigmoid'], 'help': 'Noyau du SVM'},
        {'name': 'gamma', 'type': 'str', 'default': 'scale', 'choices': ['scale', 'auto'], 'help': 'Paramètre gamma'}
    ],
    'xgb': [
        {'name': 'n_estimators', 'type': 'int', 'default': 100, 'min': 1, 'max': 1000, 'help': 'Nombre d\'estimators'},
        {'name': 'max_depth', 'type': 'int', 'default': 3, 'min': 1, 'max': 15, 'help': 'Profondeur maximale'},
        {'name': 'learning_rate', 'type': 'float', 'default': 0.1, 'min': 0.0, 'max': 1.0, 'help': 'Taux d\'apprentissage'}
    ],
    'nb': [
        {'name': 'var_smoothing', 'type': 'float', 'default': 1e-9, 'min': 0.0, 'max': 1.0, 'help': 'Smoothing pour GaussianNB'}
    ],
    'gb': [
        {'name': 'n_estimators', 'type': 'int', 'default': 100, 'min': 1, 'max': 1000, 'help': "Nombre d'arbres"},
        {'name': 'learning_rate', 'type': 'float', 'default': 0.1, 'min': 0.0, 'max': 1.0, 'help': 'Taux d\'apprentissage'},
        {'name': 'max_depth', 'type': 'int', 'default': 3, 'min': 1, 'max': 15, 'help': 'Profondeur maximale'}
    ],
    'linear': [
        {'name': 'fit_intercept', 'type': 'bool', 'default': True, 'help': 'Fit intercept'}
    ]

    , 'ridge': [
        {'name': 'alpha', 'type': 'float', 'default': 1.0, 'min': 0.0, 'max': 1000.0, 'help': 'Coefficient de régularisation'},
        {'name': 'fit_intercept', 'type': 'bool', 'default': True, 'help': 'Fit intercept'}
    ]

    , 'rf_reg': [
        {'name': 'n_estimators', 'type': 'int', 'default': 100, 'min': 1, 'max': 1000, 'help': "Nombre d'arbres"},
        {'name': 'max_depth', 'type': 'int', 'default': None, 'min': 1, 'max': 100, 'help': 'Profondeur maximale'}
    ],
    'adaboost': [
        {'name': 'n_estimators', 'type': 'int', 'default': 50, 'min': 1, 'max': 500, 'help': "Nombre d'estimateurs"},
        {'name': 'learning_rate', 'type': 'float', 'default': 1.0, 'min': 0.0, 'max': 2.0, 'help': "Taux d'apprentissage"}
    ],
    'lgbm': [
        {'name': 'n_estimators', 'type': 'int', 'default': 100, 'min': 1, 'max': 1000, 'help': "Nombre d'estimateurs"},
        {'name': 'max_depth', 'type': 'int', 'default': -1, 'min': -1, 'max': 100, 'help': 'Profondeur maximale (-1 = illimitée)'},
        {'name': 'learning_rate', 'type': 'float', 'default': 0.1, 'min': 0.0, 'max': 1.0, 'help': "Taux d'apprentissage"},
        {'name': 'num_leaves', 'type': 'int', 'default': 31, 'min': 2, 'max': 1000, 'help': 'Nombre de feuilles'}
    ],
    'catboost': [
        {'name': 'iterations', 'type': 'int', 'default': 100, 'min': 1, 'max': 1000, 'help': "Nombre d'itérations"},
        {'name': 'depth', 'type': 'int', 'default': 6, 'min': 1, 'max': 16, 'help': 'Profondeur'},
        {'name': 'learning_rate', 'type': 'float', 'default': 0.1, 'min': 0.0, 'max': 1.0, 'help': "Taux d'apprentissage"}
    ],
    'mlp': [
        {'name': 'hidden_layer_sizes', 'type': 'int', 'default': 100, 'min': 10, 'max': 500, 'help': 'Taille de la couche cachée'},
        {'name': 'max_iter', 'type': 'int', 'default': 200, 'min': 50, 'max': 1000, 'help': 'Itérations maximales'},
        {'name': 'learning_rate_init', 'type': 'float', 'default': 0.001, 'min': 0.0001, 'max': 0.1, 'help': "Taux d'apprentissage initial"}
    ],
    'nn': [
        {'name': 'hidden_size', 'type': 'int', 'default': 128, 'min': 32, 'max': 512, 'help': 'Taille de la couche cachée'},
        {'name': 'epochs', 'type': 'int', 'default': 50, 'min': 10, 'max': 200, 'help': 'Nombre d\'époques'},
        {'name': 'batch_size', 'type': 'int', 'default': 32, 'min': 8, 'max': 128, 'help': 'Taille du batch'},
        {'name': 'learning_rate', 'type': 'float', 'default': 0.001, 'min': 0.0001, 'max': 0.1, 'help': "Taux d'apprentissage"}
    ],
    'lasso': [
        {'name': 'alpha', 'type': 'float', 'default': 1.0, 'min': 0.0, 'max': 1000.0, 'help': 'Coefficient de régularisation'},
        {'name': 'max_iter', 'type': 'int', 'default': 1000, 'min': 100, 'max': 10000, 'help': 'Itérations maximales'}
    ],
    'elasticnet': [
        {'name': 'alpha', 'type': 'float', 'default': 1.0, 'min': 0.0, 'max': 1000.0, 'help': 'Coefficient de régularisation'},
        {'name': 'l1_ratio', 'type': 'float', 'default': 0.5, 'min': 0.0, 'max': 1.0, 'help': 'Ratio L1'},
        {'name': 'max_iter', 'type': 'int', 'default': 1000, 'min': 100, 'max': 10000, 'help': 'Itérations maximales'}
    ],
    'svr': [
        {'name': 'C', 'type': 'float', 'default': 1.0, 'min': 0.0, 'max': 1000.0, 'help': 'Paramètre C'},
        {'name': 'kernel', 'type': 'str', 'default': 'rbf', 'choices': ['linear', 'rbf', 'poly', 'sigmoid'], 'help': 'Noyau du SVM'},
        {'name': 'gamma', 'type': 'str', 'default': 'scale', 'choices': ['scale', 'auto'], 'help': 'Paramètre gamma'}
    ],
    'gb_reg': [
        {'name': 'n_estimators', 'type': 'int', 'default': 100, 'min': 1, 'max': 1000, 'help': "Nombre d'arbres"},
        {'name': 'learning_rate', 'type': 'float', 'default': 0.1, 'min': 0.0, 'max': 1.0, 'help': "Taux d'apprentissage"},
        {'name': 'max_depth', 'type': 'int', 'default': 3, 'min': 1, 'max': 15, 'help': 'Profondeur maximale'}
    ],
    'lgbm_reg': [
        {'name': 'n_estimators', 'type': 'int', 'default': 100, 'min': 1, 'max': 1000, 'help': "Nombre d'estimateurs"},
        {'name': 'max_depth', 'type': 'int', 'default': -1, 'min': -1, 'max': 100, 'help': 'Profondeur maximale (-1 = illimitée)'},
        {'name': 'learning_rate', 'type': 'float', 'default': 0.1, 'min': 0.0, 'max': 1.0, 'help': "Taux d'apprentissage"},
        {'name': 'num_leaves', 'type': 'int', 'default': 31, 'min': 2, 'max': 1000, 'help': 'Nombre de feuilles'}
    ],
    'catboost_reg': [
        {'name': 'iterations', 'type': 'int', 'default': 100, 'min': 1, 'max': 1000, 'help': "Nombre d'itérations"},
        {'name': 'depth', 'type': 'int', 'default': 6, 'min': 1, 'max': 16, 'help': 'Profondeur'},
        {'name': 'learning_rate', 'type': 'float', 'default': 0.1, 'min': 0.0, 'max': 1.0, 'help': "Taux d'apprentissage"}
    ],
    'xgb_reg': [
        {'name': 'n_estimators', 'type': 'int', 'default': 100, 'min': 1, 'max': 1000, 'help': "Nombre d'estimateurs"},
        {'name': 'max_depth', 'type': 'int', 'default': 3, 'min': 1, 'max': 15, 'help': 'Profondeur maximale'},
        {'name': 'learning_rate', 'type': 'float', 'default': 0.1, 'min': 0.0, 'max': 1.0, 'help': "Taux d'apprentissage"}
    ],
    'mlp_reg': [
        {'name': 'hidden_layer_sizes', 'type': 'int', 'default': 100, 'min': 10, 'max': 500, 'help': 'Taille de la couche cachée'},
        {'name': 'max_iter', 'type': 'int', 'default': 200, 'min': 50, 'max': 1000, 'help': 'Itérations maximales'},
        {'name': 'learning_rate_init', 'type': 'float', 'default': 0.001, 'min': 0.0001, 'max': 0.1, 'help': "Taux d'apprentissage initial"}
    ]
}

def get_model_param_spec(model_key: str):
    return MODEL_PARAM_SPECS.get(model_key, [])
