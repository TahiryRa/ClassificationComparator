from abc import ABC, abstractmethod

class Model(ABC):
    """
    Interface abstraite pour les modèles de classification.
    """
    @abstractmethod
    def fit(self, X_train, y_train):
        pass

    @abstractmethod
    def predict(self, X_test):
        pass

    @abstractmethod
    def predict_proba(self, X_test):
        pass

    @abstractmethod
    def classifier_metrics(self, y_true, y_pred, y_proba=None, average='binary'):
        """
        Calcule et retourne les métriques de classification pour ce modèle.
        """
        pass
