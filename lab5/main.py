from PyQt6 import QtCore, QtGui, uic
import sys
from alg import *
import copy


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("des.ui", self)
        self.points = []
        self.figures = []
        self.colors = [Qt.GlobalColor.black, Qt.GlobalColor.yellow, Qt.GlobalColor.blue, Qt.GlobalColor.red, Qt.GlobalColor.green]
        self.background_color = Qt.GlobalColor.white
        self.lines_color = Qt.GlobalColor.black
        self.canvas_width = 600
        self.canvas_height = 600
        self.delay = 0.007
        self.canvas_clear()
        self.connect_buttons()

    def get_color(self):
        return self.colors[self.combo_color.currentIndex()]

    def get_delay(self):
        return self.delay if self.combo_mode.currentIndex() != 0 else 0

    def connect_buttons(self):
        self.button_add_point.clicked.connect(
            lambda: self.add_point(self.spinbox_input_x.value(), self.spinbox_input_y.value()))
        self.button_compute.clicked.connect(self.compute)
        self.button_clear.clicked.connect(self.clear_all)
        self.button_lock.clicked.connect(lambda: self.close_figure())

    def update_data(self):
        self.points = list()
        for row in range(1, self.table_points.rowCount()):
            (x, y) = int(self.table_points.item(row, 0).text()), int(self.table_points.item(row, 1).text())
            self.points.append([x, y])

    def add_point(self, x, y):
        self.points.append([x, y])
        if len(self.points) > 1:
            self.draw_line(self.points[-1], self.points[-2], self.lines_color)

        points_count = sum([len(i) for i in self.figures]) + len(self.points)
        self.table_points.setRowCount(points_count + 1)
        self.table_points.setItem(points_count, 0, QTableWidgetItem(f"{x:.5g}"))
        self.table_points.setItem(points_count, 1, QTableWidgetItem(f"{y:.5g}"))
        self.draw_point(x, y)

    @QtCore.pyqtSlot()
    def removeClicked(self):
        button = self.sender()
        if button:
            row = self.table_points.indexAt(button.pos()).row()
            self.points.pop(row - 1)
            self.table_points.removeRow(row)

    def compute(self):
        if len(self.points) > 0 or (len(self.figures) == 0 and len(self.points) == 0):
            self.create_message("Ошибка", "Есть незамкнутые фигуры")
            return
        edges = []
        for figure in self.figures:
            for i in range(len(figure)):
                x_max = figure[i][0] if figure[i - 1][1] < figure[i][1] else figure[i - 1][0]
                x_min = figure[i][0] + figure[i - 1][0] - x_max
                edge = [max(figure[i - 1][1], figure[i][1]), x_max, abs(figure[i - 1][1] - figure[i][1])]
                if edge[-1] <= 1e-8:
                    continue
                edge.append((x_min - x_max) / edge[-1])
                edges.append(edge)
        edges.sort(key=lambda x: x[0], reverse=True)
        min_y = edges[0][0]
        for figure in self.figures:
            for point in figure:
                min_y = min(min_y, point[1])
        if self.get_delay() != 0:
            draw_fill(self.label_canvas, copy.deepcopy(edges), min_y, self.get_color(), self.get_delay())
        start = time.perf_counter()
        draw_fill(self.label_canvas, edges, min_y, self.get_color(), 0)
        compute_time = time.perf_counter() - start
        self.line_output.setText(f"{compute_time:.5g} сек.")

    def close_figure(self):
        if len(self.points) < 3:
            self.create_message("Ошибка", "Недостаточно отрезков, необходимо минимум 2")
            return
        self.add_point(*self.points[0])
        self.figures.append(copy.copy(self.points))
        self.points.clear()

    def mousePressEvent(self, event, **kwargs):
        if event.button() == Qt.MouseButton.LeftButton:
            x, y = event.position().x(), event.position().y()
            if 0 <= x - self.label_canvas.x() <= self.label_canvas.width() and \
                    0 <= y - self.label_canvas.y() <= self.label_canvas.height():
                self.add_point(x - self.label_canvas.x(), y - self.label_canvas.y())

    def draw_point(self, x, y, color='#51007e', label=''):
        canvas = self.label_canvas.pixmap()
        painter = QtGui.QPainter(canvas)
        pen = QtGui.QPen()
        pen.setWidth(3)
        pen.setColor(QtGui.QColor(color))
        painter.setPen(pen)
        painter.drawText(QRectF(x - 10, y - 20, 100, 100), label)
        painter.drawPoint(QPointF(x, y))
        painter.end()
        self.label_canvas.setPixmap(canvas)

    def draw_line(self, p1, p2, color='#D2042D'):
        canvas = self.label_canvas.pixmap()
        painter = QPainter(canvas)
        pen = QPen()
        pen.setWidth(1)
        pen.setColor(QColor(color))
        painter.setPen(pen)
        painter.drawLine(QPointF(*p1), QPointF(*p2))
        painter.end()
        self.label_canvas.setPixmap(canvas)

    def canvas_clear(self):
        canvas = QPixmap(self.canvas_width, self.canvas_height)
        canvas.fill(Qt.GlobalColor.white)
        self.label_canvas.setPixmap(canvas)

    def clear_all(self):
        self.points.clear()
        self.figures.clear()
        self.table_points.setRowCount(1)
        self.canvas_clear()

    def create_message(self, title, text):
        msgBox = QMessageBox()
        msgBox.setText(text)
        msgBox.setWindowTitle(title)
        msgBox.exec()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    app.exec()