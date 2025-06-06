# Exemples d'utilisation du comparateur de classifieurs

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

# Exemple GUI ; interface graphique 
```bash
python main.py --gui
```
