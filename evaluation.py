"""
Module d'évaluation des modèles : métriques, matrice de confusion, ROC, export.
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import (accuracy_score, confusion_matrix, precision_score, recall_score, f1_score, roc_auc_score, roc_curve, classification_report)

# Labels lisibles pour modèles et datasets (à utiliser partout)
MODEL_LABELS = {
    'logreg': 'Régression Logistique',
    'knn': 'K plus proches voisins',
    'dt': 'Arbre de Décision',
    'rf': 'Forêt Aléatoire',
    'svc': 'SVM (Support Vector Classifier)',
    'xgb': 'XGBoost'
}
DATASET_LABELS = {
    'iris': 'Iris (sklearn)',
    'wine': 'Vin (sklearn)',
    'breast_cancer': 'Cancer du sein (sklearn)',
    'csv': 'Fichier CSV personnalisé',
    'svm': 'Fichier LIBSVM personnalisé'
}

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

def plot_confusion_and_roc(y_true, y_pred, y_proba, target_names):
    """
    Affiche la matrice de confusion et la courbe ROC côte à côte (si binaire).
    """
    import matplotlib.pyplot as plt
    import seaborn as sns
    from sklearn.metrics import confusion_matrix, roc_curve
    cm = confusion_matrix(y_true, y_pred)
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    # Matrice de confusion
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=target_names, yticklabels=target_names, ax=axes[0])
    axes[0].set_xlabel('Prédit')
    axes[0].set_ylabel('Réel')
    axes[0].set_title('Matrice de confusion')
    # ROC
    if y_proba is not None and len(np.unique(y_true)) == 2:
        fpr, tpr, _ = roc_curve(y_true, y_proba[:,1])
        axes[1].plot(fpr, tpr, label='ROC curve')
        axes[1].plot([0,1], [0,1], 'k--')
        axes[1].set_xlabel('False Positive Rate')
        axes[1].set_ylabel('True Positive Rate')
        axes[1].set_title('ROC Curve')
        axes[1].legend()
    else:
        axes[1].axis('off')
    plt.tight_layout()
    plt.show()

def plot_confusion_roc_metrics(y_true, y_pred, y_proba, target_names, metrics, model_name, model_params, dataset_name, test_size, missing_strategy, scaling):
    """
    Affiche la matrice de confusion, la courbe ROC (si binaire) et les métriques + infos du test côte à côte.
    """
    import matplotlib.pyplot as plt
    import seaborn as sns
    from sklearn.metrics import confusion_matrix, roc_curve
    import numpy as np

    n_panels = 3
    fig, axes = plt.subplots(1, n_panels, figsize=(18, 5))
    # Matrice de confusion
    cm = confusion_matrix(y_true, y_pred)
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=target_names, yticklabels=target_names, ax=axes[0])
    axes[0].set_xlabel('Prédit')
    axes[0].set_ylabel('Réel')
    axes[0].set_title('Matrice de confusion')
    # ROC
    if y_proba is not None and len(np.unique(y_true)) == 2:
        fpr, tpr, _ = roc_curve(y_true, y_proba[:,1])
        axes[1].plot(fpr, tpr, label='ROC curve')
        axes[1].plot([0,1], [0,1], 'k--')
        axes[1].set_xlabel('False Positive Rate')
        axes[1].set_ylabel('True Positive Rate')
        axes[1].set_title('ROC Curve')
        axes[1].legend()
    else:
        axes[1].axis('off')
    # Métriques + infos du test
    axes[2].axis('off')
    info_lines = []
    # Utilisation des labels globaux
    model_label = MODEL_LABELS.get(model_name, model_name)
    dataset_label = DATASET_LABELS.get(dataset_name, dataset_name)
    info_lines.append(f"Modèle : {model_label} ({model_name})")
    if model_params:
        params_str = ', '.join([f"{k}={repr(v)}" for k, v in model_params.items()])
        info_lines.append(f"Paramètres : {params_str}")
    info_lines.append(f"Données : {dataset_label} ({dataset_name})")
    info_lines.append(f"Test size : {test_size}")
    info_lines.append(f"Manquants : {missing_strategy}")
    info_lines.append(f"Scaling : {scaling}")
    info_lines.append("")
    info_lines.append("Métriques :")
    info_lines += [f"{k}: {v:.4f}" if isinstance(v, float) else f"{k}: {v}" for k, v in metrics.items()]
    metrics_text = '\n'.join(info_lines)
    axes[2].text(0, 0.5, metrics_text, fontsize=12, va='center', ha='left', fontfamily='monospace')
    axes[2].set_title('Infos & Métriques')
    plt.tight_layout()
    plt.show()
