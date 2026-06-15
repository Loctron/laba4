from PyQt5.QtWidgets import (
    QGraphicsScene,
)

from PyQt5.QtGui import QPen, QColor

from ui.graphics.membership_item import (
    MembershipFunctionItem
)


class MembershipScene(QGraphicsScene):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setSceneRect(
            0,
            0,
            700,
            350
        )

        self.draw_axes()

        self.membership = (
            MembershipFunctionItem(self)
        )

    def draw_axes(self):

        axis_pen = QPen(
            QColor("black"),
            2
        )

        self.addLine(
            50,
            300,
            650,
            300,
            axis_pen
        )

        self.addLine(
            50,
            300,
            50,
            50,
            axis_pen
        )

        text = self.addText("μ")
        if text is not None:
            text.setPos(
                25,
                40
            )

        text = self.addText("0")
        if text is not None:
            text.setPos(
                40,
                305
            )

        text = self.addText("100")
        if text is not None:
            text.setPos(
                630,
                305
            )

        text = self.addText("1.0")
        if text is not None:
            text.setPos(
                15,
                45
            )

        for i in range(5):

            value = i * 25

            x = 50 + i * 150

            self.addLine(
                x,
                295,
                x,
                305,
                axis_pen
            )

            text = self.addText(
                str(value)
            )

            if text is not None:
                text.setPos(
                    x - 10,
                    305
                )