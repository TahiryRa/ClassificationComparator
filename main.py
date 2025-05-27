"""
Fichier principal : interface utilisateur CLI pour comparer des classifieurs.
"""
import argparse
from data_loader import load_dataset
from preprocessing import preprocess_data
from models import get_model, train_model, predict_model, predict_proba_model
from evaluation import evaluate_model, plot_confusion_matrix, plot_roc_curve, export_metrics
from sklearn.model_selection import train_test_split

# Exemples d'utilisation en fin de fichier

def main():
    parser = argparse.ArgumentParser(description="Comparateur d'algorithmes de classification.")
    parser.add_argument('--dataset', choices=['iris', 'wine', 'breast_cancer', 'csv', 'svm'], required=True, help='Jeu de données à utiliser')
    parser.add_argument('--csv_path', type=str, help='Chemin du CSV personnalisé')
    parser.add_argument('--svm_path', type=str, help='Chemin du fichier SVM (libsvm)')
    parser.add_argument('--model', choices=['logreg', 'knn', 'dt', 'rf', 'svc'], required=True, help='Modèle à utiliser')
    parser.add_argument('--test_size', type=float, default=0.2, help='Proportion du jeu de test (ex: 0.2)')
    parser.add_argument('--missing', choices=['mean', 'median', 'most_frequent'], default='mean', help='Stratégie valeurs manquantes')
    parser.add_argument('--scaling', choices=['standard', 'minmax', 'none'], default='none', help='Type de scaling')
    parser.add_argument('--export', type=str, help='Fichier d\'export des métriques')
    parser.add_argument('--roc', action='store_true', help='Afficher la courbe ROC (binaire)')
    parser.add_argument('--params', nargs='*', help='Paramètres du modèle sous forme clé=valeur')
    args = parser.parse_args()

    # Chargement des données
    X, y, target_names = load_dataset(args.dataset, args.csv_path, getattr(args, 'svm_path', None))
    # Prétraitement
    scaling = None if args.scaling == 'none' else args.scaling
    X_prep = preprocess_data(X, missing_strategy=args.missing, scaling=scaling)
    # Séparation train/test
    X_train, X_test, y_train, y_test = train_test_split(X_prep, y, test_size=args.test_size, random_state=42, stratify=y)
    # Paramètres du modèle
    model_params = {}
    if args.params:
        for p in args.params:
            k, v = p.split('=')
            try:
                v = eval(v)
            except:
                pass
            model_params[k] = v
    # Modèle
    model = get_model(args.model, **model_params)
    model = train_model(model, X_train, y_train)
    y_pred = predict_model(model, X_test)
    # Probabilités pour ROC
    y_proba = predict_proba_model(model, X_test) if hasattr(model, 'predict_proba') else None
    # Type de problème
    average = 'binary' if len(target_names) == 2 else 'macro'
    # Évaluation
    metrics = evaluate_model(y_test, y_pred, y_proba, average=average)
    print("\nMétriques :")
    for k, v in metrics.items():
        print(f"{k}: {v}")
    print("\nMatrice de confusion :")
    plot_confusion_matrix(y_test, y_pred, target_names)
    if args.roc and y_proba is not None and len(target_names) == 2:
        plot_roc_curve(y_test, y_proba)
    # Export
    if args.export:
        export_metrics(metrics, args.export)
        print(f"Métriques exportées dans {args.export}")

if __name__ == "__main__":
    main()

"""
Exemple d'utilisation :
python main.py --dataset iris --model logreg --scaling standard --test_size 0.2 --roc --export resultats.csv
python main.py --dataset csv --csv_path monjeu.csv --model rf --params n_estimators=100 max_depth=5
"""
