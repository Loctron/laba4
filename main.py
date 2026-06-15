import sys

from PyQt5.QtWidgets import QApplication

from database.init_db import init_db
from ui.main_window import MainWindow


if __name__ == "__main__":

    init_db()

    app = QApplication(sys.argv)

    w = MainWindow()
    w.show()

    sys.exit(app.exec_())