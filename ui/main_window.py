from PyQt5.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QTabWidget
)

from repositories.variable_repository import VariableRepository
from repositories.term_repository import TermRepository
from repositories.rule_repository import RuleRepository

from fuzzy.controller import FuzzyController

from ui.variable_editor import VariableEditor
from ui.rule_editor import RuleEditor
from ui.regulator_window import RegulatorWindow


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Нечеткий регулятор")
        self.resize(1200, 800)

        self.var_repo = VariableRepository()
        self.term_repo = TermRepository()
        self.rule_repo = RuleRepository()

        self.controller = FuzzyController(
            self.var_repo,
            self.term_repo,
            self.rule_repo
        )

        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout(central)

        self.tabs = QTabWidget()
        layout.addWidget(self.tabs)

        # 1. переменные
        self.variable_editor = VariableEditor(
            self.var_repo,
            self.term_repo
        )
        self.tabs.addTab(self.variable_editor, "Переменные")

        # 2. правила
        self.rule_editor = RuleEditor(
            self.var_repo,
            self.term_repo,
            self.rule_repo
        )
        self.tabs.addTab(self.rule_editor, "Правила")

        # 3. решение
        self.regulator = RegulatorWindow(self.controller)
        self.tabs.addTab(self.regulator, "Решение")