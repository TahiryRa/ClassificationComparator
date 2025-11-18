from PyQt5.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton, QTreeView
from PyQt5.QtWidgets import QFileSystemModel
from PyQt5.QtCore import Qt
import os

class FilePickerDialog(QDialog):
    """Simple embedded file picker using QFileSystemModel and QTreeView.

    Usage:
        dlg = FilePickerDialog(start_dir, name_filter='*.csv')
        if dlg.exec_():
            path = dlg.selected_file()
    """
    def __init__(self, start_dir=None, name_filter=None, parent=None):
        super().__init__(parent)
        self.setWindowTitle('Sélectionner le fichier')
        self.setModal(True)
        self.resize(700, 400)

        start_dir = start_dir or os.getcwd()
        if not os.path.isdir(start_dir):
            start_dir = os.path.dirname(start_dir) or os.getcwd()

        layout = QVBoxLayout()

        top_row = QHBoxLayout()
        top_row.addWidget(QLabel('Chemin:'))
        self.path_edit = QLineEdit(start_dir)
        top_row.addWidget(self.path_edit)
        parent_btn = QPushButton('Parent')
        parent_btn.clicked.connect(self.on_parent)
        top_row.addWidget(parent_btn)

        go_btn = QPushButton('Aller')
        go_btn.clicked.connect(self.on_go)
        top_row.addWidget(go_btn)
        layout.addLayout(top_row)

        self.model = QFileSystemModel()
        self.model.setRootPath(start_dir)
        if name_filter:
            # QFileSystemModel filters via setNameFilters on filter proxy, but we can simulate by setting name filters
            try:
                self.model.setNameFilters([name_filter])
                self.model.setNameFilterDisables(False)
            except Exception:
                pass

        self.view = QTreeView()
        self.view.setModel(self.model)
        self.view.setRootIndex(self.model.index(start_dir))
        self.view.setColumnHidden(1, True)
        self.view.setColumnHidden(2, True)
        self.view.setColumnHidden(3, True)
        self.view.doubleClicked.connect(self.on_double_click)
        layout.addWidget(self.view)

        btn_row = QHBoxLayout()
        self.ok_btn = QPushButton('OK')
        self.ok_btn.clicked.connect(self.accept)
        self.cancel_btn = QPushButton('Annuler')
        self.cancel_btn.clicked.connect(self.reject)
        btn_row.addStretch()
        btn_row.addWidget(self.ok_btn)
        btn_row.addWidget(self.cancel_btn)
        layout.addLayout(btn_row)

        self.setLayout(layout)

    def on_go(self):
        path = self.path_edit.text().strip()
        if os.path.isdir(path):
            self.view.setRootIndex(self.model.index(path))
        else:
            # if it's a file, go to its directory
            d = os.path.dirname(path)
            if os.path.isdir(d):
                self.view.setRootIndex(self.model.index(d))

    def on_parent(self):
        # Navigate to the parent directory of the current view root
        try:
            root_idx = self.view.rootIndex()
            if not root_idx.isValid():
                # fallback to path in QLineEdit
                current = self.path_edit.text().strip()
            else:
                current = self.model.filePath(root_idx)

            parent = os.path.dirname(current)
            if parent and os.path.isdir(parent):
                self.view.setRootIndex(self.model.index(parent))
                self.path_edit.setText(parent)
        except Exception:
            # keep behavior simple: ignore errors
            pass

    def on_double_click(self, index):
        # If double-clicked is a directory, enter it; if it's a file, accept
        if not index.isValid():
            return

        if self.model.isDir(index):
            path = self.model.filePath(index)
            # set the view root to the clicked directory and update the path edit
            self.view.setRootIndex(index)
            self.path_edit.setText(path)
        else:
            self.accept()

    def selected_file(self):
        idx = self.view.currentIndex()
        if not idx.isValid():
            return None
        path = self.model.filePath(idx)
        return path
