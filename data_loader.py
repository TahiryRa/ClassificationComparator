"""
Module de chargement des jeux de données.
"""
import pandas as pd
from sklearn import datasets

def load_dataset(name: str, csv_path: str = None, svm_path: str = None):
    """
    Charge un jeu de données par nom, depuis un CSV utilisateur ou un fichier SVM (libsvm).
    Args:
        name (str): Nom du dataset ('iris', 'wine', 'breast_cancer', 'csv', 'svm').
        csv_path (str): Chemin du fichier CSV si name == 'csv'.
        svm_path (str): Chemin du fichier SVM si name == 'svm'.
    Returns:
        X (pd.DataFrame): Features.
        y (pd.Series): Labels.
        target_names (list): Noms des classes.
    """
    if name == 'iris':
        data = datasets.load_iris(as_frame=True)
        X, y = data.data, data.target
        target_names = data.target_names
    elif name == 'wine':
        data = datasets.load_wine(as_frame=True)
        X, y = data.data, data.target
        target_names = data.target_names
    elif name == 'breast_cancer':
        data = datasets.load_breast_cancer(as_frame=True)
        X, y = data.data, data.target
        target_names = data.target_names
    elif name == 'csv' and csv_path:
        import pandas as pd
        # Try common separators: comma then semicolon
        last_err = None
        for sep in [',', ';']:
            try:
                df = pd.read_csv(csv_path, sep=sep)
                # Basic sanity: must have at least 2 columns
                if df.shape[1] < 2:
                    raise ValueError(f'CSV parsed with separator "{sep}" but contains less than 2 columns')
                X = df.iloc[:, :-1]
                y = df.iloc[:, -1]
                target_names = y.unique().tolist()
                break
            except Exception as e:
                last_err = e
        else:
            # If both attempts failed
            raise ValueError(f"Échec lecture CSV '{csv_path}': {last_err}")
    elif name == 'svm' and svm_path:
        from sklearn.datasets import load_svmlight_file
        X_sparse, y = load_svmlight_file(svm_path)
        import numpy as np
        import pandas as pd
        X = pd.DataFrame(X_sparse.toarray())
        y = pd.Series(y)
        target_names = sorted(list(set(y)))
    else:
        raise ValueError("Nom de dataset inconnu ou chemin CSV/SVM manquant.")
    return X, y, target_names
