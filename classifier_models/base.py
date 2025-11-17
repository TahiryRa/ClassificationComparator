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

    def classifier_metrics(self, y_true, y_pred, y_proba=None, average='binary'):
        """
        Implémentation par défaut des métriques de classification.
        Les classes modèles peuvent s'en remettre à cette méthode au
        lieu d'implémenter leur propre méthode (réduction de duplication).
        """
        from evaluation import default_classifier_metrics
        return default_classifier_metrics(y_true, y_pred, y_proba, average=average)
