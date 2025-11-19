# Documentation détaillée des modèles de régression

> Niveau de détail: C (approfondi). Focalisation sur hyperparamètres, usages, avantages, limites, stratégies de tuning. Pas de code exécutable.

## Introduction
La régression est une tâche d'apprentissage supervisé visant à prédire une variable continue (quantitative) à partir de caractéristiques explicatives. Contrairement à la classification (sortie discrète), la sortie d'un modèle de régression est une valeur numérique dont l'erreur se mesure sur une échelle continue. Les objectifs clés incluent: minimiser l'erreur de prédiction, conserver une bonne capacité de généralisation (éviter sur-ajustement), et gérer la structure des données (multicolinéarité, outliers, hétéroscédasticité).

Types courants: régression linéaire (relation linéaire coefficients + intercept), régression réguliarisée (Ridge, Lasso, ElasticNet), modèles non linéaires ou à interactions implicites (arbres, boosting, réseaux de neurones), et méthodes à noyaux (SVR). Les métriques usuelles (MSE, RMSE, MAE, R²) capturent différentes facettes: sensibilité aux grands écarts (MSE), robustesse aux outliers (MAE), proportion de variance expliquée (R²). Le tuning consiste à équilibrer biais/variance via profondeur, régularisation, structure des ensembles et taux d'apprentissage. Les sections suivantes détaillent pour chaque modèle ses hyperparamètres essentiels, avantages, limites et stratégies de tuning.

## Table des matières
1. Interface commune
2. Catégorisation des hyperparamètres
3. Fiches détaillées
   - Régression Linéaire
   - Ridge
   - Lasso
   - ElasticNet
   - Support Vector Regression (SVR)
   - Random Forest Regressor
   - Gradient Boosting Regressor
   - LightGBM Regressor
   - CatBoost Regressor
   - XGBoost Regressor
   - MLP Regressor (sklearn)
4. Spécificités régression (erreurs, métriques, outliers, hétéroscédasticité)
5. Stratégies de sélection des modèles
6. Guide de tuning général
7. Tableau comparatif synthèse
8. Glossaire
9. Notes d'amélioration futures

---
## 1. Interface commune
Tous les modèles dérivent de `BaseRegressor` (fichier `regressor_models/base.py`) définissant:
- `fit(X, y)`: entraînement sur variables explicatives X et cible continue y.
- `predict(X)`: prédictions numériques.
- `regressor_metrics(y_true, y_pred)`: calcul des métriques (MSE, MAE, R²) selon l'implémentation wrapper.

Les wrappers stockent un objet interne (`self.model` ou `self._model`) issu de bibliothèques (scikit-learn, LightGBM, CatBoost, XGBoost). Paramètres exposés via arguments explicites; beaucoup de paramètres avancés possibles non exposés dans ce projet.

## 2. Catégorisation des hyperparamètres
- Essentiels: Contrôlent capacité générale, biais/variance ou régularisation principale (`alpha`, `n_estimators`, `max_depth`, `learning_rate`, `hidden_layer_sizes`).
- Avancés: Ajustent structure, régularisation secondaire, ressources (`l1_ratio`, `num_leaves`, `subsample`, `colsample_bytree`, `depth`).
- Tuning fin: Paramètres subtils pour gains marginaux ou stabilité (`gamma`, `lambda`, `early_stopping`, `l2_leaf_reg`, `learning_rate_init`).
- Spécifiques robustesse: gestion outliers (modèles robustes vs sensibles), normalisation, corrélation.

## 3. Fiches détaillées des modèles
Format:
- Résumé
- Avantages
- Limites / Pièges
- Paramètres Essentiels (Nom – Défaut – Rôle – Effet bas vs élevé – Interactions)
- Paramètres Avancés (potentiels non exposés)
- Paramètres Tuning fin
- Robustesse (outliers, colinéarité, hétéroscédasticité)
- Quand l'utiliser
- Astuces tuning

### 3.1 Régression Linéaire (Ordinaire)
Résumé: Modèle linéaire sans régularisation, solution analytique (moindres carrés).
Avantages: Interprétable, très rapide, baseline utile, coefficients directement lisibles.
Limites: Sensible multicolinéarité, sur-ajustement haute dimension, sensible outliers.
Essentiels: Aucun paramètre principal exposé ici (intercept toujours ajusté par défaut). 
Avancés (non exposés): `fit_intercept`, `positive` (forcer coefficients positifs).
Tuning fin: Application transformations (standardisation, réduction dimension).
Robustesse: Faible aux outliers (un point extrême influence fortement). Colinéarité gonfle variance coefficients.
Quand l'utiliser: Baseline, interprétation, données peu corrélées après prétraitement.
Astuces tuning: 1. Vérifier multicolinéarité (VIF). 2. Standardiser. 3. En présence de sur-ajustement, passer à Ridge/Lasso.

### 3.2 Ridge
Résumé: Régression linéaire avec pénalisation L2 réduisant variance des coefficients.
Avantages: Gère multicolinéarité, stabilise estimation, simple tuning.
Limites: Ne fait pas de sélection de variables (coefficients rarement exactement zéro).
Essentiels:
- `alpha` (1.0): Bas → pénalisation faible (proche OLS); élevé → coefficients comprimés (biais ↑, variance ↓).
Avancés:
- `fit_intercept` (True): Interaction si features centrées; souvent maintenir True.
Tuning fin:
- Normalisation préalable améliore efficacité régularisation.
Robustesse: Meilleure que OLS face multicolinéarité mais toujours sensible outliers.
Quand l'utiliser: Nombre de features élevé, corrélations, besoin stabilité coefficients.
Astuces tuning: 1. Standardiser. 2. Grid log-scale alpha (0.1–10). 3. Cross-validation (RidgeCV).

### 3.3 Lasso
Résumé: Régression L1 produisant sparsité (sélection de variables).
Avantages: Réduction dimension automatique, interprétabilité en sélectionnant features.
Limites: Instable si features très corrélées (sélection arbitraire), biais plus élevé que Ridge.
Essentiels:
- `alpha` (1.0): Bas → proche OLS; élevé → plus de coefficients nuls, risque sous-ajustement.
Avancés:
- `max_iter` (1000): Trop bas → convergence incomplète.
Tuning fin:
- `tol` (non exposé) pour précision convergence.
Robustesse: Gère partiellement colinéarité (mais sélection parfois instable); sensible outliers.
Quand l'utiliser: Besoin sélection parcimonieuse sur dataset large relativement peu d'observations.
Astuces tuning: 1. Standardiser. 2. Balayage alpha log-scale (0.001–1). 3. Vérifier stabilité sélection (bootstrap).

### 3.4 ElasticNet
Résumé: Combinaison L1 + L2 équilibrée via `l1_ratio`.
Avantages: Sélection + stabilisation, mieux que Lasso seul si features corrélées.
Limites: Deux hyperparamètres à équilibrer (`alpha`, `l1_ratio`).
Essentiels:
- `alpha` (1.0): Contrôle intensité globale régularisation.
- `l1_ratio` (0.5): Bas → plus Ridge (moins sparsité); élevé → plus Lasso (plus sparsité).
Avancés:
- `max_iter` (1000) pour convergence.
Tuning fin:
- `tol` (non exposé). Interaction alpha vs l1_ratio cruciale.
Robustesse: Plus stable que Lasso avec corrélation; toujours sensible outliers extrêmes.
Quand l'utiliser: Features corrélées, besoin sélection partielle sans instabilité excessive.
Astuces tuning: 1. Standardiser. 2. Grid l1_ratio (0.1,0.5,0.9). 3. Optimiser alpha via CV par l1_ratio.

### 3.5 Support Vector Regression (SVR)
Résumé: Version régression du SVM, minimise perte epsilon-insensible.
Avantages: Capture non-linéarité via noyaux; efficace dimension modérée.
Limites: Coût élevé grands datasets; tuning sensible (C, epsilon, gamma).
Essentiels:
- `C` (1.0): Bas → marge large, sous-ajustement; élevé → sur-ajustement.
- `kernel` ('rbf'): Choisit espace feature; `linear` pour linéaire, `rbf` général.
- `gamma` ('scale'): Bas → fonction de décision lissée; élevé → sur-ajustement local.
Avancés (non exposés): `epsilon` contrôle zone insensible erreurs – trop bas sur-ajustement, trop haut sous-ajustement.
Tuning fin:
- Scaling impératif.
Robustesse: Sensible outliers (influence via C); colinéarité moins problématique après transformation noyau.
Quand l'utiliser: Dataset taille moyenne, non-linéarité, besoin frontière lisse.
Astuces tuning: 1. Standardiser. 2. Grid C & gamma log-scale. 3. Ajuster epsilon.

### 3.6 Random Forest Regressor
Résumé: Ensemble d'arbres bootstrap réduisant variance, robustesse générale.
Avantages: Gère non-linéarité, interactions; tuning modéré; importance de features.
Limites: Biais modéré; moins performant que boosting sur cas complexes fins.
Essentiels:
- `n_estimators` (100): Bas → variance plus élevée; élevé → stabilité ↑ coût temps.
- `max_depth` (None): Illimité ↑ risque sur-ajustement local.
Avancés (non exposés): `min_samples_leaf`, `max_features`, `bootstrap`.
Tuning fin:
- Ajuster `min_samples_leaf` pour lisser prédiction.
Robustesse: Relativement robuste outliers (dilution dans ensemble). Colinéarité gérée par décroissance importance.
Quand l'utiliser: Tabulaire généraliste, baseline robuste multi-patterns.
Astuces tuning: 1. Augmenter n_estimators jusqu'à plateau. 2. Limiter profondeur. 3. Ajuster max_features (sqrt, log2).

### 3.7 Gradient Boosting Regressor
Résumé: Ensemble séquentiel corrige résidus avec arbres peu profonds.
Avantages: Bon compromis performance vs coût, contrôle fin biais/variance.
Limites: Sensible au sur-ajustement si learning_rate élevé; tuning multiple.
Essentiels:
- `n_estimators` (100) & `learning_rate` (0.1): Interaction classique (learning_rate bas ↔ n_estimators élevé).
- `max_depth` (3): Biais/variance par arbre.
Avancés:
- `subsample`, `min_samples_leaf` (non exposés) pour régularisation.
Tuning fin:
- Diminue learning_rate (0.05–0.1) + augmente n_estimators.
Robustesse: Moins robuste outliers extrêmes; arbres peuvent sur-ajuster anomalies.
Quand l'utiliser: Performance améliorée vs RF sur patterns plus fins.
Astuces tuning: 1. Fixer depth 3. 2. Ajuster learning_rate. 3. Activer subsample.

### 3.8 LightGBM Regressor
Résumé: Boosting gradient rapide (histogramme), scalable.
Avantages: Vitesse, nombreux paramètres, gère large datasets.
Limites: Sur-ajustement possible si `num_leaves` trop élevé.
Essentiels:
- `n_estimators`, `learning_rate`, `num_leaves`, `max_depth`. Interaction num_leaves ↔ learning_rate ↔ surfit.
Avancés:
- `feature_fraction`, `bagging_fraction`, `min_data_in_leaf`, `lambda_l1/l2` (non exposés) pour régularisation.
Tuning fin:
- Early stopping (non exposé) recommandé.
Robustesse: Relativement résistant à bruit modéré; outliers sévères peuvent influencer gradients.
Quand l'utiliser: Grandes données nécessitant vitesse.
Astuces tuning: 1. Diminuer learning_rate (0.05). 2. Ajuster num_leaves. 3. Régulariser avec feature_fraction.

### 3.9 CatBoost Regressor
Résumé: Boosting optimisé gérant catégories, ordonnancement, réduction biais.
Avantages: Moins de prétraitement, stable, gestion automatique décorrelations.
Limites: Paramétrage spécifique, vitesse inférieure LightGBM sur très grands n.
Essentiels:
- `iterations`, `learning_rate`, `depth`. Interaction depth ↔ learning_rate.
Avancés:
- `l2_leaf_reg`, `bagging_temperature` (non exposés) régularisation.
Tuning fin:
- Early stopping conseillé.
Robustesse: Mieux que autres boosting sur bruit modéré, moins sensible prétraitement.
Quand l'utiliser: Données mixtes avec catégories nombreuses.
Astuces tuning: 1. Ajuster learning_rate 0.03–0.1. 2. Régler depth (6–8). 3. Early stopping.

### 3.10 XGBoost Regressor
Résumé: Boosting gradient régularisé très performant.
Avantages: Haute performance, régularisation riche (L1/L2, gamma), importance de features.
Limites: Tuning complexe; sensible hyperparamètres.
Essentiels:
- `n_estimators`, `learning_rate`, `max_depth` interaction centrale.
Avancés:
- `subsample`, `colsample_bytree`, `gamma` (split min), `lambda` (L2), `alpha` (L1) (non exposés).
Tuning fin:
- `early_stopping_rounds` souhaitable.
Robustesse: Peut sur-ajuster outliers sans régularisation; gamma aide à filtrer splits faibles.
Quand l'utiliser: Recherche performance maximale, temps tuning disponible.
Astuces tuning: 1. Régler max_depth 3–6. 2. Baisser learning_rate. 3. Ajuster subsample/colsample.

### 3.11 MLP Regressor
Résumé: Réseau fully-connected pour régression non-linéaire.
Avantages: Capture interactions complexes; flexible.
Limites: Tuning délicat; risque surfit; besoin scaling.
Essentiels:
- `hidden_layer_sizes` ((100,)): Capacité générale.
- `learning_rate_init` (0.001): Vitesse convergence.
- `max_iter` (200): Durée entraînement.
Avancés:
- `alpha` (L2), `activation` (non exposés) modulent réguliersation/non-linéarité.
Tuning fin:
- Early stopping, réduction learning rate adaptatif.
Robustesse: Sensible outliers (loss MSE). Peut gérer colinéarité implicitement.
Quand l'utiliser: Non-linéarités fortes sans structure paramétrique claire.
Astuces tuning: 1. Standardiser. 2. Ajuster taille hidden. 3. Ajuster learning_rate_init.

## 4. Spécificités régression
- Métriques principales: MSE (erreurs carrées), MAE (erreurs absolues), R² (explication variance).
- Outliers: Modèles linéaires & boosting peuvent sur-ajuster; robustesse accrue via régularisation, arbres (RF) diluent.
- Hétéroscédasticité: Modèles ne modélisent pas variance conditionnelle; inspecter résidus vs prédictions. Solutions: transformation cible (log), modèles spécialisés.
- Colinéarité: Préférer Ridge/ElasticNet; réduction dimension (PCA) avant modèles sensibles (OLS, Lasso).
- Scaling: Nécessaire pour SVR, MLP, linéaires régularisés (comparabilité coefficients). Arbres/ensembles et boosting souvent invariants au scaling.

## 5. Stratégies de sélection des modèles
Critères:
- Taille dataset: Très petit → Linéaire, Ridge, Lasso. Moyen (1k–100k) → RF, GB, SVR (modéré), ElasticNet. Grand (>100k) → LightGBM, XGBoost, CatBoost.
- Interprétabilité: Linéaire > Ridge > Lasso (sélection) > ElasticNet > RF (importance) > Boosting > MLP.
- Non-linéarité: SVR (kernel), Boosting, RF, MLP, XGBoost.
- Vitesse entraînement: Linéaire > Ridge/Lasso > RF > LightGBM > CatBoost > XGBoost > SVR (grand n) > MLP.
- Sensibilité outliers: Linéaire forte; Ridge/Lasso modérée; RF/Boosting moins mais toujours possible; MLP dépend loss.

## 6. Guide de tuning général
1. Prétraitement: Scaling (si nécessaire), gestion outliers (winsorisation, robust scaler).
2. Choix régularisation (linéaires): alpha/l1_ratio log-scale via CV.
3. Capacité ensembles: max_depth / num_leaves / max_depth XGBoost.
4. Learning rate vs n_estimators (boosting): abaisser learning_rate puis augmenter n_estimators.
5. Diversité & régularisation fine (boosting): subsample, colsample, gamma, l2_leaf_reg, alpha/lambda.
6. Finition: early stopping, ajustement tolérances, réentraînement final sur full data.
7. Diagnostic résidus: vérifier patterns (non-linéarité résiduelle, hétéroscédasticité).

## 7. Tableau comparatif synthèse (qualitatif)
| Modèle | Interprétabilité | Vitesse | Non-linéarité | Colinéarité | Outliers | Tuning Complexité | Scalabilité |
|--------|------------------|---------|--------------|------------|---------|-------------------|------------|
| Linéaire | Élevée | Très rapide | Faible | Faible | Faible | Très faible | Élevée |
| Ridge | Élevée | Très rapide | Faible | Bonne | Faible | Faible | Élevée |
| Lasso | Moyenne | Rapide | Faible | Instable | Faible | Faible-Moyen | Élevée |
| ElasticNet | Moyenne | Rapide | Faible | Bonne | Faible | Moyen | Élevée |
| SVR | Faible | Lent (grand n) | Élevée | OK | Sensible | Élevé | Faible-Moyen |
| RF Regr | Moyenne | Moyen | Élevée | Bonne | Bonne | Moyen | Moyen |
| GB Regr | Moyenne | Moyen | Élevée | Bonne | Moyenne | Élevé | Moyen |
| LightGBM Regr | Moyenne | Très rapide | Élevée | Bonne | Moyenne | Élevé | Élevée |
| CatBoost Regr | Moyenne | Rapide | Élevée | Bonne | Moyenne | Élevé | Élevée |
| XGBoost Regr | Moyenne | Rapide | Élevée | Bonne | Moyenne | Très Élevé | Élevée |
| MLP Regr | Faible | Moyen | Élevée | OK | Sensible | Élevé | Élevée |

## 8. Glossaire
- MSE: Moyenne des carrés des erreurs (sensible gros écarts).
- MAE: Moyenne des valeurs absolues des erreurs (plus robuste outliers).
- R²: Proportion de variance expliquée par le modèle.
- Régularisation L1/L2: Pénalisation somme |coeff| ou coeff² pour limiter complexité.
- Subsample / Colsample: Échantillonnage des lignes / features par arbre (boosting).
- Learning rate: Pas de mise à jour dans boosting; plus bas = apprentissage fin.
- Sparsité: Coefficients nuls simplifiant le modèle (Lasso/ElasticNet).
- Hétéroscédasticité: Variance des erreurs dépendante des prédictions ou features.
- Early stopping: Arrêt entraînement si métrique validation stagne.

## 9. Notes d'amélioration futures
1. Exposer paramètres avancés (subsample, colsample_bytree, gamma, lambda, alpha) pour XGBoost & LightGBM.
2. Ajouter early stopping dans wrappers boosting (validation split + n_rounds patience).
3. Introduire métriques robustes additionnelles (MedAE, RMSLE) dans `regressor_metrics`.
4. Intégrer détection hétéroscédasticité (test Breusch-Pagan) pour alerte utilisateur.
5. Ajouter option de normalisation automatique pour modèles sensibles (SVR, linéaires régularisés, MLP).
6. Exposer `epsilon` pour SVR et `alpha` pour MLP (régularisation L2).

Fin de la documentation.
