from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout,
    QLabel, QComboBox, QPushButton,
    QTextEdit, QMessageBox
)


class RuleEditor(QWidget):

    def __init__(self, var_repo, term_repo, rule_repo):
        super().__init__()

        self.var_repo = var_repo
        self.term_repo = term_repo
        self.rule_repo = rule_repo

        self.build_ui()
        self.load_vars()

        self.conditions = []
        self.current_op = "AND"

    # =========================
    # UI
    # =========================
    def build_ui(self):

        layout = QVBoxLayout(self)

        # ===== IF =====
        layout.addWidget(QLabel("IF (условия)"))

        self.var_if = QComboBox()
        self.term_if = QComboBox()

        self.op_box = QComboBox()
        self.op_box.addItems(["AND", "OR"])

        btn_add_cond = QPushButton("Добавить условие")
        btn_add_op = QPushButton("Добавить оператор")

        layout.addWidget(self.var_if)
        layout.addWidget(self.term_if)
        layout.addWidget(self.op_box)
        layout.addWidget(btn_add_cond)
        layout.addWidget(btn_add_op)

        # ===== THEN =====
        layout.addWidget(QLabel("THEN (результат)"))

        self.var_then = QComboBox()
        self.term_then = QComboBox()

        layout.addWidget(self.var_then)
        layout.addWidget(self.term_then)

        # ===== PREVIEW =====
        self.preview = QTextEdit()
        self.preview.setReadOnly(True)
        layout.addWidget(self.preview)

        # ===== BUTTON =====
        btn_save = QPushButton("Сохранить правило")
        layout.addWidget(btn_save)

        # signals
        btn_add_cond.clicked.connect(self.add_condition)
        btn_add_op.clicked.connect(self.add_operator)
        btn_save.clicked.connect(self.save_rule)

        self.var_if.currentIndexChanged.connect(self.load_if_terms)
        self.var_then.currentIndexChanged.connect(self.load_then_terms)

    # =========================
    # LOAD VARS
    # =========================
    def load_vars(self):

        self.var_if.blockSignals(True)
        self.var_then.blockSignals(True)

        self.var_if.clear()
        self.var_then.clear()

        vars_ = self.var_repo.get_all()

        for v in vars_:
            self.var_if.addItem(v["name"], v["id"])
            self.var_then.addItem(v["name"], v["id"])

        self.var_if.blockSignals(False)
        self.var_then.blockSignals(False)

        self.load_if_terms()
        self.load_then_terms()

    # =========================
    # TERMS IF
    # =========================
    def load_if_terms(self):

        self.term_if.clear()

        vid = self.var_if.currentData()
        if vid is None:
            return

        terms = self.term_repo.get_by_variable(vid)

        for t in terms:
            self.term_if.addItem(t["name"])

    # =========================
    # TERMS THEN
    # =========================
    def load_then_terms(self):

        self.term_then.clear()

        vid = self.var_then.currentData()
        if vid is None:
            return

        terms = self.term_repo.get_by_variable(vid)

        for t in terms:
            self.term_then.addItem(t["name"])

    # =========================
    # ADD CONDITION
    # =========================
    def add_condition(self):

        var = self.var_if.currentText()
        term = self.term_if.currentText()

        if not var or not term:
            return

        self.conditions.append({
            "type": "cond",
            "variable": var,
            "term": term,
            "op": self.current_op
        })

        self.update_preview()

    # =========================
    # ADD OPERATOR
    # =========================
    def add_operator(self):

        self.current_op = self.op_box.currentText()

        self.conditions.append({
            "type": "op",
            "op": self.current_op
        })

        self.update_preview()

    # =========================
    # PREVIEW
    # =========================
    def update_preview(self):

        if not self.conditions:
            self.preview.setText("")
            return

        text = "IF "

        for c in self.conditions:

            if c["type"] == "op":
                text += f" {c['op']} "
            else:
                text += f"({c['variable']} IS {c['term']}) "

        text += f"THEN ({self.var_then.currentText()} IS {self.term_then.currentText()})"

        self.preview.setText(text)

    # =========================
    # SAVE RULE
    # =========================
    def save_rule(self):

        if not self.conditions:
            return

        conclusion = {
            "variable": self.var_then.currentText(),
            "term": self.term_then.currentText()
        }

        # нормализуем IF часть
        cond = []
        op = "AND"

        for c in self.conditions:
            if c["type"] == "op":
                op = c["op"]
            else:
                cond.append({
                    "variable": c["variable"],
                    "term": c["term"],
                    "op": op
                })

        self.rule_repo.add_rule(cond, conclusion)

        QMessageBox.information(self, "OK", "Правило сохранено")

        self.conditions = []
        self.preview.clear()