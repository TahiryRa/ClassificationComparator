"""
Fichier principal : interface utilisateur CLI pour comparer des classifieurs.
"""
import argparse
import ast
from core import run_classification, run_regression
from evaluation import plot_confusion_roc_metrics, export_metrics
from model_registry import DATASET_LABELS 

# Exemples d'utilisation en fin de fichier

def main():

    parser = argparse.ArgumentParser(description="Comparateur d'algorithmes de classification et régression.")
    parser.add_argument('--gui', action='store_true', help='Lancer l\'interface graphique PyQt5')
    parser.add_argument('--web', action='store_true', help='Lancer l\'interface web (Streamlit)')
    parser.add_argument('--task', choices=['classification', 'regression'], default='classification', help='Type de tâche')
    parser.add_argument('--dataset', choices=['iris', 'wine', 'breast_cancer', 'csv_comma', 'csv_semicolon', 'svm'], help='Jeu de données à utiliser')
    parser.add_argument('--csv_path', type=str, help='Chemin du CSV personnalisé')
    parser.add_argument('--svm_path', type=str, help='Chemin du fichier SVM (libsvm)')
    parser.add_argument('--model', help='Modèle à utiliser (classification: logreg, knn, dt, rf, svc, xgb | regression: linear, ...)')
    parser.add_argument('--test_size', type=float, default=0.2, help='Proportion du jeu de test (ex: 0.2)')
    parser.add_argument('--missing', choices=['mean', 'median', 'most_frequent'], default='mean', help='Stratégie valeurs manquantes')
    parser.add_argument('--scaling', choices=['standard', 'minmax', 'none'], default='none', help='Type de scaling')
    parser.add_argument('--export', type=str, help='Fichier d\'export des métriques')
    parser.add_argument('--roc', action='store_true', help='Afficher la courbe ROC (binaire, classification uniquement)')
    parser.add_argument('--params', nargs='*', help='Paramètres du modèle sous forme clé=valeur')
    args = parser.parse_args()


    if args.gui:
        from gui import run_gui
        run_gui()
        return

    if args.web:
        import subprocess
        import sys
        print("Lancement de l'interface web Streamlit...")
        # Lance streamlit avec le fichier web_gui.py
        subprocess.run([sys.executable, "-m", "streamlit", "run", "web_gui.py"])
        return

    # Vérification des arguments requis en mode CLI

    if not args.dataset or not args.model:
        parser.error("--dataset et --model sont obligatoires en mode ligne de commande.")


    model_params = {}
    if args.params:
        for p in args.params:
            k, v = p.split('=')
            try:
                v = ast.literal_eval(v)
            except (ValueError, SyntaxError):
                # keep as string if it cannot be parsed as a Python literal
                pass
            model_params[k] = v

    if args.task == 'classification':
        result = run_classification(
            dataset=args.dataset,
            model_name=args.model,
            params=model_params,
            test_size=args.test_size,
            missing=args.missing,
            scaling=args.scaling,
            csv_path=args.csv_path,
            svm_path=getattr(args, 'svm_path', None),
            roc=args.roc
        )
        print("\nMétriques :")
        for k, v in result['metrics'].items():
            print(f"{k}: {v}")
        print("\nMatrice de confusion et ROC :")
        plot_confusion_roc_metrics(
            result['y_test'], result['y_pred'], result['y_proba'] if args.roc else None, result['target_names'], result['metrics'],
            model_name=args.model,
            model_params=model_params,
            dataset_name=args.dataset,
            test_size=args.test_size,
            missing_strategy=args.missing,
            scaling=args.scaling,
            dataset_path=(args.csv_path if str(args.dataset).startswith('csv') else (args.svm_path if args.dataset == 'svm' else None))
        )
        metrics = result['metrics']
    elif args.task == 'regression':
        result = run_regression(
            dataset=args.dataset,
            model_name=args.model,
            params=model_params,
            test_size=args.test_size,
            missing=args.missing,
            scaling=args.scaling,
            csv_path=args.csv_path,
            svm_path=getattr(args, 'svm_path', None)
        )
        print("\nMétriques de régression :")
        for k, v in result['metrics'].items():
            print(f"{k}: {v}")
        import matplotlib.pyplot as plt
        plt.scatter(result['y_test'], result['y_pred'], alpha=0.7)
        plt.xlabel('Valeurs réelles')
        plt.ylabel('Prédictions')
        plt.title('Comparaison valeurs réelles vs prédictions')
        plt.plot([min(result['y_test']), max(result['y_test'])], [min(result['y_test']), max(result['y_test'])], 'r--')
        plt.show()
        metrics = result['metrics']
    else:
        raise ValueError("Tâche inconnue : classification ou regression attendue.")

    if args.export:
        export_metrics(metrics, args.export)
        print(f"Métriques exportées dans {args.export}")

if __name__ == "__main__":
    main()

"""
Exemple d'utilisation :
python main.py --dataset iris --model logreg --scaling standard --test_size 0.2 --roc --export resultats.csv
python main.py --dataset csv_comma --csv_path monjeu.csv --model rf --params n_estimators=100 max_depth=5
"""
