"""
Interface web Streamlit pour ClassificationComparator.
"""
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import traceback
import tempfile
from core import run_classification, run_regression
from model_registry import get_model_labels, DATASET_LABELS, get_model_param_spec
from sklearn.metrics import confusion_matrix, roc_curve
import numpy as np

# Configuration de la page
st.set_page_config(
    page_title="ClassificationComparator",
    page_icon="📊",
    layout="wide"
)

def plot_confusion_matrix_streamlit(y_true, y_pred, target_names):
    """Affiche la matrice de confusion."""
    cm = confusion_matrix(y_true, y_pred)
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=target_names, yticklabels=target_names, ax=ax)
    ax.set_xlabel('Prédit')
    ax.set_ylabel('Réel')
    ax.set_title('Matrice de confusion')
    return fig

def plot_roc_curve_streamlit(y_true, y_proba):
    """Affiche la courbe ROC pour classification binaire."""
    if y_proba is not None and len(np.unique(y_true)) == 2:
        fpr, tpr, _ = roc_curve(y_true, y_proba[:, 1])
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.plot(fpr, tpr, label='Courbe ROC')
        ax.plot([0, 1], [0, 1], 'k--', label='Aléatoire')
        ax.set_xlabel('Taux de faux positifs')
        ax.set_ylabel('Taux de vrais positifs')
        ax.set_title('Courbe ROC')
        ax.legend()
        ax.grid(True, alpha=0.3)
        return fig
    return None

def plot_regression_results(y_test, y_pred):
    """Affiche le graphique de comparaison pour la régression."""
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.scatter(y_test, y_pred, alpha=0.7)
    ax.plot([min(y_test), max(y_test)], [min(y_test), max(y_test)], 'r--', linewidth=2)
    ax.set_xlabel('Valeurs réelles')
    ax.set_ylabel('Prédictions')
    ax.set_title('Comparaison valeurs réelles vs prédictions')
    ax.grid(True, alpha=0.3)
    return fig

def main():
    st.title("📊 ClassificationComparator - Interface Web")
    st.markdown("---")
    
    # Sidebar pour les paramètres principaux
    st.sidebar.header("Configuration")
    
    # Sélection de la tâche
    task = st.sidebar.selectbox(
        "Tâche",
        options=["classification", "regression"],
        format_func=lambda x: "Classification" if x == "classification" else "Régression"
    )
    
    # Sélection du jeu de données
    st.sidebar.subheader("Jeu de données")
    dataset_key = st.sidebar.selectbox(
        "Choisir un jeu de données",
        options=list(DATASET_LABELS.keys()),
        format_func=lambda x: DATASET_LABELS[x]
    )
    
    # Gestion des fichiers CSV et LIBSVM
    csv_path = None
    svm_path = None
    
    if str(dataset_key).startswith('csv'):
        csv_file = st.sidebar.file_uploader(
            "Charger un fichier CSV",
            type=['csv'],
            help="Le fichier doit avoir la colonne cible en dernière position"
        )
        if csv_file is not None:
            # Utiliser tempfile pour la sécurité et la compatibilité cross-platform
            with tempfile.NamedTemporaryFile(mode='wb', suffix='.csv', delete=False) as tmp_file:
                tmp_file.write(csv_file.getbuffer())
                csv_path = tmp_file.name
    
    if dataset_key == 'svm':
        svm_file = st.sidebar.file_uploader(
            "Charger un fichier LIBSVM",
            type=['svm'],
            help="Format LIBSVM"
        )
        if svm_file is not None:
            # Utiliser tempfile pour la sécurité et la compatibilité cross-platform
            with tempfile.NamedTemporaryFile(mode='wb', suffix='.svm', delete=False) as tmp_file:
                tmp_file.write(svm_file.getbuffer())
                svm_path = tmp_file.name
    
    # Sélection du modèle
    st.sidebar.subheader("Modèle")
    model_labels = get_model_labels(task)
    model_keys = list(model_labels.keys())
    model_key = st.sidebar.selectbox(
        "Choisir un modèle",
        options=model_keys,
        format_func=lambda x: model_labels[x]
    )
    
    # Paramètres de preprocessing
    st.sidebar.subheader("Prétraitement")
    
    test_size = st.sidebar.slider(
        "Proportion du jeu de test",
        min_value=0.1,
        max_value=0.5,
        value=0.2,
        step=0.05,
        help="Proportion des données utilisées pour le test"
    )
    
    missing = st.sidebar.selectbox(
        "Stratégie pour valeurs manquantes",
        options=['mean', 'median', 'most_frequent'],
        format_func=lambda x: {
            'mean': 'Moyenne',
            'median': 'Médiane',
            'most_frequent': 'Plus fréquent'
        }[x]
    )
    
    scaling = st.sidebar.selectbox(
        "Normalisation",
        options=['none', 'standard', 'minmax'],
        format_func=lambda x: {
            'none': 'Aucune',
            'standard': 'Standardisation (Z-score)',
            'minmax': 'MinMax (0-1)'
        }[x]
    )
    
    # Option ROC pour classification binaire
    show_roc = False
    if task == 'classification':
        show_roc = st.sidebar.checkbox(
            "Afficher la courbe ROC",
            value=False,
            help="Uniquement pour classification binaire"
        )
    
    # Section principale : Paramètres du modèle
    st.header("Paramètres du modèle")
    
    # Obtenir les spécifications des paramètres
    param_specs = get_model_param_spec(model_key)
    model_params = {}
    
    if param_specs:
        cols = st.columns(3)
        for idx, param_spec in enumerate(param_specs):
            col = cols[idx % 3]
            param_name = param_spec['name']
            param_type = param_spec['type']
            param_default = param_spec.get('default')
            param_help = param_spec.get('help', '')
            
            with col:
                if param_type == 'int':
                    if 'choices' in param_spec:
                        value = st.selectbox(
                            param_name,
                            options=param_spec['choices'],
                            help=param_help,
                            key=f"param_{param_name}"
                        )
                    else:
                        min_val = param_spec.get('min', 1)
                        max_val = param_spec.get('max', 100)
                        if param_default is None:
                            # Pour les valeurs None, on utilise un checkbox
                            use_default = st.checkbox(f"Utiliser valeur par défaut pour {param_name}", value=True, key=f"use_default_{param_name}")
                            if use_default:
                                value = None
                            else:
                                value = st.number_input(
                                    param_name,
                                    min_value=min_val,
                                    max_value=max_val,
                                    value=min_val,
                                    step=1,
                                    help=param_help,
                                    key=f"param_{param_name}"
                                )
                        else:
                            value = st.number_input(
                                param_name,
                                min_value=min_val,
                                max_value=max_val,
                                value=int(param_default),
                                step=1,
                                help=param_help,
                                key=f"param_{param_name}"
                            )
                elif param_type == 'float':
                    min_val = param_spec.get('min', 0.0)
                    max_val = param_spec.get('max', 1.0)
                    value = st.number_input(
                        param_name,
                        min_value=min_val,
                        max_value=max_val,
                        value=float(param_default) if param_default is not None else min_val,
                        step=(max_val - min_val) / 100,
                        format="%.4f",
                        help=param_help,
                        key=f"param_{param_name}"
                    )
                elif param_type == 'bool':
                    value = st.checkbox(
                        param_name,
                        value=bool(param_default) if param_default is not None else False,
                        help=param_help,
                        key=f"param_{param_name}"
                    )
                elif param_type == 'str':
                    if 'choices' in param_spec:
                        value = st.selectbox(
                            param_name,
                            options=param_spec['choices'],
                            index=param_spec['choices'].index(param_default) if param_default in param_spec['choices'] else 0,
                            help=param_help,
                            key=f"param_{param_name}"
                        )
                    else:
                        value = st.text_input(
                            param_name,
                            value=str(param_default) if param_default is not None else '',
                            help=param_help,
                            key=f"param_{param_name}"
                        )
                else:
                    value = param_default
                
                if value is not None:
                    model_params[param_name] = value
    else:
        st.info("Ce modèle n'a pas de paramètres configurables dans l'interface.")
    
    # Bouton pour lancer l'entraînement
    st.markdown("---")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        run_button = st.button("🚀 Lancer l'entraînement et l'évaluation", type="primary", use_container_width=True)
    
    # Exécution
    if run_button:
        # Validation
        if str(dataset_key).startswith('csv') and not csv_path:
            st.error("⚠️ Veuillez charger un fichier CSV.")
            return
        
        if dataset_key == 'svm' and not svm_path:
            st.error("⚠️ Veuillez charger un fichier LIBSVM.")
            return
        
        try:
            with st.spinner('⏳ Entraînement en cours...'):
                if task == 'classification':
                    result = run_classification(
                        dataset=dataset_key,
                        model_name=model_key,
                        params=model_params,
                        test_size=test_size,
                        missing=missing,
                        scaling=scaling,
                        csv_path=csv_path,
                        svm_path=svm_path,
                        roc=show_roc
                    )
                    
                    st.success("✅ Entraînement terminé avec succès!")
                    
                    # Affichage des métriques
                    st.header("📈 Résultats")
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.subheader("Métriques de performance")
                        metrics_df = pd.DataFrame([result['metrics']])
                        st.dataframe(metrics_df.T.rename(columns={0: 'Valeur'}), use_container_width=True)
                        
                        # Export direct des métriques en CSV
                        csv_data = metrics_df.to_csv(index=False)
                        st.download_button(
                            label="💾 Télécharger les métriques (CSV)",
                            data=csv_data,
                            file_name="metrics.csv",
                            mime="text/csv"
                        )
                    
                    with col2:
                        st.subheader("Configuration utilisée")
                        config = {
                            "Modèle": model_labels[model_key],
                            "Dataset": DATASET_LABELS[dataset_key],
                            "Test size": f"{test_size*100}%",
                            "Stratégie manquants": missing,
                            "Normalisation": scaling,
                            "Paramètres": model_params if model_params else "Par défaut"
                        }
                        st.json(config)
                    
                    # Visualisations
                    st.markdown("---")
                    st.subheader("Visualisations")
                    
                    viz_col1, viz_col2 = st.columns(2)
                    
                    with viz_col1:
                        st.write("**Matrice de confusion**")
                        fig_cm = plot_confusion_matrix_streamlit(
                            result['y_test'],
                            result['y_pred'],
                            result['target_names']
                        )
                        st.pyplot(fig_cm)
                    
                    with viz_col2:
                        if show_roc and result['y_proba'] is not None:
                            st.write("**Courbe ROC**")
                            fig_roc = plot_roc_curve_streamlit(
                                result['y_test'],
                                result['y_proba']
                            )
                            if fig_roc:
                                st.pyplot(fig_roc)
                            else:
                                st.info("La courbe ROC n'est disponible que pour la classification binaire.")
                        else:
                            st.info("Cochez 'Afficher la courbe ROC' pour la visualiser (classification binaire uniquement).")
                
                else:  # regression
                    result = run_regression(
                        dataset=dataset_key,
                        model_name=model_key,
                        params=model_params,
                        test_size=test_size,
                        missing=missing,
                        scaling=scaling,
                        csv_path=csv_path,
                        svm_path=svm_path
                    )
                    
                    st.success("✅ Entraînement terminé avec succès!")
                    
                    # Affichage des métriques
                    st.header("📈 Résultats de régression")
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.subheader("Métriques de performance")
                        metrics_df = pd.DataFrame([result['metrics']])
                        st.dataframe(metrics_df.T.rename(columns={0: 'Valeur'}), use_container_width=True)
                        
                        # Export direct des métriques en CSV
                        csv_data = metrics_df.to_csv(index=False)
                        st.download_button(
                            label="💾 Télécharger les métriques (CSV)",
                            data=csv_data,
                            file_name="metrics_regression.csv",
                            mime="text/csv"
                        )
                    
                    with col2:
                        st.subheader("Configuration utilisée")
                        config = {
                            "Modèle": model_labels.get(model_key, model_key),
                            "Dataset": DATASET_LABELS[dataset_key],
                            "Test size": f"{test_size*100}%",
                            "Stratégie manquants": missing,
                            "Normalisation": scaling,
                            "Paramètres": model_params if model_params else "Par défaut"
                        }
                        st.json(config)
                    
                    # Visualisation
                    st.markdown("---")
                    st.subheader("Visualisation")
                    fig_reg = plot_regression_results(result['y_test'], result['y_pred'])
                    st.pyplot(fig_reg)
        
        except Exception as e:
            st.error(f"❌ Erreur lors de l'exécution : {str(e)}")
            with st.expander("Détails de l'erreur"):
                st.code(traceback.format_exc())
        finally:
            # Nettoyage des fichiers temporaires
            import os
            if csv_path and os.path.exists(csv_path):
                try:
                    os.unlink(csv_path)
                except Exception:
                    pass  # Ignorer les erreurs de nettoyage
            if svm_path and os.path.exists(svm_path):
                try:
                    os.unlink(svm_path)
                except Exception:
                    pass  # Ignorer les erreurs de nettoyage

if __name__ == "__main__":
    main()
