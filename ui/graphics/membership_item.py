from PyQt5.QtWidgets import QGraphicsPathItem

from PyQt5.QtGui import (
    QPainterPath,
    QPen
)

from PyQt5.QtCore import Qt

from ui.graphics.draggable_point import (
    DraggablePoint
)


class MembershipFunctionItem(
    QGraphicsPathItem
):

    def __init__(
            self,
            scene,
            points=None
    ):
        super().__init__()

        self.scene_ref = scene

        self.points = []

        self.setPen(
            QPen(
                Qt.GlobalColor.blue,
                2
            )
        )

        scene.addItem(self)

        if points is None:

            points = [
                (50, 250),
                (150, 50),
                (250, 250)
            ]

        for x, y in points:

            p = DraggablePoint(x, y)

            setattr(p, "owner", self)

            self.points.append(p)

            scene.addItem(p)

        self.update_path()

    def update_path(self):

        if not self.points:
            return

        path = QPainterPath()

        first = self.points[0]

        path.moveTo(
            first.scenePos().x(),
            first.scenePos().y()
        )

        for point in self.points[1:]:

            path.lineTo(
                point.scenePos().x(),
                point.scenePos().y()
            )

        self.setPath(path)