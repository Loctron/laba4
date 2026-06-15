from PyQt5.QtWidgets import QGraphicsEllipseItem, QGraphicsItem
from PyQt5.QtCore import Qt


class DraggablePoint(QGraphicsEllipseItem):

    def __init__(self, x, y, radius=8, parent=None):

        super().__init__(
            x - radius,
            y - radius,
            radius * 2,
            radius * 2,
            parent
        )

        self.radius = radius
        self.owner = None

        self.setFlag(Qt.ItemIsMovable, True) # pyright: ignore[reportAttributeAccessIssue]
        self.setFlag(Qt.ItemIsSelectable, True) # pyright: ignore[reportAttributeAccessIssue]
        self.setFlag(Qt.ItemSendsGeometryChanges, True) # pyright: ignore[reportAttributeAccessIssue]

    def itemChange(self, change, value):

        if change == QGraphicsItem.ItemPositionHasChanged: # pyright: ignore[reportAttributeAccessIssue]
            if self.owner:
                self.owner.update_path()

        return super().itemChange(change, value)