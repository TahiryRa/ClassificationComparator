"""
Interface graphique simple pour ClassificationComparator.
"""
import sys
import os
import traceback
import ast
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QFileDialog, QComboBox, QLineEdit, QCheckBox, QMessageBox)
from PyQt5.QtCore import Qt
from data_loader import load_dataset
from preprocessing import preprocess_data
from core import run_classification, run_regression
from evaluation import plot_confusion_roc_metrics, export_metrics
from model_registry import get_model_labels, DATASET_LABELS
from sklearn.model_selection import train_test_split

class ClassificationComparatorGUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('ClassificationComparator - GUI')
        self.setGeometry(100, 100, 400, 400)
        layout = QVBoxLayout()

        layout.addWidget(QLabel('Tâche :'))
        self.task_cb = QComboBox()
        self.task_cb.addItems(['Classification', 'Régression'])
        layout.addWidget(self.task_cb)

        layout.addWidget(QLabel('Jeu de données :'))
        self.dataset_cb = QComboBox()
        self.dataset_cb.addItems([DATASET_LABELS[k] for k in DATASET_LABELS])
        self.dataset_keys = list(DATASET_LABELS.keys())
        layout.addWidget(self.dataset_cb)

        self.csv_label = QLabel('Chemin du fichier CSV :')
        layout.addWidget(self.csv_label)
        self.csv_path = QLineEdit()
        self.csv_path.setPlaceholderText('Chemin du CSV')
        self.csv_path.setReadOnly(False)
        layout.addWidget(self.csv_path)

        self.svm_label = QLabel('Chemin du fichier LIBSVM :')
        layout.addWidget(self.svm_label)
        self.svm_path = QLineEdit()
        self.svm_path.setPlaceholderText('Chemin du fichier LIBSVM')
        self.svm_path.setReadOnly(False)
        layout.addWidget(self.svm_path)

        layout.addWidget(QLabel('Modèle :'))
        self.model_cb = QComboBox()
        self.model_keys = []
        layout.addWidget(self.model_cb)
        self.update_model_list()

        layout.addWidget(QLabel('Proportion test (0.2 = 20%) :'))
        self.test_size = QLineEdit('0.2')
        layout.addWidget(self.test_size)

        layout.addWidget(QLabel('Stratégie valeurs manquantes :'))
        self.missing_cb = QComboBox()
        self.missing_cb.addItems(['mean', 'median', 'most_frequent'])
        layout.addWidget(self.missing_cb)

        layout.addWidget(QLabel('Scaling :'))
        self.scaling_cb = QComboBox()
        scaling_labels = {
            'none': 'Aucun',
            'standard': 'Standardisation (moyenne=0, écart-type=1)',
            'minmax': 'MinMax (0-1)'
        }
        self.scaling_cb.addItems(scaling_labels.values())
        self.scaling_keys = list(scaling_labels.keys())
        layout.addWidget(self.scaling_cb)

        self.roc_cb = QCheckBox('Afficher la courbe ROC (binaire)')
        layout.addWidget(self.roc_cb)

        self.export_path = QLineEdit()
        self.export_path.setPlaceholderText('Fichier d\'export (optionnel)')
        layout.addWidget(self.export_path)

        layout.addWidget(QLabel('Paramètres du modèle (clé=valeur, séparés par des espaces) :'))
        self.model_params = QLineEdit()
        self.model_params.setPlaceholderText('ex: n_neighbors=5 weights="distance"')
        layout.addWidget(self.model_params)

        self.run_btn = QPushButton('Lancer la comparaison')
        self.run_btn.clicked.connect(self.run_comparison)
        layout.addWidget(self.run_btn)

        self.setLayout(layout)

        self.dataset_cb.currentIndexChanged.connect(self.update_file_inputs)
        self.task_cb.currentIndexChanged.connect(self.update_model_list)
        self.update_file_inputs()
    def update_model_list(self):
        task = 'classification' if self.task_cb.currentIndex() == 0 else 'regression'
        labels = get_model_labels(task)
        self.model_cb.clear()
        self.model_cb.addItems([labels[k] for k in labels])
        self.model_keys = list(labels.keys())

    def choose_csv(self):
        # Désactive complètement la fenêtre de sélection, active la saisie manuelle
        self.csv_path.setReadOnly(False)
        self.csv_path.setFocus()
        QMessageBox.information(self, 'Saisie manuelle', "Veuillez saisir le chemin complet du fichier CSV dans le champ prévu.")

    def choose_svm(self):
        self.svm_path.setReadOnly(False)
        self.svm_path.setFocus()
        QMessageBox.information(self, 'Saisie manuelle', "Veuillez saisir le chemin complet du fichier LIBSVM dans le champ prévu.")

    def update_file_inputs(self):
        # Utilise l'index pour obtenir la clé du dataset
        dataset_key = self.dataset_keys[self.dataset_cb.currentIndex()]
        self.csv_label.setEnabled(dataset_key == 'csv')
        self.csv_path.setEnabled(dataset_key == 'csv')
        self.svm_label.setEnabled(dataset_key == 'svm')
        self.svm_path.setEnabled(dataset_key == 'svm')

    def run_comparison(self):
        try:
            dataset_key = self.dataset_keys[self.dataset_cb.currentIndex()]
            csv_path = self.csv_path.text() if dataset_key == 'csv' else None
            svm_path = self.svm_path.text() if dataset_key == 'svm' else None
            if dataset_key == 'csv' and not csv_path:
                QMessageBox.warning(self, 'Erreur', 'Veuillez saisir le chemin du fichier CSV.')
                return
            if dataset_key == 'svm' and not svm_path:
                QMessageBox.warning(self, 'Erreur', 'Veuillez saisir le chemin du fichier LIBSVM.')
                return
            model_name = self.model_keys[self.model_cb.currentIndex()]
            test_size = float(self.test_size.text())
            missing = self.missing_cb.currentText()
            # Utiliser la clé backend correspondant au label affiché
            scaling = self.scaling_keys[self.scaling_cb.currentIndex()]
            export_file = self.export_path.text() or None
            roc = self.roc_cb.isChecked()
            params_str = self.model_params.text().strip()
            model_params = {}
            if params_str:
                for p in params_str.split():
                    if '=' in p:
                        k, v = p.split('=', 1)
                        try:
                            v = ast.literal_eval(v)
                        except (ValueError, SyntaxError):
                            pass
                        model_params[k] = v
            task = 'classification' if self.task_cb.currentIndex() == 0 else 'regression'
            if task == 'classification':
                result = run_classification(
                    dataset=dataset_key,
                    model_name=model_name,
                    params=model_params,
                    test_size=test_size,
                    missing=missing,
                    scaling=scaling,
                    csv_path=csv_path,
                    svm_path=svm_path,
                    roc=roc
                )
                metrics = result['metrics']
                # Affichage graphique
                plot_confusion_roc_metrics(
                    result['y_test'], result['y_pred'], result['y_proba'] if roc else None, result['target_names'], metrics,
                    model_name=model_name,
                    model_params=model_params,
                    dataset_name=dataset_key,
                    test_size=test_size,
                    missing_strategy=missing,
                    scaling=scaling
                )
            else:
                result = run_regression(
                    dataset=dataset_key,
                    model_name=model_name,
                    params=model_params,
                    test_size=test_size,
                    missing=missing,
                    scaling=scaling,
                    csv_path=csv_path,
                    svm_path=svm_path
                )
                metrics = result['metrics']
                import matplotlib.pyplot as plt
                plt.scatter(result['y_test'], result['y_pred'], alpha=0.7)
                plt.xlabel('Valeurs réelles')
                plt.ylabel('Prédictions')
                plt.title('Comparaison valeurs réelles vs prédictions')
                plt.plot([min(result['y_test']), max(result['y_test'])], [min(result['y_test']), max(result['y_test'])], 'r--')
                plt.show()
            if export_file:
                export_metrics(metrics, export_file)
                QMessageBox.information(self, 'Export', f"Métriques exportées dans {export_file}")
        except Exception as e:
            
            traceback.print_exc()
            QMessageBox.critical(self, 'Erreur', str(e))

def run_gui():
    # Solution automatique : forcer xcb si Wayland détecté
    if os.environ.get('WAYLAND_DISPLAY') and not os.environ.get('QT_QPA_PLATFORM'):
        os.environ['QT_QPA_PLATFORM'] = 'xcb'
    app = QApplication(sys.argv)
    window = ClassificationComparatorGUI()
    window.show()
    sys.exit(app.exec_())
