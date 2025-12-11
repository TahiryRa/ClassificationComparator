# Exemples d'utilisation du comparateur de classifieurs

## Interface Web (Streamlit)

Pour lancer l'interface web interactive :

```bash
python main.py --web
```

Ou directement avec Streamlit :

```bash
streamlit run web_gui.py
```

L'interface web permet de :
- Choisir le dataset et le modèle via des menus déroulants
- Uploader des fichiers CSV ou LIBSVM
- Configurer tous les paramètres de manière interactive
- Visualiser les résultats en temps réel
- Exporter les métriques

## Interface GUI (PyQt5)

```bash
python main.py --gui
```

## Interface CLI

## Exemple 1 : Iris, régression logistique, standardisation
```bash
python main.py --dataset iris --model logreg --scaling standard --test_size 0.2 --roc --export iris_logreg.csv
```

## Exemple 2 : Wine, Random Forest, normalisation, paramètres personnalisés
```bash
python main.py --dataset wine --model rf --scaling minmax --params n_estimators=100 max_depth=5 --export wine_rf.csv
```

## Exemple 3 : Jeu de données CSV utilisateur
```bash
python main.py --dataset csv --csv_path monjeu.csv --model knn --params n_neighbors=7 --export custom_knn.txt
```

## Exemple 4 : Jeu de données SVM (libsvm)
```bash
python main.py --dataset svm --svm_path mondataset.svm --model svc --params C=1.0 kernel='rbf' --export svm_svc.csv
```

