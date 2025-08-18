"""
Interface graphique simple pour ClassificationComparator.
"""
import sys
import os
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QFileDialog, QComboBox, QLineEdit, QCheckBox, QMessageBox)
from PyQt5.QtCore import Qt
from data_loader import load_dataset
from preprocessing import preprocess_data
from classifier_models import get_model, train_model, predict_model, predict_proba_model
from evaluation import evaluate_model, plot_confusion_matrix, plot_roc_curve, export_metrics, plot_confusion_and_roc, plot_confusion_roc_metrics, MODEL_LABELS, DATASET_LABELS
from sklearn.model_selection import train_test_split

class ClassificationComparatorGUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('ClassificationComparator - GUI')
        self.setGeometry(100, 100, 400, 400)
        layout = QVBoxLayout()

        layout.addWidget(QLabel('Jeu de données :'))
        self.dataset_cb = QComboBox()
        # Utilisation des labels globaux pour l'affichage
        self.dataset_cb.addItems([DATASET_LABELS[k] for k in DATASET_LABELS])
        self.dataset_keys = list(DATASET_LABELS.keys())
        layout.addWidget(self.dataset_cb)

        # Remplacement des labels pour permettre l'édition des chemins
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
        # Affichage des labels lisibles pour les modèles
        self.model_cb.addItems([MODEL_LABELS[k] for k in MODEL_LABELS])
        self.model_keys = list(MODEL_LABELS.keys())
        layout.addWidget(self.model_cb)

        layout.addWidget(QLabel('Proportion test (0.2 = 20%) :'))
        self.test_size = QLineEdit('0.2')
        layout.addWidget(self.test_size)

        layout.addWidget(QLabel('Stratégie valeurs manquantes :'))
        self.missing_cb = QComboBox()
        self.missing_cb.addItems(['mean', 'median', 'most_frequent'])
        layout.addWidget(self.missing_cb)

        layout.addWidget(QLabel('Scaling :'))
        self.scaling_cb = QComboBox()
        # Labels lisibles pour le scaling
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
        self.update_file_inputs()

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
            # Vérification des chemins requis
            if dataset_key == 'csv' and not csv_path:
                QMessageBox.warning(self, 'Erreur', 'Veuillez saisir le chemin du fichier CSV.')
                return
            if dataset_key == 'svm' and not svm_path:
                QMessageBox.warning(self, 'Erreur', 'Veuillez saisir le chemin du fichier LIBSVM.')
                return
            model_name = self.model_keys[self.model_cb.currentIndex()]
            test_size = float(self.test_size.text())
            missing = self.missing_cb.currentText()
            scaling = self.scaling_cb.currentText()
            export_file = self.export_path.text() or None
            roc = self.roc_cb.isChecked()
            # Lecture et parsing des paramètres du modèle
            params_str = self.model_params.text().strip()
            model_params = {}
            if params_str:
                for p in params_str.split():
                    if '=' in p:
                        k, v = p.split('=', 1)
                        try:
                            v = eval(v)
                        except:
                            pass
                        model_params[k] = v
            X, y, target_names = load_dataset(dataset_key, csv_path, svm_path)
            scaling_val = None if scaling == 'none' else scaling
            X_prep = preprocess_data(X, missing_strategy=missing, scaling=scaling_val)
            X_train, X_test, y_train, y_test = train_test_split(X_prep, y, test_size=test_size, random_state=42, stratify=y)
            model = get_model(model_name, **model_params)
            model = train_model(model, X_train, y_train)
            y_pred = predict_model(model, X_test)
            y_proba = predict_proba_model(model, X_test) if hasattr(model, 'predict_proba') else None
            average = 'binary' if len(target_names) == 2 else 'macro'
            metrics = evaluate_model(y_test, y_pred, y_proba, average=average)
            # Avant l'appel à plot_confusion_roc_metrics, passe le chemin du fichier en attribut temporaire pour l'affichage
            if dataset_key == 'csv':
                import types
                plot_confusion_roc_metrics._csv_path = csv_path
            elif dataset_key == 'svm':
                import types
                plot_confusion_roc_metrics._svm_path = svm_path
            else:
                if hasattr(plot_confusion_roc_metrics, '_csv_path'):
                    del plot_confusion_roc_metrics._csv_path
                if hasattr(plot_confusion_roc_metrics, '_svm_path'):
                    del plot_confusion_roc_metrics._svm_path
            plot_confusion_roc_metrics(
                y_test, y_pred, y_proba if roc else None, target_names, metrics,
                model_name=model_name,
                model_params=model_params,
                dataset_name=dataset_key,
                test_size=test_size,
                missing_strategy=missing,
                scaling=scaling
            )
            if export_file:
                export_metrics(metrics, export_file)
                QMessageBox.information(self, 'Export', f"Métriques exportées dans {export_file}")
        except Exception as e:
            QMessageBox.critical(self, 'Erreur', str(e))

def run_gui():
    # Solution automatique : forcer xcb si Wayland détecté
    if os.environ.get('WAYLAND_DISPLAY') and not os.environ.get('QT_QPA_PLATFORM'):
        os.environ['QT_QPA_PLATFORM'] = 'xcb'
    app = QApplication(sys.argv)
    window = ClassificationComparatorGUI()
    window.show()
    sys.exit(app.exec_())
