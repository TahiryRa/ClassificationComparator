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
