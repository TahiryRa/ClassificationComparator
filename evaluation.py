"""
Module d'évaluation des modèles : métriques, matrice de confusion, ROC, export.
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import (accuracy_score, confusion_matrix, precision_score, recall_score, f1_score, roc_auc_score, roc_curve, classification_report)

def evaluate_model(y_true, y_pred, y_proba=None, average='binary'):
    """
    Calcule et retourne les métriques principales.
    """
    metrics = {
        'accuracy': accuracy_score(y_true, y_pred),
        'precision': precision_score(y_true, y_pred, average=average, zero_division=0),
        'recall': recall_score(y_true, y_pred, average=average, zero_division=0),
        'f1_score': f1_score(y_true, y_pred, average=average, zero_division=0),
    }
    if y_proba is not None and len(np.unique(y_true)) == 2:
        # Accepte aussi bien un vecteur (proba classe 1) qu'une matrice (proba pour chaque classe)
        if y_proba.ndim == 1:
            metrics['roc_auc'] = roc_auc_score(y_true, y_proba)
        else:
            metrics['roc_auc'] = roc_auc_score(y_true, y_proba[:,1])
    return metrics

def plot_confusion_matrix(y_true, y_pred, target_names):
    """
    Affiche la matrice de confusion.
    """
    cm = confusion_matrix(y_true, y_pred)
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=target_names, yticklabels=target_names)
    plt.xlabel('Prédit')
    plt.ylabel('Réel')
    plt.title('Matrice de confusion')
    plt.show()

def plot_roc_curve(y_true, y_proba):
    """
    Affiche la courbe ROC pour un problème binaire.
    """
    fpr, tpr, _ = roc_curve(y_true, y_proba[:,1])
    plt.plot(fpr, tpr, label='ROC curve')
    plt.plot([0,1], [0,1], 'k--')
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title('ROC Curve')
    plt.legend()
    plt.show()

def export_metrics(metrics: dict, filename: str):
    """
    Exporte les métriques dans un fichier CSV ou TXT.
    """
    df = pd.DataFrame([metrics])
    if filename.endswith('.csv'):
        df.to_csv(filename, index=False)
    else:
        df.to_string(open(filename, 'w'))
