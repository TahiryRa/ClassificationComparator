try:
    import torch
    import torch.nn as nn
    import torch.optim as optim
    from torch.utils.data import TensorDataset, DataLoader
    _torch_available = True
    
    class SimpleNN(nn.Module):
        """Réseau de neurones simple avec PyTorch"""
        def __init__(self, input_size, hidden_size, num_classes):
            super(SimpleNN, self).__init__()
            self.fc1 = nn.Linear(input_size, hidden_size)
            self.relu = nn.ReLU()
            self.fc2 = nn.Linear(hidden_size, hidden_size // 2)
            self.fc3 = nn.Linear(hidden_size // 2, num_classes)
            
        def forward(self, x):
            out = self.fc1(x)
            out = self.relu(out)
            out = self.fc2(out)
            out = self.relu(out)
            out = self.fc3(out)
            return out
            
except ImportError:
    _torch_available = False
    SimpleNN = None

import numpy as np
from .base import Model


class NeuralNetworkModel(Model):
    """
    Wrapper pour un réseau de neurones PyTorch
    """
    def __init__(self, hidden_size: int = 128, epochs: int = 50, batch_size: int = 32, learning_rate: float = 0.001):
        if not _torch_available:
            raise ImportError("PyTorch n'est pas installé. Faites 'pip install torch'.")
        
        self.hidden_size = hidden_size
        self.epochs = epochs
        self.batch_size = batch_size
        self.learning_rate = learning_rate
        self._model = None
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

    def fit(self, X_train, y_train):
        X_train = np.array(X_train, dtype=np.float32)
        y_train = np.array(y_train, dtype=np.int64)
        
        input_size = X_train.shape[1]
        num_classes = len(np.unique(y_train))
        
        self._model = SimpleNN(input_size, self.hidden_size, num_classes).to(self.device)
        
        criterion = nn.CrossEntropyLoss()
        optimizer = optim.Adam(self._model.parameters(), lr=self.learning_rate)
        
        X_tensor = torch.from_numpy(X_train).to(self.device)
        y_tensor = torch.from_numpy(y_train).to(self.device)
        
        dataset = TensorDataset(X_tensor, y_tensor)
        dataloader = DataLoader(dataset, batch_size=self.batch_size, shuffle=True)
        
        self._model.train()
        for epoch in range(self.epochs):
            for inputs, labels in dataloader:
                optimizer.zero_grad()
                outputs = self._model(inputs)
                loss = criterion(outputs, labels)
                loss.backward()
                optimizer.step()
        
        return self

    def predict(self, X_test):
        self._model.eval()
        X_test = np.array(X_test, dtype=np.float32)
        X_tensor = torch.from_numpy(X_test).to(self.device)
        
        with torch.no_grad():
            outputs = self._model(X_tensor)
            _, predicted = torch.max(outputs, 1)
        
        return predicted.cpu().numpy()

    def predict_proba(self, X_test):
        self._model.eval()
        X_test = np.array(X_test, dtype=np.float32)
        X_tensor = torch.from_numpy(X_test).to(self.device)
        
        with torch.no_grad():
            outputs = self._model(X_tensor)
            proba = torch.softmax(outputs, dim=1)
        
        return proba.cpu().numpy()
