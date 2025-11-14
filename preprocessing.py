"""
Module de prétraitement des données : gestion des valeurs manquantes, standardisation, normalisation.
"""
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, MinMaxScaler

def preprocess_data(X: pd.DataFrame, missing_strategy='mean', scaling=None):
    """
    Prétraite les données : imputation et scaling.
    Args:
        X (pd.DataFrame): Données d'entrée.
        missing_strategy (str): Stratégie d'imputation ('mean', 'median', 'most_frequent').
        scaling (str): 'standard' pour StandardScaler, 'minmax' pour MinMaxScaler, None sinon.
    Returns:
        X_prep (pd.DataFrame): Données prétraitées.
    """
    if X is None :
        raise ValueError("Les données d'entrée (X) sont None.")
    if X.empty:
        raise ValueError("Les données d'entrée (X) sont vides")

    # Imputation des valeurs manquantes
    imputer = SimpleImputer(strategy=missing_strategy)
    X_imp = pd.DataFrame(imputer.fit_transform(X), columns=X.columns)
    # Scaling
    if scaling == 'standard':
        scaler = StandardScaler()
        X_scaled = pd.DataFrame(scaler.fit_transform(X_imp), columns=X.columns)
        return X_scaled
    elif scaling == 'minmax':
        scaler = MinMaxScaler()
        X_scaled = pd.DataFrame(scaler.fit_transform(X_imp), columns=X.columns)
        return X_scaled
    else:
        return X_imp
