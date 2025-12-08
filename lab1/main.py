import sys
from PyQt5 import QtWidgets, uic, QtCore, QtGui
from PyQt5.QtCore import Qt
from circle_finder import *


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("geometry.ui", self)
        canvas = QtGui.QPixmap(550, 550)
        canvas.fill(Qt.white)
        self.picture.setPixmap(canvas)
        self.set_valid()
        self.points = []
        self.trian = []
        self.add_button.clicked.connect(self.add)
        self.input_tr_button.clicked.connect(self.input_tr)
        self.delete_button.clicked.connect(self.delete)
        self.get_result_button.clicked.connect(self.get_result)
        self.clear_all_button.clicked.connect(self.clear_all)
        self.clear_tr_button.clicked.connect(self.clear_tr)
        self.get_x.setPlaceholderText("Введите координату х")
        self.get_x_tr.setPlaceholderText("Введите координату х")
        self.get_y.setPlaceholderText("Введите координату y")
        self.get_y_tr.setPlaceholderText("Введите координату y")
        #self.clear_res_button.clicked.connect(self.clear_res)
        self.edit_table_button.clicked.connect(self.edit_table)

    def set_valid(self):
        reg_ex = QtCore.QRegExp("[-]?[0-9]+[.]?[0-9]+")
        input_validator = QtGui.QRegExpValidator(reg_ex, self.get_x)
        self.get_x.setValidator(input_validator)
        self.get_y.setValidator(input_validator)
        self.get_x_tr.setValidator(input_validator)
        self.get_y_tr.setValidator(input_validator)

    def input_tr(self):
        x = self.get_x_tr.displayText()
        y = self.get_y_tr.displayText()
        if x == '' or y == '':
            error = QtWidgets.QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText(f"Введены не все координаты")
            error.exec()
        else:
            if len(self.trian) < 3:
                self.trian.append([float(x), float(y)])
            else:
                self.trian = [[float(x), float(y)]]
            try:
                if len(self.trian) == 1:
                    self.tr_label.setText(f"({self.trian[0][0]:.6g}, {self.trian[0][1]:.6g}), ...")
                elif len(self.trian) == 2:
                    self.tr_label.setText(f"({self.trian[0][0]:.6g}, {self.trian[0][1]:.6g}),\n"
                                          f"({self.trian[1][0]:.6g}, {self.trian[1][1]:.6g}), ...")
                else:
                    self.tr_label.setText(f"({self.trian[0][0]:.6g}, {self.trian[0][1]:.6g}),\n"
                                         f"({self.trian[1][0]:.6g}, {self.trian[1][1]:.6g}),\n({self.trian[2][0]:.6g}, {self.trian[2][1]:.6g})")
            except Exception as e:
                print(e)
        self.clear_res()
        self.get_x_tr.setText('')
        self.get_y_tr.setText("")

    def add(self):
        x = self.get_x.displayText()
        y = self.get_y.displayText()
        if x == '' or y == '':
            error = QtWidgets.QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText(f"Введены не все координаты")
            error.exec()
        else:
            self.points.append([float(x), float(y)])
            self.show_table()
            self.clear_res()
        self.get_x.setText('')
        self.get_y.setText("")

    def show_table(self):
        self.table.setRowCount(len(self.points))
        for i in range(len(self.points)):
            self.table.setItem(i, 0, QtWidgets.QTableWidgetItem(f"{i + 1}"))
            self.table.setItem(i, 1, QtWidgets.QTableWidgetItem(f"{self.points[i][0]:.6g}"))
            self.table.setItem(i, 2, QtWidgets.QTableWidgetItem(f"{self.points[i][1]:.6g}"))

    def draw_picture(self):
        try:
            canvas = QtGui.QPixmap(550, 550)
            canvas.fill(Qt.white)
            self.picture.setPixmap(canvas)
            painter = QtGui.QPainter(self.picture.pixmap())
            pen = QtGui.QPen()
            pen.setWidth(7)
            painter.setPen(pen)
            for i in self.points:
                painter.drawPoint(int(i[0]), int(i[1]))
            self.picture.update()
        except Exception as e:
            error = QtWidgets.QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText(f"{e}")
            error.exec()

    def delete(self):
        if len(self.points) != 0:
            rows = list(set([i.row() for i in self.table.selectedItems()]))
            ids = [self.table.item(i, 0).text() for i in rows]
            if len(ids) != 0:
                valid = QtWidgets.QMessageBox.question(self, '',
                                                       "Действительно удалить элемент с id " +
                                                       ",".join(ids), QtWidgets.QMessageBox.Yes, QtWidgets.QMessageBox.No)
                if valid == QtWidgets.QMessageBox.Yes:
                    for i in range(len(ids)):
                        self.points.pop(int(ids[i]) - 1 - i)
        self.show_table()
        self.clear_res()

    def get_result(self):
        if len(self.trian) < 3:
            error = QtWidgets.QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText(f"Треугольник не задан")
            error.exec()
            return
        if len(self.points) >= 3:
            res = max_circle(self.points, self.trian)
            if len(res) == 1:
                error = QtWidgets.QMessageBox()
                error.setWindowTitle("Ошибка")
                error.setText(f"Подходящих окружностей нет")
                error.exec()
            else:
                try:
                    self.draw_answer(self.trian, res[0][0], res[0][1], res[2], res[3])
                    self.result_c_label.setText(f"  [{res[0][0][0]:.4g}, {res[0][0][1]:.4g}]")
                    self.result_r_label.setText(f"{res[0][1]:.4g}")
                    self.result_a_label.setText(f"  {res[1]:.6g}")
                    self.result_p_label.setText(f"{res[3][0][0]}: [{res[3][0][1][0]:.4g}, {res[3][0][1][1]:.4g}]\n"
                                                f"{res[3][1][0]}: [{res[3][1][1][0]:.4g}, {res[3][1][1][1]:.4g}]\n"
                                                f"{res[3][2][0]}: [{res[3][2][1][0]:.4g}, {res[3][2][1][1]:.4g}]")
                except Exception as e:
                    print(e)
        else:
            error = QtWidgets.QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText(f"Недостаточно точек")
            error.exec()

    def scale_point(self, p1, xmin, ymax, k, border):
        xk = int(border / 2 + (p1[0] - xmin) * k)
        yk = int((ymax - p1[1]) * k + border / 2)
        return [xk, yk]

    def draw_answer(self, trian, center, radius, tangent, points):
        border = 100
        limit_x_points = [trian[0][0], trian[1][0], trian[2][0], center[0] + radius, center[0] - radius]
        limit_y_points = [trian[0][1], trian[1][1], trian[2][1], center[1] + radius, center[1] - radius]
        kx = (self.picture.width() - border) / (max(limit_x_points) - min(limit_x_points))
        ky = (self.picture.height() - border) / (max(limit_y_points) - min(limit_y_points))
        k = min(ky, kx)
        canvas = QtGui.QPixmap(550, 550)
        canvas.fill(Qt.white)
        self.picture.setPixmap(canvas)
        painter = QtGui.QPainter(self.picture.pixmap())
        font = QtGui.QFont()
        font.setFamily('Times')
        font.setPointSize(8)
        font.setBold(True)
        painter.setFont(font)
        pen = QtGui.QPen()
        brush = QtGui.QBrush()
        pen.setWidth(7)
        painter.setPen(pen)
        painter.drawPoints(QtCore.QPoint(*self.scale_point(points[0][1], min(limit_x_points), max(limit_y_points), k, border)),
                           QtCore.QPoint(*self.scale_point(points[1][1], min(limit_x_points), max(limit_y_points), k, border)),
                           QtCore.QPoint(*self.scale_point(points[2][1], min(limit_x_points), max(limit_y_points), k, border)))
        pen.setWidth(3)
        painter.setPen(pen)
        pen.setColor(QtGui.QColor('#FF1493'))
        brush.setColor(QtGui.QColor('#FF1493'))
        brush.setStyle(Qt.BDiagPattern)
        painter.setBrush(brush)
        painter.setPen(pen)
        #p = QtGui.QPolygonF()
        trian_center = trian_c(trian[0], trian[1], trian[2])
        #p.append(QtCore.QPointF(*self.scale_point(tangent[0], min(limit_x_points), max(limit_y_points), k, border)))
        #p.append(QtCore.QPointF(*self.scale_point(trian_center, min(limit_x_points), max(limit_y_points), k, border)))
        #p.append(QtCore.QPointF(*self.scale_point(center, min(limit_x_points), max(limit_y_points), k, border)))
        painter.drawPolygon(
            QtCore.QPoint(*self.scale_point(tangent[0], min(limit_x_points), max(limit_y_points), k, border)),
            QtCore.QPoint(*self.scale_point(trian_center, min(limit_x_points), max(limit_y_points), k, border)),
            QtCore.QPoint(*self.scale_point(center, min(limit_x_points), max(limit_y_points), k, border)))
        #painter.drawPolyline(p)
        painter.setBrush(Qt.NoBrush)
        pen.setColor(QtGui.QColor('#0000CD'))
        painter.setPen(pen)
        painter.drawEllipse(*self.scale_point([center[0] - radius, center[1] + radius], min(limit_x_points), max(limit_y_points), k, border),
                            int(2 * k * radius), int(2 * k * radius))
        pen.setColor(QtGui.QColor('#FF00FF'))
        painter.setPen(pen)
        painter.drawLine(*self.scale_point(tangent[0], min(limit_x_points), max(limit_y_points), k, border),
                         *self.scale_point(tangent[1], min(limit_x_points), max(limit_y_points), k, border))
        pen.setColor(QtGui.QColor('#000000'))
        painter.setPen(pen)
        painter.drawLine(*self.scale_point(trian[0], min(limit_x_points), max(limit_y_points), k, border),
                         *self.scale_point(trian[1], min(limit_x_points), max(limit_y_points), k, border))
        painter.drawLine(*self.scale_point(trian[1], min(limit_x_points), max(limit_y_points), k, border),
                         *self.scale_point(trian[2], min(limit_x_points), max(limit_y_points), k, border))
        painter.drawLine(*self.scale_point(trian[2], min(limit_x_points), max(limit_y_points), k, border),
                         *self.scale_point(trian[0], min(limit_x_points), max(limit_y_points), k, border))
        painter.drawText(
            self.scale_point(points[0][1], min(limit_x_points), max(limit_y_points), k, border)[0] - int(border / 2),
            self.scale_point(points[0][1], min(limit_x_points), max(limit_y_points), k, border)[1] - 5,
            f"{points[0][0]}: [{points[0][1][0]:.4g}, {points[0][1][1]:.4g}]")
        painter.drawText(
            self.scale_point(points[1][1], min(limit_x_points), max(limit_y_points), k, border)[0] - int(border / 2),
            self.scale_point(points[1][1], min(limit_x_points), max(limit_y_points), k, border)[1] - 5,
            f"{points[1][0]}: [{points[1][1][0]:.4g}, {points[1][1][1]:.4g}]")
        painter.drawText(
            self.scale_point(points[2][1], min(limit_x_points), max(limit_y_points), k, border)[0] - int(border / 2),
            self.scale_point(points[2][1], min(limit_x_points), max(limit_y_points), k, border)[1] - 5,
            f"{points[2][0]}: [{points[2][1][0]:.4g}, {points[2][1][1]:.4g}]")
        painter.end()
        self.picture.update()

    def clear_all(self):
        self.points = []
        self.clear_res()
        self.draw_picture()
        self.show_table()

    def clear_res(self):
        self.result_c_label.setText('')
        self.result_p_label.setText('')
        self.result_a_label.setText('')
        self.result_r_label.setText('')
        canvas = QtGui.QPixmap(550, 550)
        canvas.fill(Qt.white)
        self.picture.setPixmap(canvas)

    def clear_tr(self):
        self.trian = []
        self.tr_label.setText("Не задан")
        self.clear_res()

    def edit_table(self):
        self.points = []
        for i in range(self.table.rowCount()):
            self.points.append([float(self.table.item(i, 1).text()), float(self.table.item(i, 2).text())])
        self.show_table()
        self.draw_picture()
        self.clear_res()

    #def mousePressEvent(self, event):
     #   pos = event.pos()
      #  if self.picture.x() <= pos.x() <= self.picture.x() + self.picture.width() and \
       #         self.picture.y() <= pos.y() <= self.picture.y() + self.picture.height():
        #    self.points.append([pos.x() - self.picture.x(), pos.y() - self.picture.y()])
         #   self.show_table()
          #  self.draw_picture()
           # self.clear_res()


try:
    app = QtWidgets.QApplication(sys.argv)
    pr = MainWindow()
    pr.show()
    sys.exit(app.exec_())
except Exception as exc:
    print(exc)