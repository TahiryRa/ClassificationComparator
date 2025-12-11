# ClassificationComparator

ClassificationComparator est un outil permettant de comparer les performances de différents modèles de classification sur un même jeu de données.

## Fonctionnalités

- Chargement de jeux de données
- Entraînement et évaluation de plusieurs modèles de classification et régression
- Comparaison des métriques (précision, rappel, F1-score, etc.)
- Visualisation des résultats
- Trois interfaces disponibles : CLI, GUI (PyQt5) et Web (Streamlit)

## Installation

Clonez ce dépôt puis installez les dépendances nécessaires :

```bash
git clone https://github.com/TahiryRa/ClassificationComparator.git
cd ClassificationComparator
pip install -r requirements.txt
```

## Utilisation

### Interface Web (Streamlit) 🌐

L'interface web offre une expérience moderne et interactive directement dans votre navigateur :

```bash
python main.py --web
```

Ou directement :

```bash
streamlit run web_gui.py
```

**Fonctionnalités de l'interface web :**
- Sélection intuitive des datasets et modèles
- Configuration des paramètres en temps réel
- Upload de fichiers CSV et LIBSVM
- Visualisation interactive des résultats
- Export des métriques
- Interface responsive et moderne

### Interface Graphique (PyQt5) 🖥️

Pour lancer l'interface graphique de bureau :

```bash
python main.py --gui
```

### Interface en Ligne de Commande (CLI) ⌨️

Pour utiliser l'interface en ligne de commande :

```bash
python main.py --dataset iris --model logreg --scaling standard --test_size 0.2
```

Exemples supplémentaires :

```bash
# Classification avec Random Forest
python main.py --dataset wine --model rf --scaling minmax --params n_estimators=100 max_depth=5

# Avec fichier CSV personnalisé
python main.py --dataset csv_comma --csv_path mon_dataset.csv --model knn --params n_neighbors=7

# Régression
python main.py --task regression --dataset csv_comma --csv_path data.csv --model linear
```

## Format attendu pour les fichiers CSV personnalisés

Le fichier CSV doit respecter le format suivant :

- La première ligne contient les noms des colonnes (en-têtes).
- La colonne cible (à prédire) doit être la dernière colonne du fichier.
- Les valeurs manquantes peuvent être laissées vides ou notées `NaN`.
- Exemple :

```csv
feature1,feature2,feature3,target
5.1,3.5,1.4,0
4.9,3.0,1.4,0
6.2,3.4,5.4,2
...
```

Veillez à ce que toutes les colonnes (sauf la cible) soient des variables explicatives numériques ou catégorielles compatibles avec les modèles de classification utilisés.
