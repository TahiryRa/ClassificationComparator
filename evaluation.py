"""
Module d'évaluation des modèles : métriques, matrice de confusion, ROC, export.
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from sklearn.metrics import (confusion_matrix, roc_curve)
from model_registry import CLASSIFIER_LABELS, DATASET_LABELS


def default_classifier_metrics(y_true, y_pred, y_proba=None, average='binary'):
    """
    Calcul centralisé des métriques de classification utilisé par les modèles.
    """
    from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
    import numpy as np
    metrics = {
        'accuracy': accuracy_score(y_true, y_pred),
        'precision': precision_score(y_true, y_pred, average=average, zero_division=0),
        'recall': recall_score(y_true, y_pred, average=average, zero_division=0),
        'f1_score': f1_score(y_true, y_pred, average=average, zero_division=0),
    }
    if y_proba is not None and len(np.unique(y_true)) == 2:
        if getattr(y_proba, 'ndim', None) == 1:
            metrics['roc_auc'] = roc_auc_score(y_true, y_proba)
        else:
            metrics['roc_auc'] = roc_auc_score(y_true, y_proba[:, 1])
    return metrics

def export_metrics(metrics: dict, filename: str):
    """
    Exporte les métriques dans un fichier CSV ou TXT.
    """
    df = pd.DataFrame([metrics])
    if filename.endswith('.csv'):
        df.to_csv(filename, index=False)
    else:
        # Utiliser un context manager pour s'assurer de la fermeture du fichier
        with open(filename, 'w') as f:
            f.write(df.to_string())

def plot_confusion_matrix_panel(y_true, y_pred, target_names, axes, i):
    """
    Affiche la matrice de confusion sur le subplot axes[i].
    """
    cm = confusion_matrix(y_true, y_pred)
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=target_names, yticklabels=target_names, ax=axes[i])
    axes[i].set_xlabel('Prédit')
    axes[i].set_ylabel('Réel')
    axes[i].set_title('Matrice de confusion')

def plot_roc_panel(y_true, y_proba, axes, i):
    """
    Affiche la courbe ROC sur le subplot axes[i] si binaire, sinon désactive le subplot.
    """
    if y_proba is not None and len(np.unique(y_true)) == 2:
        fpr, tpr, _ = roc_curve(y_true, y_proba[:,1])
        axes[i].plot(fpr, tpr, label='ROC curve')
        axes[i].plot([0,1], [0,1], 'k--')
        axes[i].set_xlabel('False Positive Rate')
        axes[i].set_ylabel('True Positive Rate')
        axes[i].set_title('ROC Curve')
        axes[i].legend()
    else:
        axes[i].axis('off')

def plot_infos_metrics_panel(metrics, model_name, model_params, dataset_name, test_size, missing_strategy, scaling, axes, i, dataset_path=None):
    """
    Affiche les infos du test et les métriques sur le subplot axes[i].
    """
    axes[i].axis('off')
    model_label = CLASSIFIER_LABELS.get(model_name, model_name)
    dataset_label = DATASET_LABELS.get(dataset_name, dataset_name)
    info_lines = [
        f"Modèle : {model_label} ({model_name})"
    ]
    if model_params:
        params_str = ', '.join([f"{k}={repr(v)}" for k, v in model_params.items()])
        info_lines.append(f"Paramètres : {params_str}")
    info_lines.append(f"Données : {dataset_label} ({dataset_name})")
    if dataset_path:
        info_lines.append(f"Fichier : {os.path.basename(dataset_path)}")
    info_lines.append(f"Test size : {test_size}")
    info_lines.append(f"Manquants : {missing_strategy}")
    info_lines.append(f"Scaling : {scaling}")
    info_lines.append("")
    info_lines.append("Métriques :")
    info_lines += [f"{k}: {v:.4f}" if isinstance(v, float) else f"{k}: {v}" for k, v in metrics.items()]
    metrics_text = '\n'.join(info_lines)
    axes[i].text(0, 0.5, metrics_text, fontsize=12, va='center', ha='left', fontfamily='monospace')
    axes[i].set_title('Infos & Métriques')

def plot_confusion_roc_metrics(y_true, y_pred, y_proba, target_names, metrics, model_name, model_params, dataset_name, test_size, missing_strategy, scaling, dataset_path=None):
    """
    Affiche la matrice de confusion, la courbe ROC (si binaire) et les métriques + infos du test côte à côte.
    """
    n_panels = 3
    fig, axes = plt.subplots(1, n_panels, figsize=(18, 5))
    plot_confusion_matrix_panel(y_true, y_pred, target_names, axes, 2)
    plot_roc_panel(y_true, y_proba, axes, 1)
    plot_infos_metrics_panel(metrics, model_name, model_params, dataset_name, test_size, missing_strategy, scaling, axes, 0, dataset_path=dataset_path)
    plt.tight_layout()
    plt.show()
