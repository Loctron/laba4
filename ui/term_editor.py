from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QComboBox,
    QLineEdit,
    QPushButton,
    QListWidget,
    QLabel
)


class TermEditor(QWidget):

    def __init__(self, var_repo, term_repo):

        super().__init__()

        self.var_repo = var_repo
        self.term_repo = term_repo

        self.var_select = QComboBox()

        self.name = QLineEdit()
        self.a = QLineEdit()
        self.b = QLineEdit()
        self.c = QLineEdit()

        self.add_btn = QPushButton("Добавить")
        self.list = QListWidget()

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Переменная"))
        layout.addWidget(self.var_select)
        layout.addWidget(self.name)
        layout.addWidget(self.a)
        layout.addWidget(self.b)
        layout.addWidget(self.c)
        layout.addWidget(self.add_btn)
        layout.addWidget(self.list)

        self.setLayout(layout)

        self.add_btn.clicked.connect(self.add)

        self.load_vars()

    def load_vars(self):

        self.var_select.clear()

        for v in self.var_repo.get_all():
            self.var_select.addItem(v["name"], v["id"])

    def add(self):

        vid = self.var_select.currentData()

        if vid is None:
            return

        try:
            a = float(self.a.text())
            b = float(self.b.text())
            c = float(self.c.text())
        except ValueError:
            return

        self.term_repo.add_term(
            vid,
            self.name.text(),
            "triangular",
            a, b, c, None
        )

        self.load_terms()

    def load_terms(self):

        self.list.clear()

        vid = self.var_select.currentData()

        for t in self.term_repo.get_by_variable(vid):

            self.list.addItem(f"{t['name']} ({t['p1']},{t['p2']},{t['p3']})")