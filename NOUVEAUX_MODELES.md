# Nouveaux Modèles Ajoutés

## 📊 Résumé des Ajouts

Ce document liste tous les nouveaux modèles de classification et de régression ajoutés au projet ClassificationComparator.

---

## 🎯 Modèles de Classification

### 1. **AdaBoost** (`adaboost`)
- **Bibliothèque**: scikit-learn
- **Type**: Ensemble learning (Boosting)
- **Paramètres**:
  - `n_estimators`: Nombre d'estimateurs (défaut: 50, min: 1, max: 500)
  - `learning_rate`: Taux d'apprentissage (défaut: 1.0, min: 0.0, max: 2.0)
- **Avantages**: Performant, réduit le biais, adaptatif
- **Fichier**: `classifier_models/adaboost.py`

### 2. **LightGBM** (`lgbm`)
- **Bibliothèque**: lightgbm (non-sklearn)
- **Type**: Gradient Boosting
- **Paramètres**:
  - `n_estimators`: Nombre d'estimateurs (défaut: 100)
  - `max_depth`: Profondeur maximale (défaut: -1 = illimitée)
  - `learning_rate`: Taux d'apprentissage (défaut: 0.1)
  - `num_leaves`: Nombre de feuilles (défaut: 31)
- **Avantages**: Très rapide, efficace en mémoire, performant sur grands datasets
- **Fichier**: `classifier_models/lightgbm_model.py`

### 3. **CatBoost** (`catboost`)
- **Bibliothèque**: catboost (non-sklearn)
- **Type**: Gradient Boosting
- **Paramètres**:
  - `iterations`: Nombre d'itérations (défaut: 100)
  - `depth`: Profondeur (défaut: 6)
  - `learning_rate`: Taux d'apprentissage (défaut: 0.1)
- **Avantages**: Gère bien les variables catégorielles, robuste au surapprentissage
- **Fichier**: `classifier_models/catboost_model.py`

### 4. **MLP Classifier** (`mlp`)
- **Bibliothèque**: scikit-learn
- **Type**: Réseau de neurones (Multi-Layer Perceptron)
- **Paramètres**:
  - `hidden_layer_sizes`: Taille de la couche cachée (défaut: 100)
  - `max_iter`: Itérations maximales (défaut: 200)
  - `learning_rate_init`: Taux d'apprentissage initial (défaut: 0.001)
- **Avantages**: Capture des relations non-linéaires complexes
- **Fichier**: `classifier_models/mlp_classifier.py`

### 5. **Neural Network PyTorch** (`nn`)
- **Bibliothèque**: PyTorch (non-sklearn)
- **Type**: Réseau de neurones profond
- **Paramètres**:
  - `hidden_size`: Taille de la couche cachée (défaut: 128)
  - `epochs`: Nombre d'époques (défaut: 50)
  - `batch_size`: Taille du batch (défaut: 32)
  - `learning_rate`: Taux d'apprentissage (défaut: 0.001)
- **Avantages**: Flexibilité maximale, support GPU, deep learning
- **Architecture**: 3 couches (input → hidden → hidden/2 → output) avec ReLU
- **Fichier**: `classifier_models/neural_network.py`

---

## 📈 Modèles de Régression

### 1. **Lasso Regression** (`lasso`)
- **Bibliothèque**: scikit-learn
- **Type**: Régression linéaire avec régularisation L1
- **Paramètres**:
  - `alpha`: Coefficient de régularisation (défaut: 1.0)
  - `max_iter`: Itérations maximales (défaut: 1000)
- **Avantages**: Sélection de features automatique, réduit la complexité
- **Fichier**: `regressor_models/lasso_regressor.py`

### 2. **ElasticNet Regression** (`elasticnet`)
- **Bibliothèque**: scikit-learn
- **Type**: Régression linéaire avec régularisation L1 + L2
- **Paramètres**:
  - `alpha`: Coefficient de régularisation (défaut: 1.0)
  - `l1_ratio`: Ratio L1 (défaut: 0.5, 0=Ridge, 1=Lasso)
  - `max_iter`: Itérations maximales (défaut: 1000)
- **Avantages**: Combine les avantages de Ridge et Lasso
- **Fichier**: `regressor_models/elasticnet_regressor.py`

### 3. **Support Vector Regression** (`svr`)
- **Bibliothèque**: scikit-learn
- **Type**: SVM pour la régression
- **Paramètres**:
  - `C`: Paramètre de régularisation (défaut: 1.0)
  - `kernel`: Type de noyau (défaut: 'rbf', choix: linear, rbf, poly, sigmoid)
  - `gamma`: Paramètre gamma (défaut: 'scale')
- **Avantages**: Performant en haute dimension, robuste aux outliers
- **Fichier**: `regressor_models/svr_regressor.py`

### 4. **Gradient Boosting Regressor** (`gb_reg`)
- **Bibliothèque**: scikit-learn
- **Type**: Ensemble learning (Boosting)
- **Paramètres**:
  - `n_estimators`: Nombre d'arbres (défaut: 100)
  - `learning_rate`: Taux d'apprentissage (défaut: 0.1)
  - `max_depth`: Profondeur maximale (défaut: 3)
- **Avantages**: Très performant, capture les interactions complexes
- **Fichier**: `regressor_models/gradient_boosting_regressor.py`

### 5. **LightGBM Regressor** (`lgbm_reg`)
- **Bibliothèque**: lightgbm (non-sklearn)
- **Type**: Gradient Boosting
- **Paramètres**: Identiques à la version classification
- **Avantages**: Rapide, efficace, performant sur grands datasets
- **Fichier**: `regressor_models/lightgbm_regressor.py`

### 6. **CatBoost Regressor** (`catboost_reg`)
- **Bibliothèque**: catboost (non-sklearn)
- **Type**: Gradient Boosting
- **Paramètres**: Identiques à la version classification
- **Avantages**: Robuste, gère bien les features catégorielles
- **Fichier**: `regressor_models/catboost_regressor.py`

### 7. **XGBoost Regressor** (`xgb_reg`)
- **Bibliothèque**: xgboost (non-sklearn)
- **Type**: Gradient Boosting
- **Paramètres**:
  - `n_estimators`: Nombre d'estimateurs (défaut: 100)
  - `max_depth`: Profondeur maximale (défaut: 3)
  - `learning_rate`: Taux d'apprentissage (défaut: 0.1)
- **Avantages**: Très performant, optimisé, parallélisé
- **Fichier**: `regressor_models/xgboost_regressor.py`

### 8. **MLP Regressor** (`mlp_reg`)
- **Bibliothèque**: scikit-learn
- **Type**: Réseau de neurones
- **Paramètres**: Identiques au MLP Classifier
- **Avantages**: Capture les relations non-linéaires
- **Fichier**: `regressor_models/mlp_regressor.py`

---

## 📦 Dépendances Ajoutées

Les nouvelles bibliothèques suivantes ont été ajoutées au fichier `requirements.txt`:

```txt
lightgbm     # Pour LightGBM (classification et régression)
catboost     # Pour CatBoost (classification et régression)
torch        # Pour Neural Network PyTorch
```

---

## 🚀 Utilisation

### Exemple de Code

```python
# Classification avec LightGBM
from classifier_models import get_model

model = get_model('lgbm', n_estimators=150, learning_rate=0.05)
model.fit(X_train, y_train)
predictions = model.predict(X_test)

# Régression avec CatBoost
from regressor_models import get_regressor

model = get_regressor('catboost_reg', iterations=200, depth=8)
model.fit(X_train, y_train)
predictions = model.predict(X_test)

# Neural Network PyTorch
model = get_model('nn', hidden_size=256, epochs=100, batch_size=64)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
```

---

## 📊 Comparaison des Modèles

### Classification

| Modèle | Vitesse | Précision | Interprétabilité | GPU Support |
|--------|---------|-----------|------------------|-------------|
| AdaBoost | Moyenne | Haute | Moyenne | ❌ |
| LightGBM | Très haute | Très haute | Faible | ✅ (optionnel) |
| CatBoost | Haute | Très haute | Moyenne | ✅ (optionnel) |
| MLP | Moyenne | Haute | Très faible | ❌ |
| Neural Network (PyTorch) | Variable | Très haute | Très faible | ✅ |

### Régression

| Modèle | Vitesse | Performance | Robustesse | Complexité |
|--------|---------|-------------|------------|------------|
| Lasso | Très haute | Moyenne | Moyenne | Faible |
| ElasticNet | Très haute | Moyenne-Haute | Moyenne | Faible |
| SVR | Moyenne | Haute | Haute | Moyenne |
| Gradient Boosting | Moyenne | Très haute | Haute | Haute |
| LightGBM | Très haute | Très haute | Haute | Moyenne |
| CatBoost | Haute | Très haute | Très haute | Moyenne |
| XGBoost | Haute | Très haute | Haute | Moyenne |
| MLP | Moyenne | Haute | Moyenne | Haute |

---

## 🔧 Mise à Jour des Fichiers

Les fichiers suivants ont été mis à jour:

1. **`requirements.txt`**: Ajout de lightgbm, catboost, torch
2. **`model_registry.py`**: 
   - Ajout des labels pour tous les nouveaux modèles
   - Ajout des spécifications de paramètres (MODEL_PARAM_SPECS)
3. **`classifier_models/__init__.py`**: 
   - Import des nouveaux modèles
   - Mise à jour de la fonction `get_model()`
4. **`regressor_models/__init__.py`**: 
   - Import des nouveaux modèles
   - Mise à jour de REGRESSOR_MODELS et `get_regressor()`

---

## ✅ Tests Recommandés

Pour vérifier que tout fonctionne:

```python
# Test rapide de tous les nouveaux modèles de classification
from classifier_models import get_model
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split

X, y = make_classification(n_samples=1000, n_features=20, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

for model_name in ['adaboost', 'lgbm', 'catboost', 'mlp', 'nn']:
    print(f"\nTest de {model_name}...")
    model = get_model(model_name)
    model.fit(X_train, y_train)
    score = model.predict(X_test)
    print(f"✓ {model_name} fonctionne!")

# Test rapide des régresseurs
from regressor_models import get_regressor
from sklearn.datasets import make_regression

X, y = make_regression(n_samples=1000, n_features=20, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

for model_name in ['lasso', 'elasticnet', 'svr', 'gb_reg', 'lgbm_reg', 'catboost_reg', 'xgb_reg', 'mlp_reg']:
    print(f"\nTest de {model_name}...")
    model = get_regressor(model_name)
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    print(f"✓ {model_name} fonctionne!")
```

---

## 📝 Notes

- Les modèles PyTorch utilisent automatiquement le GPU s'il est disponible
- LightGBM et CatBoost peuvent également utiliser le GPU avec une configuration appropriée
- Pour les modèles de deep learning (Neural Network PyTorch, MLP), il est recommandé de normaliser/standardiser les données
- Les paramètres par défaut sont un bon point de départ mais peuvent nécessiter un tuning pour des performances optimales

---

**Date de création**: 2025-11-18
**Auteur**: GitHub Copilot
**Modèles ajoutés**: 13 (5 classification + 8 régression)
