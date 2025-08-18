class BaseRegressor:
    """
    Classe de base pour tous les modèles de régression.
    """
    def fit(self, X, y):
        raise NotImplementedError("La méthode fit doit être implémentée.")

    def predict(self, X):
        raise NotImplementedError("La méthode predict doit être implémentée.")


    def get_name(self):
        return self.__class__.__name__

    def regressor_metrics(self, y_true, y_pred):
        """
        Calcule et retourne les métriques de régression pour ce modèle.
        """
        raise NotImplementedError("La méthode regressor_metrics doit être implémentée.")
