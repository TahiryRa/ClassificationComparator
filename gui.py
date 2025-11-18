"""
Interface graphique simple pour ClassificationComparator.
"""
import sys
import os
import traceback
import ast
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QFileDialog, QComboBox, QLineEdit, QCheckBox, QMessageBox, QDialog)
from PyQt5.QtCore import Qt
from data_loader import load_dataset
from preprocessing import preprocess_data
from core import run_classification, run_regression
from evaluation import plot_confusion_roc_metrics, export_metrics
from model_registry import get_model_labels, DATASET_LABELS, get_model_param_spec
from dialogs.parameter_editor import ParameterEditorDialog
from dialogs.file_picker import FilePickerDialog
import json
from gui_helpers import parse_model_params, get_last_dir, set_last_dir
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
        self.csv_btn = QPushButton('Choisir...')
        self.csv_btn.clicked.connect(self.choose_csv)
        layout.addWidget(self.csv_btn)

        self.svm_label = QLabel('Chemin du fichier LIBSVM :')
        layout.addWidget(self.svm_label)
        self.svm_path = QLineEdit()
        self.svm_path.setPlaceholderText('Chemin du fichier LIBSVM')
        self.svm_path.setReadOnly(False)
        layout.addWidget(self.svm_path)
        self.svm_btn = QPushButton('Choisir...')
        self.svm_btn.clicked.connect(self.choose_svm)
        layout.addWidget(self.svm_btn)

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
        self.edit_params_btn = QPushButton('Éditer paramètres...')
        self.edit_params_btn.clicked.connect(self.open_param_editor)
        layout.addWidget(self.edit_params_btn)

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
        # Disable ROC option for regression tasks
        try:
            self.roc_cb.setEnabled(task == 'classification')
        except Exception:
            pass

    def choose_csv(self):
        # Use embedded FilePickerDialog to avoid native-dialog z-order problems
        # Use persisted last dir if available
        start_dir = get_last_dir('csv', None) or os.path.dirname(self.csv_path.text()) or os.getcwd()
        dlg = FilePickerDialog(start_dir=start_dir, name_filter='*.csv', parent=self)
        if dlg.exec_():
            path = dlg.selected_file()
            if path:
                self.csv_path.setText(path)
                try:
                    set_last_dir('csv', path)
                except Exception:
                    pass

    def choose_svm(self):
        start_dir = get_last_dir('svm', None) or os.path.dirname(self.svm_path.text()) or os.getcwd()
        dlg = FilePickerDialog(start_dir=start_dir, name_filter=None, parent=self)
        if dlg.exec_():
            path = dlg.selected_file()
            if path:
                self.svm_path.setText(path)
                try:
                    set_last_dir('svm', path)
                except Exception:
                    pass

    def update_file_inputs(self):
        # Utilise l'index pour obtenir la clé du dataset
        dataset_key = self.dataset_keys[self.dataset_cb.currentIndex()]
        # CSV controls enabled for any csv variant (csv_comma, csv_semicolon)
        is_csv = str(dataset_key).startswith('csv')
        self.csv_label.setEnabled(is_csv)
        self.csv_path.setEnabled(is_csv)
        try:
            self.csv_btn.setEnabled(is_csv)
        except Exception:
            pass
        self.svm_label.setEnabled(dataset_key == 'svm')
        self.svm_path.setEnabled(dataset_key == 'svm')
        try:
            self.svm_btn.setEnabled(dataset_key == 'svm')
        except Exception:
            pass

    def open_param_editor(self):
        # Open a parameter editor dialog for the selected model
        try:
            model_key = self.model_keys[self.model_cb.currentIndex()]
        except Exception:
            QMessageBox.warning(self, 'Erreur', 'Aucun modèle sélectionné')
            return
        spec = get_model_param_spec(model_key)
        # Try to load existing params from the text (JSON preferred)
        existing = {}
        text = self.model_params.text().strip()
        if text:
            try:
                existing = json.loads(text)
            except Exception:
                # ignore and pass empty existing
                existing = {}
        dlg = ParameterEditorDialog(model_key, spec, initial_params=existing, parent=self)
        if dlg.exec_() == QDialog.Accepted:
            params = dlg.get_params()
            # Store as compact JSON in the line edit
            self.model_params.setText(json.dumps(params))

    def run_comparison(self):
        try:
            dataset_key = self.dataset_keys[self.dataset_cb.currentIndex()]
            csv_path = self.csv_path.text() if str(dataset_key).startswith('csv') else None
            svm_path = self.svm_path.text() if dataset_key == 'svm' else None
            if str(dataset_key).startswith('csv') and not csv_path:
                QMessageBox.warning(self, 'Erreur', 'Veuillez saisir le chemin du fichier CSV.')
                return
            if dataset_key == 'svm' and not svm_path:
                QMessageBox.warning(self, 'Erreur', 'Veuillez saisir le chemin du fichier LIBSVM.')
                return
            model_name = self.model_keys[self.model_cb.currentIndex()]
            # Validate test_size
            try:
                test_size = float(self.test_size.text())
            except Exception:
                QMessageBox.warning(self, 'Erreur', 'La proportion de test doit être un nombre (ex: 0.2).')
                return
            if not (0.0 < test_size < 1.0):
                QMessageBox.warning(self, 'Erreur', 'La proportion de test doit être entre 0 et 1 (ex: 0.2).')
                return
            # Validate files exist when provided
            if str(dataset_key).startswith('csv') and csv_path and not os.path.exists(csv_path):
                QMessageBox.warning(self, 'Erreur', f"Le fichier CSV '{csv_path}' n'existe pas.")
                return
            if dataset_key == 'svm' and svm_path and not os.path.exists(svm_path):
                QMessageBox.warning(self, 'Erreur', f"Le fichier LIBSVM '{svm_path}' n'existe pas.")
                return
            missing = self.missing_cb.currentText()
            # Utiliser la clé backend correspondant au label affiché
            scaling = self.scaling_keys[self.scaling_cb.currentIndex()]
            export_file = self.export_path.text() or None
            roc = self.roc_cb.isChecked()
            params_str = self.model_params.text().strip()
            # Parse model parameters using helper (JSON or key=value pairs)
            try:
                model_params = parse_model_params(params_str)
            except ValueError as ex:
                QMessageBox.warning(self, 'Erreur parsing paramètres', str(ex))
                return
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
                    scaling=scaling,
                    dataset_path=(csv_path if str(dataset_key).startswith('csv') else (svm_path if dataset_key == 'svm' else None))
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
