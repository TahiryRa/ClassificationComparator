from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
                             QComboBox, QSpinBox, QDoubleSpinBox, QCheckBox, QWidget)
from PyQt5.QtCore import Qt
import json

class ParameterEditorDialog(QDialog):
    """Dialog to edit model parameters based on a parameter spec.

    The spec is a list of dicts with keys: name, type, default, choices, min, max, help
    """
    def __init__(self, model_key: str, spec: list, initial_params: dict = None, parent=None):
        super().__init__(parent)
        self.setWindowTitle(f"Paramètres: {model_key}")
        self.spec = spec or []
        self.initial_params = initial_params or {}
        self.controls = {}

        self.layout = QVBoxLayout()

        for p in self.spec:
            name = p.get('name')
            ptype = p.get('type', 'str')
            default = p.get('default')
            choices = p.get('choices')

            row = QHBoxLayout()
            label = QLabel(f"{name}")
            row.addWidget(label)

            # Determine widget
            if choices:
                w = QComboBox()
                w.addItems([str(c) for c in choices])
                val = self.initial_params.get(name, default)
                if val is not None and str(val) in [str(c) for c in choices]:
                    w.setCurrentIndex([str(c) for c in choices].index(str(val)))
            elif ptype == 'int' and default is not None:
                w = QSpinBox()
                w.setMinimum(p.get('min', -2147483648))
                w.setMaximum(p.get('max', 2147483647))
                w.setValue(int(self.initial_params.get(name, default)))
            elif ptype == 'float' and default is not None:
                w = QDoubleSpinBox()
                w.setMinimum(p.get('min', -1e12))
                w.setMaximum(p.get('max', 1e12))
                w.setDecimals(6)
                w.setValue(float(self.initial_params.get(name, default)))
            elif ptype == 'bool':
                w = QCheckBox()
                w.setChecked(bool(self.initial_params.get(name, default)))
            else:
                # Fallback to editable line (supports empty for None)
                w = QLineEdit()
                v = self.initial_params.get(name, default)
                if v is not None:
                    w.setText(str(v))
                else:
                    w.setPlaceholderText('None')

            row.addWidget(w)
            self.controls[name] = (w, p)
            self.layout.addLayout(row)

        btn_row = QHBoxLayout()
        self.ok_btn = QPushButton('OK')
        self.ok_btn.clicked.connect(self.accept)
        self.cancel_btn = QPushButton('Annuler')
        self.cancel_btn.clicked.connect(self.reject)
        btn_row.addWidget(self.ok_btn)
        btn_row.addWidget(self.cancel_btn)
        self.layout.addLayout(btn_row)

        self.setLayout(self.layout)

    def get_params(self):
        out = {}
        for name, (w, p) in self.controls.items():
            ptype = p.get('type', 'str')
            choices = p.get('choices')
            if choices:
                out[name] = w.currentText()
            elif isinstance(w, QSpinBox):
                out[name] = int(w.value())
            elif isinstance(w, QDoubleSpinBox):
                out[name] = float(w.value())
            elif isinstance(w, QCheckBox):
                out[name] = bool(w.isChecked())
            else:
                txt = w.text().strip()
                if txt == '' or txt.lower() == 'none':
                    out[name] = None
                else:
                    # try to coerce numeric
                    try:
                        if ptype == 'int':
                            out[name] = int(txt)
                        elif ptype == 'float':
                            out[name] = float(txt)
                        elif ptype == 'bool':
                            out[name] = txt.lower() in ('1', 'true', 'yes')
                        else:
                            out[name] = txt
                    except Exception:
                        out[name] = txt
        return out

    def accept(self):
        super().accept()
