# ClassificationComparator

ClassificationComparator est un outil permettant de comparer les performances de différents modèles de classification sur un même jeu de données.

## Fonctionnalités

- Chargement de jeux de données
- Entraînement et évaluation de plusieurs modèles de classification
- Comparaison des métriques (précision, rappel, F1-score, etc.)
- Visualisation des résultats

## Installation

Clonez ce dépôt puis installez les dépendances nécessaires :

```bash
git clone https://github.com/votre-utilisateur/ClassificationComparator.git
cd ClassificationComparator
pip install -r requirements.txt
```

## Utilisation

1. Placez votre jeu de données dans le dossier approprié.
2. Lancez le script principal :

```bash
python main.py
```

3. Suivez les instructions affichées pour sélectionner les modèles à comparer.

## Format attendu pour les fichiers CSV personnalisés

Le fichier CSV doit respecter le format suivant :

- La première ligne contient les noms des colonnes (en-têtes).
- La colonne cible (à prédire) doit être la dernière colonne du fichier.
- Les valeurs manquantes peuvent être laissées vides ou notées `NaN`.
- Exemple :

```csv
feature1,feature2,feature3,target
5.1,3.5,1.4,0
4.9,3.0,1.4,0
6.2,3.4,5.4,2
...
```

Veillez à ce que toutes les colonnes (sauf la cible) soient des variables explicatives numériques ou catégorielles compatibles avec les modèles de classification utilisés.

