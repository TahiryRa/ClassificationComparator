"""
Module d'enregistrement des modèles et des labels pour classification et régression.
"""
from regressor_models import REGRESSOR_MODELS


DATASET_LABELS = {
    'iris': 'Iris (sklearn)',
    'wine': 'Vin (sklearn)',
    'breast_cancer': 'Cancer du sein (sklearn)',
    'csv_comma': 'Fichier CSV personnalisé (virgule)',
    'csv_semicolon': 'Fichier CSV personnalisé (point-virgule)',
    'svm': 'Fichier LIBSVM personnalisé'
}


REGRESSION_LABELS = {
    'linear': 'Régression Linéaire',
    'ridge': 'Ridge Regression'
    # Ajoutez d'autres labels ici
}
CLASSIFIER_LABELS = {
    'logreg': 'Régression Logistique',
    'knn': 'K plus proches voisins',
    'dt': 'Arbre de Décision',
    'rf': 'Forêt Aléatoire',
    'nb': 'Naive Bayes (Gaussian)',
    'svc': 'SVM (Support Vector Classifier)',
    'xgb': 'XGBoost'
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
    ]
}

def get_model_param_spec(model_key: str):
    return MODEL_PARAM_SPECS.get(model_key, [])
