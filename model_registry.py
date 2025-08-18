"""
Module d'enregistrement des modèles et des labels pour classification et régression.
"""
from regressor_models import REGRESSOR_MODELS


DATASET_LABELS = {
    'iris': 'Iris (sklearn)',
    'wine': 'Vin (sklearn)',
    'breast_cancer': 'Cancer du sein (sklearn)',
    'csv': 'Fichier CSV personnalisé',
    'svm': 'Fichier LIBSVM personnalisé'
}


REGRESSION_LABELS = {
    'linear': 'Régression Linéaire',
    # Ajoutez d'autres labels ici
}
CLASSIFIER_LABELS = {
    'logreg': 'Régression Logistique',
    'knn': 'K plus proches voisins',
    'dt': 'Arbre de Décision',
    'rf': 'Forêt Aléatoire',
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
