# Documentation détaillée des modèles de classification

> Niveau de détail: C (approfondi). Pas d'extraits de code exécutables; focus sur paramètres, usages, avantages, limites et gestion du déséquilibre.

## Introduction
La classification est une tâche d'apprentissage supervisé consistant à prédire une étiquette discrète (catégorie) à partir de caractéristiques (features) d'observations. On distingue principalement:
- Classification binaire (2 classes), multi-classe (>2 classes mutuellement exclusives) et multi-label (plusieurs étiquettes simultanément possibles).
- Sortie du modèle: soit un label direct, soit un vecteur de probabilités par classe (somme = 1) permettant un ajustement ultérieur du seuil de décision.

Objectifs centraux: bonne séparation des classes, calibration correcte des probabilités, robustesse aux déséquilibres. Les métriques courantes (accuracy, précision, rappel, F1, ROC AUC, PR AUC) évaluent des aspects différents; pour données déséquilibrées, PR AUC, rappel minoritaire et F1 pondéré deviennent prioritaires. Contrairement à la régression qui prédit une valeur continue, la classification travaille sur un espace de sortie discret où la frontière de décision (fonction de séparation) et la gestion du seuil influencent fortement les performances opérationnelles. Les sections suivantes détaillent pour chaque famille de modèle les hyperparamètres, avantages, limites et stratégies face au déséquilibre des classes.

## Table des matières
1. Vue d'ensemble & interface commune
2. Catégorisation des hyperparamètres
3. Fiches détaillées des modèles
   - Régression Logistique (LogisticRegression)
   - k plus proches voisins (KNN)
   - Arbre de Décision (DecisionTree)
   - Forêt Aléatoire (RandomForest)
   - Naive Bayes Gaussien (GaussianNB)
   - SVM Classifier (SVC)
   - Gradient Boosting (GB Classifier)
   - AdaBoost
   - LightGBM
   - CatBoost
   - XGBoost
   - MLP Classifier (sklearn)
   - Réseau de Neurones PyTorch (NeuralNetworkModel)
4. Gestion du déséquilibre des classes (transversal + par modèle)
5. Stratégies de sélection des modèles
6. Guide de tuning général (ordre de priorisation)
7. Tableau comparatif synthèse
8. Glossaire

---
## 1. Interface commune
Tous les modèles de `classifier_models/` héritent de l'interface abstraite `Model` (fichier `classifier_models/base.py`) définissant:
- `fit(X_train, y_train)`: entraînement.
- `predict(X_test)`: prédiction des labels.
- `predict_proba(X_test)`: probabilités par classe (quand disponible).
- `classifier_metrics(...)`: méthode utilitaire pour calcul des métriques standard (F1, précision, rappel, etc.).

Chaque wrapper instancie un objet interne (`self.model` ou `self._model`) correspondant à la classe de la librairie sous-jacente (scikit-learn, LightGBM, CatBoost, XGBoost, PyTorch). Paramètres supplémentaires peuvent être passés via `**params` (pour certains) ou arguments explicites.

## 2. Catégorisation des hyperparamètres
Pour la lisibilité et le workflow de tuning, on sépare les paramètres en catégories:
- Essentiels: impact majeur précoce sur performance ou biais/variance (ex: `n_estimators`, `max_depth`, `C`, `learning_rate`).
- Avancés: contrôle structure, régularisation fine ou allocation ressource (ex: `num_leaves`, `gamma`, `iterations`, `hidden_layer_sizes`).
- Tuning fin / Optimisation marginale: ajustements pour gagner quelques points supplémentaires ou stabiliser (ex: `var_smoothing`, `learning_rate_init`, profondeur exacte vs feuilles). 
- Spécifiques déséquilibre: `class_weight`, `scale_pos_weight`, `is_unbalance`, choix métrique, seuil de décision.

## 3. Fiches détaillées des modèles
Format utilisé par fiche: 
- Résumé
- Avantages
- Limites / Pièges
- Paramètres Essentiels (Nom – Défaut – Rôle – Effet bas vs élevé – Interactions)
- Paramètres Avancés
- Paramètres Tuning fin
- Déséquilibre (possibilités, limites)
- Quand l'utiliser (scénarios)
- Astuces de tuning (ordre recommandé)

### 3.1 Régression Logistique
Résumé: Modèle linéaire probabiliste, interprétable, baseline robuste pour données tabulaires modérément dimensionnelles.
Avantages: rapidité, interprétabilité des coefficients, sortie probabiliste fiable, bien calibré. Gère relativement bien le bruit modéré.
Limites: ne capture pas la non-linéarité sans ingénierie de features; sensibilité à la colinéarité; nécessite scaling pour convergence stable.
Essentiels:
- `C` (1.0 inverse régularisation L2): Bas → forte régularisation (moins de variance, risque sous-apprentissage). Élevé → moins de pénalisation, possible sur-apprentissage. Interaction avec `solver` (certains solveurs gèrent mal régularisation extrême).
Avancés:
- `solver` (lbfgs par défaut): Impact sur vitesse/convergence; `liblinear` adapté petites données, `saga` pour L1/elasticnet. Choisir solveur compatible avec pénalités.
Tuning fin:
- `class_weight` (non exposé dans param spec actuelle, mais disponible sous-jacent): Ajuster pour déséquilibre.
Déséquilibre: Utiliser `class_weight='balanced'` ou pondérations manuelles; possibilité d'ajuster seuil de probabilité >0.5 selon coût des erreurs.
Quand l'utiliser: Baseline initiale, données propres peu non-linéaires, besoin d'interprétation rapide.
Astuces tuning: 1. Ajuster `C` via validation (log-scale). 2. Activer `class_weight` si F1 faible pour minoritaire. 3. Ajuster seuil décision après calibration.

### 3.2 K plus proches voisins (KNN)
Résumé: Classificateur basé sur les distances, non paramétrique.
Avantages: Simple, performant sur petites données structurées, gère frontières non linéaires sans entraînement lourd.
Limites: Lent en prédiction sur grands volumes; sensible au scaling; choix de `k` critique; mémoire élevée.
Essentiels:
- `n_neighbors` (5): Bas → haute variance, sur-adapte; élevé → plus biais, lisse les frontières.
Avancés:
- `weights` (uniform/distance): Distance → accorde plus d'influence aux plus proches, améliore souvent sur bruit modéré.
- `algorithm` (auto): Choix structure de recherche (KD-tree, Ball-tree) selon dimensionnalité.
Tuning fin:
- `leaf_size`, métrique distance (non exposés) peuvent affiner performance.
Déséquilibre: Peut être atténué en choisissant `weights='distance'` + sur-échantillonnage; pas de paramètre interne direct type class_weight.
Quand l'utiliser: Petites à moyennes datasets, frontières complexes, nécessité rapidité de mise en place.
Astuces tuning: 1. Scaling features. 2. Balayage `k` (pair/impair). 3. Distance weighting.

### 3.3 Arbre de Décision
Résumé: Modèle arborescent partitionnant l'espace par règles.
Avantages: Interprétable, gère non-linéarité, interactions, peu de prétraitement.
Limites: Forte tendance au sur-apprentissage si non limité; instable (haute variance).
Essentiels:
- `max_depth` (None): Bas → moins de variance, risque sous-apprentissage; illimité → sur-apprentissage.
- `criterion` (gini/entropy): Entropy plus coûteux, parfois légère amélioration discrimination.
Avancés:
- `min_samples_split`, `min_samples_leaf` (non exposés) contrôlent granularité.
Tuning fin:
- `class_weight` disponible sous-jacent; utile pour déséquilibre.
Déséquilibre: `class_weight` ou post-élagage + ajustement seuil probabilité.
Quand l'utiliser: Nécessité d'interprétation par règles, baseline non-linéaire rapide.
Astuces tuning: 1. Fixer `max_depth` raisonnable. 2. Ajuster `min_samples_leaf`. 3. Activer `class_weight` si classes minoritaires ignorées.

### 3.4 Forêt Aléatoire
Résumé: Ensemble d'arbres bootstrap + sous-échantillonnage de features.
Avantages: Robuste, gère non-linéarités, interactions, moins de tuning critique.
Limites: Moins interprétable globalement, temps entraînement si beaucoup d'arbres.
Essentiels:
- `n_estimators` (100): Bas → peut manquer stabilité; élevé → stabilité accrue contre coût temps.
- `max_depth` (None): Contrôle complexité; interaction avec `n_estimators`.
Avancés:
- `max_features`, `min_samples_leaf`, `bootstrap` (non exposés) affinent biais/variance.
Tuning fin:
- `class_weight` utile; `oob_score` pour évaluation interne.
Déséquilibre: `class_weight='balanced_subsample'` efficace; sur-échantillonnage SMOTE possible.
Quand l'utiliser: Tabulaires hétérogènes, peu d'effort de feature engineering, robustesse prioritaire.
Astuces tuning: 1. Augmenter `n_estimators` jusqu'à plateau. 2. Limiter profondeur. 3. Ajuster `class_weight`.

### 3.5 Naive Bayes Gaussien
Résumé: Hypothèse d'indépendance conditionnelle + distribution gaussienne.
Avantages: Très rapide, peu de paramètres, bonne baseline texte ou données continues normalisées.
Limites: Hypothèse forte d'indépendance; performance chute si corrélations fortes.
Essentiels:
- `var_smoothing` (1e-9): Bas → possible instabilité variance nulle; élevé → lissage plus prononcé (biais).
Avancés: Aucun principal supplémentaire.
Tuning fin: Ajuster `var_smoothing` sur petites données pour stabilité.
Déséquilibre: Peut utiliser ajustement de prior via class_weight externe (ponderation sample). Sinon calibrer seuil.
Quand l'utiliser: Très petites datasets, besoin extrême vitesse, baseline.
Astuces tuning: Balayage log-scale `var_smoothing`.

### 3.6 SVM Classifier (SVC)
Résumé: Classificateur à marge maximale avec noyaux.
Avantages: Performant sur espaces de dimension moyenne, flexible via noyaux.
Limites: Coût O(n^2–n^3) sur grands datasets; sensibilité scaling; tuning sensible (C, gamma).
Essentiels:
- `C` (1.0): Bas → marge large (biais élevé, moins variance). Élevé → s'adapte fortement données (risque sur-apprentissage).
- `kernel` (rbf): Détermine projection; `linear` pour linéaire, `rbf` non-linéaire générale.
- `gamma` ('scale'): Bas → frontières lissées; élevé → frontières très complexes.
Avancés:
- `class_weight` (non exposé mais disponible) pour déséquilibre.
Tuning fin:
- `probability=True` (coût supplémentaire) déjà activé.
Déséquilibre: Utiliser `class_weight='balanced'`; ajuster seuil ou calibrer probabilités.
Quand l'utiliser: Données dimensionnelles moyennes (<~20k observations), marges claires.
Astuces tuning: 1. Scaling standard. 2. Grid C vs gamma log-scale. 3. Activer class_weight si nécessaire.

### 3.7 Gradient Boosting Classifier
Résumé: Ensemble séquentiel d'arbres peu profonds pour corriger les résidus.
Avantages: Bon compromis performance/contrôle; explicabilité modérée via importance features.
Limites: Plus lent qu'Arbre simple; sensibilité aux hyperparamètres (learning_rate + n_estimators).
Essentiels:
- `n_estimators` (100): Trop bas → sous-apprentissage; trop élevé avec large `learning_rate` → sur-apprentissage.
- `learning_rate` (0.1): Bas → besoin plus d'estimateurs mais meilleure généralisation; élevé → risque sur-ajustement.
- `max_depth` (3): Profondeur des arbres de base (contrôle biais/variance).
Avancés:
- `subsample`, `min_samples_split`, `min_samples_leaf` (non exposés) pour régularisation stochastique.
Tuning fin:
- Interaction clef: diminuer `learning_rate` et augmenter `n_estimators`.
Déséquilibre: `sample_weight` personnalisé ou rééchantillonnage; pas de `class_weight` direct dans sklearn GB classique.
Quand l'utiliser: Performance stable sur tabulaire, besoin moins de tuning qu'XGBoost mais plus qu'RF.
Astuces tuning: 1. Fixer profondeur 3. 2. Ajuster learning_rate (0.05–0.1). 3. Augmenter n_estimators jusqu'au plateau validation.

### 3.8 AdaBoost
Résumé: Ensemble adaptatif pondérant les erreurs successives.
Avantages: Simple, accentue erreurs difficiles; peu de paramètres.
Limites: Sensible au bruit et aux outliers; base learner par défaut = arbre faible.
Essentiels:
- `n_estimators` (50): Trop bas → sous-ajuste; trop élevé → sur-ajuste bruit.
- `learning_rate` (1.0): Bas → besoin plus d'estimateurs; élevé → agressif sur erreurs.
Avancés: Choix base estimator (non exposé) pour moduler biais/variance.
Tuning fin: Diminuer learning_rate et augmenter n_estimators pour stabilité.
Déséquilibre: Repondération interne des erreurs aide partiellement; ajouter sample_weight ou rééchantillonnage externe.
Quand l'utiliser: Données propres modérées sans trop de bruit, besoin modèle rapide.
Astuces tuning: 1. Explorer learning_rate {0.5,1.0}. 2. Ajuster n_estimators (50–200).

### 3.9 LightGBM
Résumé: Gradient boosting basé sur histogrammes, très rapide, support grandes données.
Avantages: Scalabilité, gestion native catégories (si spécifié), nombreux paramètres avancés.
Limites: Peut sur-ajuster si leaves trop nombreuses; tuning parfois complexe.
Essentiels:
- `n_estimators` (100), `learning_rate` (0.1), `num_leaves` (31), `max_depth` (-1 illimité). Interaction forte: augmenter num_leaves accroît complexité → parfois réduire learning_rate.
Avancés:
- `min_data_in_leaf`, `feature_fraction`, `bagging_fraction`, `lambda_l1/l2` (non exposés) régularisation structurelle.
Tuning fin:
- Ajuster `num_leaves` vs profondeur effective.
Déséquilibre:
- Paramètres spécifiques: `is_unbalance` (auto rééquilibrage) ou `scale_pos_weight` (ratio négatifs/positifs). Non exposés actuellement mais passables via **params si wrapper modifié.
Quand l'utiliser: Grandes datasets tabulaires, besoin vitesse + performance.
Astuces tuning: 1. Diminuer learning_rate (0.05) + augmenter n_estimators. 2. Ajuster num_leaves selon overfitting. 3. Activer is_unbalance pour binaire fortement déséquilibré.

### 3.10 CatBoost
Résumé: Boosting gradient avec support efficace des variables catégorielles et ordonnancement.
Avantages: Moins de besoin de prétraitement, robustesse aux sur-ajustements modérés, gestion native déséquilibre.
Limites: Moins rapide que LightGBM sur très grands datasets; paramétrage spécifique.
Essentiels:
- `iterations` (100), `learning_rate` (0.1), `depth` (6). Interaction: réduire learning_rate ↔ augmenter iterations.
Avancés:
- `l2_leaf_reg`, `border_count`, `bagging_temperature` (non exposés) pour régularisation et diversité.
Tuning fin:
- Early stopping (non exposé) améliore temps.
Déséquilibre:
- `scale_pos_weight` possible; `class_weights` (liste) pour multi-classes. Activer pour skew élevé.
Quand l'utiliser: Données avec nombreuses catégories, besoin simplicité pipeline.
Astuces tuning: 1. Ajuster learning_rate (0.03–0.1). 2. Utiliser early stopping. 3. Ajuster depth (6–8) selon complexité.

### 3.11 XGBoost
Résumé: Boosting gradient régularisé très performant, riche paramétrage.
Avantages: Haute performance, contrôle régularisation (L1/L2), gestion sparse, importance features.
Limites: Tuning lourd; risque sur-ajustement sans régularisation.
Essentiels:
- `n_estimators` (100), `learning_rate` (0.1), `max_depth` (3). Interaction classique learning_rate vs n_estimators.
Avancés:
- `subsample`, `colsample_bytree`, `gamma`, `lambda`, `alpha` (non exposés) modulent régularisation & diversité.
Tuning fin:
- `early_stopping_rounds` pour arrêts précoces.
Déséquilibre:
- `scale_pos_weight` (ratio négatifs/positifs) critique en binaire skew. Ajuster d'abord ce paramètre avant fins réglages.
Quand l'utiliser: Recherche performance maximale sur données tabulaires complexes.
Astuces tuning: 1. Régler max_depth (3–6). 2. Baisser learning_rate (0.05) + augmenter n_estimators. 3. Ajuster subsample/colsample.

### 3.12 MLP Classifier (sklearn)
Résumé: Réseau feed-forward multi-couches supervisé.
Avantages: Capture non-linéarité complexe; adaptable.
Limites: Sensible scaling; temps entraînement; tuning couplé taille couche / learning rate / régularisation.
Essentiels:
- `hidden_layer_sizes` ((100,)): Taille(s) couches; plus grand → capacité ↑ mais sur-apprentissage.
- `learning_rate_init` (0.001): Bas → apprentissage lent stable; élevé → risque divergence.
- `max_iter` (200): Limite d'entraînement.
Avancés:
- `activation`, `alpha` (L2), `batch_size` (non exposés) modulent généralisation.
Tuning fin:
- `early_stopping` (non exposé) pour prévenir sur-fitting.
Déséquilibre:
- Utiliser `class_weight` via param non exposé ou pondérer `sample_weight` dans `fit`.
Quand l'utiliser: Non-linéarités complexes sans architecture profonde personnalisée.
Astuces tuning: 1. Normaliser données. 2. Ajuster hidden_layer_sizes progressivement. 3. Régler learning_rate_init.

### 3.13 Réseau de Neurones PyTorch (NeuralNetworkModel)
Résumé: Implémentation custom simple (2 couches cachées) ReLU + CrossEntropy.
Avantages: Extensible, GPU, flexibilité totale.
Limites: Peu de paramètres exposés; pas de régularisation explicite; architecture fixe.
Essentiels:
- `hidden_size` (128): Contrôle largeur première couche et indirectement seconde (hidden_size/2).
- `epochs` (50): Durée entraînement; trop bas → sous-ajustement, trop haut → sur-fitting.
- `learning_rate` (0.001 Adam): Impact vitesse convergence.
- `batch_size` (32): Affecte stabilité gradient.
Avancés:
- Ajout possible de dropout, weight decay (non implémentés).
Tuning fin:
- Scheduler LR (non présent) pour gains marginaux.
Déséquilibre:
- Ajuster `criterion` avec poids (CrossEntropyLoss(weight=...)) ou sur-échantillonnage DataLoader. Non exposé mais modifiable dans code.
Quand l'utiliser: Besoin extension PyTorch future, expérimentation architecture.
Astuces tuning: 1. Ajouter régularisation si overfitting. 2. Monitorer loss par epoch. 3. Ajuster learning_rate / batch_size.

## 4. Gestion du déséquilibre des classes
### Principes généraux
Le déséquilibre (classe minoritaire << majoritaire) dégrade métriques de rappel/F1 minoritaire et calibration. Stratégies:
1. Pondération interne: `class_weight`, `scale_pos_weight`, `is_unbalance` (algorithme ajuste gradient/pénalité).
2. Rééchantillonnage: sur-échantillonnage (SMOTE, RandomOverSampler) / sous-échantillonnage (RandomUnderSampler) / combinaisons.
3. Ajustement du seuil de décision: optimiser F1, Recall ou coût spécifique au lieu de probabilité 0.5.
4. Changement métrique d'optimisation: Prioriser AUC-ROC, PR AUC, F1 minoritaire.
5. Agrégation ensembles focalisés: bagging stratifié, balanced random forest.

### Paramètres spécifiques par modèle
- LogisticRegression / SVC / DecisionTree / RandomForest / MLPClassifier: `class_weight='balanced'` (calculé comme n_samples / (n_classes * n_samples_class)).
- GradientBoostingClassifier / AdaBoost: Pas de `class_weight` direct; utiliser `sample_weight` à l'appel `fit` ou rééchantillonnage.
- LightGBM: `is_unbalance=true` (auto rééquilibrage) ou `scale_pos_weight = n_negative / n_positive`. Ne pas utiliser les deux simultanément; préférer `scale_pos_weight` si ratio connu.
- XGBoost: `scale_pos_weight = n_negative / n_positive`; ajuster en premier avant tuning profondeur.
- CatBoost: `scale_pos_weight` ou `class_weights=[w0, w1, ...]` pour multi-classes.
- GaussianNB: Ajuster priors via échantillonnage ou sample_weight.
- PyTorch NN: Poids de classe dans `CrossEntropyLoss(weight=...)` ou DataLoader avec `WeightedRandomSampler`.

### Ordre recommandé gestion déséquilibre
1. Mesurer ratio & métriques (baseline sans pondération).
2. Appliquer pondération native (class_weight / scale_pos_weight).
3. Évaluer amélioration F1 minoritaire; si insuffisant, sur-échantillonner (SMOTE) + maintenir pondérations modérées.
4. Ajuster seuil de probabilité (optimisation sur courbe PR). 
5. Finaliser tuning généraux (profondeur, n_estimators, learning_rate) une fois équilibre géré.

### Pièges
- Sur-compensation: pondération trop élevée → precision chute, faux positifs explosent.
- Double correction LightGBM (is_unbalance + scale_pos_weight): peut détériorer convergence.
- XGBoost `scale_pos_weight` extrême (>100) → sous-apprentissage minoritaire; combiner avec ajustement learning_rate.

## 5. Stratégies de sélection des modèles
Critères:
- Taille dataset: très petit (<1000) → LogisticRegression, KNN, NaiveBayes. Moyen (1k–100k) → RF, GB, XGBoost, LightGBM, CatBoost. Grand (>100k) → LightGBM, CatBoost, XGBoost.
- Interprétabilité: Arbre simple, LogisticRegression, (RF variable importance). 
- Non-linéarité complexe: SVC (kernel), Boosting, MLP, PyTorch NN.
- Rapidité entraînement: NaiveBayes > LogisticRegression > KNN (petit) > RF > LightGBM/CatBoost > XGBoost > SVC (grand) > MLP/NN.
- Déséquilibre natif: LightGBM, XGBoost, CatBoost (param dédiés) > RF (class_weight) > logistic/SVC.

## 6. Guide de tuning général (ordre priorisé)
1. Gérer déséquilibre (pondération/resampling). 
2. Régler capacité globale: profondeur / num_leaves / max_depth / hidden_size.
3. Régler taux d'apprentissage vs nombre d'estimateurs (boosting).
4. Régularisation: C (LogReg/SVC), L1/L2 (XGBoost), dropout (NN), min_samples_leaf (arbres/ensembles).
5. Diversité ensemble: subsample, colsample (XGBoost), bagging_fraction (LightGBM).
6. Finition: paramètres secondaires (gamma, var_smoothing, learning_rate_init) + seuil décision.

## 7. Tableau comparatif synthèse (qualitatif)
| Modèle | Interprétabilité | Vitesse | Non-linéarité | Déséquilibre natif | Risque Surfit | Tuning Complexité |
|--------|------------------|---------|--------------|-------------------|---------------|-------------------|
| LogisticRegression | Élevée | Très rapide | Faible | Pondération | Faible | Faible |
| KNN | Faible (locale) | Lent prédiction | Moyenne | Indirect | Moyen | Faible |
| DecisionTree | Élevée | Rapide | Moyenne | Pondération | Élevé | Moyen |
| RandomForest | Moyenne | Moyen | Élevée | Pondération | Moyen | Moyen |
| GaussianNB | Élevée | Très rapide | Faible | Indirect | Faible | Très faible |
| SVC | Faible | Lent (grand n) | Élevée | Pondération | Moyen | Élevé |
| GradientBoosting | Moyenne | Moyen | Élevée | Sample_weight | Moyen | Élevé |
| AdaBoost | Faible | Rapide | Moyenne | Sample_weight | Élevé (bruit) | Moyen |
| LightGBM | Moyenne | Très rapide | Élevée | Oui | Moyen | Élevé |
| CatBoost | Moyenne | Rapide | Élevée | Oui | Moyen | Élevé |
| XGBoost | Moyenne | Rapide | Élevée | Oui | Moyen | Très Élevé |
| MLPClassifier | Faible | Moyen | Élevée | Pondération | Élevé | Élevé |
| NeuralNetworkModel | Faible | Variable | Élevée | Pondération custom | Élevé | Très Élevé |

## 8. Glossaire
- Biais / Variance: Trade-off entre sous/apprentissage.
- Régularisation: Méthodes limitant sur-ajustement (L1, L2, profondeur, dropout).
- Ensemble: Combinaison de multiples apprenants faibles (boosting, bagging).
- Learning rate: Pas du gradient / force de mise à jour dans boosting ou NN.
- `scale_pos_weight`: Poids relatif classe positive (binaire) >1 pour compenser minorité.
- `class_weight`: Dictionnaire ou valeur 'balanced' adaptant pénalité par classe.
- Seuil de décision: Valeur de probabilité pour convertir en label (par défaut 0.5).
- Early stopping: Interruption entraînement quand validation cesse d'améliorer.

---
## Notes d'amélioration futures
1. Exposer `class_weight` dans `MODEL_PARAM_SPECS` pour logistic, arbre, RF, SVC, MLP afin d'unifier gestion déséquilibre.
2. Étendre wrappers boosting (XGBoost, LightGBM, CatBoost) pour inclure paramètres régularisation (`subsample`, `colsample_bytree`, `l2_leaf_reg`, etc.).
3. Ajouter early stopping (validation split) pour éviter sur-entraînement boosting & NN.
4. Fournir métriques adaptées (PR AUC) dans interface métriques.

Fin de la documentation.
