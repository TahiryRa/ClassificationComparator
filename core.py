"""
Module centralisant la logique métier pour la classification et la régression.
Utilisable par la CLI et la GUI.
"""
from data_loader import load_dataset
from preprocessing import preprocess_data
from sklearn.model_selection import train_test_split
from evaluation import plot_confusion_roc_metrics, export_metrics
from regressor_models import get_regressor, train_regressor, predict_regressor, regressor_metrics
from classifier_models import get_model, train_model, predict_model, predict_proba_model, classifier_metrics
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score


def run_classification(dataset, model_name, params, test_size, missing, scaling, csv_path=None, svm_path=None, roc=False):
    X, y, target_names = load_dataset(dataset, csv_path, svm_path)
    scaling_val = None if scaling == 'none' else scaling
    X_prep = preprocess_data(X, missing_strategy=missing, scaling=scaling_val)
    X_train, X_test, y_train, y_test = train_test_split(X_prep, y, test_size=test_size, random_state=42, stratify=y)
    model = get_model(model_name, **params)
    model = train_model(model, X_train, y_train)
    y_pred = predict_model(model, X_test)
    y_proba = predict_proba_model(model, X_test) if hasattr(model, 'predict_proba') else None
    average = 'binary' if len(target_names) == 2 else 'macro'
    metrics = classifier_metrics(model, y_test, y_pred, y_proba, average=average)
    return {
        'model': model,
        'X_test': X_test,
        'y_test': y_test,
        'y_pred': y_pred,
        'y_proba': y_proba,
        'target_names': target_names,
        'metrics': metrics,
        'average': average
    }

def run_regression(dataset, model_name, params, test_size, missing, scaling, csv_path=None, svm_path=None):
    X, y, target_names = load_dataset(dataset, csv_path, svm_path)
    scaling_val = None if scaling == 'none' else scaling
    X_prep = preprocess_data(X, missing_strategy=missing, scaling=scaling_val)
    # Pour la régression, on ne peut pas utiliser `stratify=y` (y est continu)
    X_train, X_test, y_train, y_test = train_test_split(X_prep, y, test_size=test_size, random_state=42)
    model = get_regressor(model_name, **params)
    model = train_regressor(model, X_train, y_train)
    y_pred = predict_regressor(model, X_test)
    # regressor_metrics attendu: (model, y_true, y_pred)
    metrics = regressor_metrics(model, y_test, y_pred)
    return {
        'model': model,
        'X_test': X_test,
        'y_test': y_test,
        'y_pred': y_pred,
        'metrics': metrics
    }
