from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton,
    QListWidget, QTableWidget, QTableWidgetItem,
    QListWidgetItem, QMessageBox, QSplitter
)
from PyQt5.QtCore import Qt


class VariableEditor(QWidget):

    def __init__(self, variable_repository, term_repository):
        super().__init__()

        self.var_repo = variable_repository
        self.term_repo = term_repository

        self.current_variable_id = None

        self.build_ui()
        self.load_variables()

    # =========================
    # UI
    # =========================
    def build_ui(self):

        root = QHBoxLayout(self)

        splitter = QSplitter(Qt.Orientation.Horizontal)
        root.addWidget(splitter)

        # LEFT PANEL
        left = QWidget()
        left_layout = QVBoxLayout(left)

        left_layout.addWidget(QLabel("Имя переменной"))

        self.name_edit = QLineEdit()
        left_layout.addWidget(self.name_edit)

        self.variable_list = QListWidget()
        self.variable_list.itemClicked.connect(self.variable_selected)
        left_layout.addWidget(self.variable_list)

        btn_add = QPushButton("Добавить")
        btn_delete = QPushButton("Удалить")
        btn_save = QPushButton("Сохранить")

        btn_add.clicked.connect(self.add_variable)
        btn_delete.clicked.connect(self.delete_variable)
        btn_save.clicked.connect(self.save_variable)

        left_layout.addWidget(btn_add)
        left_layout.addWidget(btn_delete)
        left_layout.addWidget(btn_save)

        splitter.addWidget(left)

        # RIGHT PANEL
        right = QWidget()
        right_layout = QVBoxLayout(right)

        right_layout.addWidget(QLabel("Терм-множество (p1–p4)"))

        self.table = QTableWidget()
        self.table.setColumnCount(5)

        self.table.setHorizontalHeaderLabels([
            "p1", "p2", "p3", "p4", "Название"
        ])

        self.table.setRowCount(5)

        right_layout.addWidget(self.table)

        splitter.addWidget(right)
        splitter.setSizes([300, 800])

    # =========================
    # LOAD VARIABLES
    # =========================
    def load_variables(self):

        self.variable_list.clear()

        for v in self.var_repo.get_all():
            item = QListWidgetItem(v["name"])
            item.setData(Qt.ItemDataRole.UserRole, v["id"])
            self.variable_list.addItem(item)

    # =========================
    # SELECT VARIABLE
    # =========================
    def variable_selected(self, item):

        vid = item.data(Qt.ItemDataRole.UserRole)
        self.current_variable_id = vid

        v = self.var_repo.get_by_id(vid)
        if not v:
            return

        self.name_edit.setText(v["name"])
        self.load_terms(vid)

    # =========================
    # LOAD TERMS
    # =========================
    def load_terms(self, variable_id):

        terms = self.term_repo.get_by_variable(variable_id)

        self.table.setRowCount(len(terms))
        self.table.clearContents()

        for r, t in enumerate(terms):

            self.table.setItem(r, 0, QTableWidgetItem(str(t["p1"])))
            self.table.setItem(r, 1, QTableWidgetItem(str(t["p2"])))
            self.table.setItem(r, 2, QTableWidgetItem(str(t["p3"])))
            self.table.setItem(r, 3, QTableWidgetItem(str(t["p4"])))
            self.table.setItem(r, 4, QTableWidgetItem(t["name"]))

    # =========================
    # ADD VARIABLE
    # =========================
    def add_variable(self):

        name = self.name_edit.text().strip()
        if not name:
            return

        vid = self.var_repo.add_variable(name)

        # стандартные термы 
        self.term_repo.add_term(vid, "ОЧЕНЬ НИЗКАЯ", "trapezoidal", 0, 0, 20, 35)
        self.term_repo.add_term(vid, "НИЗКАЯ", "trapezoidal", 20, 35, 45, 60)
        self.term_repo.add_term(vid, "СРЕДНЯЯ", "trapezoidal", 40, 50, 60, 70)
        self.term_repo.add_term(vid, "ВЫСОКАЯ", "trapezoidal", 60, 75, 85, 90)
        self.term_repo.add_term(vid, "ОЧЕНЬ ВЫСОКАЯ", "trapezoidal", 80, 90, 100, 100)

        self.load_variables()

    # =========================
    # SAVE VARIABLE
    # =========================
    def save_variable(self):

        if self.current_variable_id is None:
            return

        name = self.name_edit.text().strip()
        if not name:
            return

        v = self.var_repo.get_by_id(self.current_variable_id)

        self.var_repo.update_variable(
            self.current_variable_id,
            name,
            v["variable_type"],
            v["min_value"],
            v["max_value"]
        )

        QMessageBox.information(self, "OK", "Saved")

    # =========================
    # DELETE VARIABLE
    # =========================
    def delete_variable(self):

        if self.current_variable_id is None:
            return

        for t in self.term_repo.get_by_variable(self.current_variable_id):
            self.term_repo.delete_term(t["id"])

        self.var_repo.delete_variable(self.current_variable_id)

        self.current_variable_id = None
        self.name_edit.clear()
        self.table.clearContents()

        self.load_variables()