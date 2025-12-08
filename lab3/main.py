import sys
from PyQt5 import QtWidgets, uic, QtGui
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from algs import *
from math import *
import matplotlib.pyplot as plt
import matplotlib
from time import perf_counter_ns


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("lab3.ui", self)
        self.clear_button.clicked.connect(self.clear_picture)
        self.draw_line_button.clicked.connect(self.get_line)
        self.draw_spect_button.clicked.connect(self.draw_spectrum)
        self.time_button.clicked.connect(self.time_analyzer)
        self.step_button.clicked.connect(self.steps_analyzer)
        self.colors = [[0, 0, 0], [255, 255, 255], [255, 0, 0], [0, 255, 0], [255, 255, 0], [0, 0, 255]]
        self.algs = [dda, bresenham, bresenham_int, bresenham_without_grad, vu]
        self.clear_picture()
        self.set_valid()

    def clear_picture(self):
        canvas = QtGui.QPixmap(780, 780)
        canvas.fill(Qt.white)
        self.picture.setPixmap(canvas)

    def set_valid(self):
        reg_ex = QRegExp("[-]?[0-9]+[.]?[0-9]+")
        input_validator = QtGui.QRegExpValidator(reg_ex, self.input_len)
        self.input_len.setValidator(input_validator)
        self.input_angle.setValidator(input_validator)
        self.input_x1.setValidator(input_validator)
        self.input_x2.setValidator(input_validator)
        self.input_y1.setValidator(input_validator)
        self.input_y2.setValidator(input_validator)

    def draw_points(self, points, color):
        canvas = self.picture.pixmap()
        self.picture.setPixmap(canvas)
        painter = QtGui.QPainter(self.picture.pixmap())
        pen = QtGui.QPen()
        if self.alg_box.currentIndex() <= 3:
            pen.setColor(QColor(*color))
            painter.setPen(pen)
            for i in points:
                painter.drawPoint(int(i[0]), int(i[1]))
        else:
            for i in points:
                pen.setColor(QColor(*color, round(i[2] * 255)))
                painter.setPen(pen)
                painter.drawPoint(int(i[0]), int(i[1]))
        painter.end()
        self.picture.update()

    def get_line(self):
        x1 = self.input_x1.displayText()
        x2 = self.input_x2.displayText()
        y1 = self.input_y1.displayText()
        y2 = self.input_y2.displayText()
        if x1 == '' or x2 == '' or y1 == '' or y2 == '':
            error = QtWidgets.QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText(f"Введены не все координаты")
            error.exec()
        else:
            self.draw_line(int(x1), int(y1), int(x2), int(y2))

    def draw_line(self, x1, y1, x2, y2):
        color = self.colors[self.color_box.currentIndex()]
        if self.alg_box.currentIndex() == 0:
            canvas = self.picture.pixmap()
            self.picture.setPixmap(canvas)
            painter = QPainter(self.picture.pixmap())
            pen = QPen()
            pen.setColor(QColor(*color))
            painter.setPen(pen)
            painter.drawLine(int(x1), int(y1), int(x2), int(y2))
            painter.end()
            #self.picture.update()
            return
        line, steps = self.algs[self.alg_box.currentIndex() - 1](x1, y1, x2, y2)
        self.draw_points(line, color)

    def draw_spectrum(self):
        try:
            len = self.input_len.displayText()
            angle = self.input_angle.displayText()
            if len == '' or angle == '':
                error = QtWidgets.QMessageBox()
                error.setWindowTitle("Ошибка")
                error.setText(f"Введены не все координаты")
                error.exec()
                return
            len = float(len)
            angle = float(angle)
            if len < 0:
                error = QtWidgets.QMessageBox()
                error.setWindowTitle("Ошибка")
                error.setText(f"Длина должна быть больше нуля")
                error.exec()
                return
            count = 0
            p1 = [390, 390]
            p2 = [390 + len, 390]
            while count < 360:
                count += angle
                self.draw_line(p1[0], p1[1], p2[0], p2[1])
                x = p2[0]
                y = p2[1]
                p2[0] = p1[0] + (x - p1[0]) * cos(radians(angle)) + (y - p1[1]) * sin(radians(angle))
                p2[1] = p1[1] + (y - p1[1]) * cos(radians(angle)) - (x - p1[0]) * sin(radians(angle))
            # self.draw_line(p1[0], p1[1], p2[0], p2[1])
        except Exception as e:
            print(e)

    def time_analyzer(self):
        try:
            len = self.input_len.displayText()
            angle = 0.9
            if len == '':
                error = QtWidgets.QMessageBox()
                error.setWindowTitle("Ошибка")
                error.setText(f"Не введена длина отрезка")
                error.exec()
                return
            len = float(len)
            if len < 0:
                error = QtWidgets.QMessageBox()
                error.setWindowTitle("Ошибка")
                error.setText(f"Длина должна быть больше нуля")
                error.exec()
                return
            time_mes = []
            mes_count = 100
            for i in range(5):
                t = 0
                count = 0
                p1 = [390, 390]
                p2 = [390 + len, 390]
                while count < 360:
                    count += angle
                    for j in range(mes_count):
                        start = perf_counter_ns()
                        self.algs[i](p1[0], p1[1], p2[0], p2[1])
                        end = perf_counter_ns()
                        t += end - start
                        if count == 120 and j == 54:
                            print(self.algs[i], end - start)
                    x = p2[0]
                    y = p2[1]
                    p2[0] = p1[0] + (x - p1[0]) * cos(radians(angle)) + (y - p1[1]) * sin(radians(angle))
                    p2[1] = p1[1] + (y - p1[1]) * cos(radians(angle)) - (x - p1[0]) * sin(radians(angle))
                time_mes.append(t / (mes_count * (360 / angle)))
        except Exception as e:
            print(e)
            return
        labels = ["ЦДА", "Брезенхэм", "Брезенхэм (int)", "Брезенхэм (с устр ступ)", "Ву"]
        font = {'weight': 'bold',
                'size': 18}
        matplotlib.rc('font', **font)
        plt.figure(figsize=(20, 10))
        plt.bar(labels, time_mes)
        plt.ylabel(f"Среднее время (нс) для спектра отрезков длиной {len}")
        plt.show()

    def steps_analyzer(self):
        try:
            len = self.input_len.displayText()
            angle = 1
            if len == '':
                error = QtWidgets.QMessageBox()
                error.setWindowTitle("Ошибка")
                error.setText(f"Не введена длина отрезка")
                error.exec()
                return
            len = float(len)
            if len < 0:
                error = QtWidgets.QMessageBox()
                error.setWindowTitle("Ошибка")
                error.setText(f"Длина должна быть больше нуля")
                error.exec()
                return
        except Exception as e:
            print(e)
            return
        steps_mes = []
        for i in range(5):
            t = 0
            count = 0
            p1 = [390, 390]
            p2 = [390 + len, 390]
            steps_for_angle = []
            angles = []
            while count <= 90:
                angles.append(count)
                count += angle
                res, steps = self.algs[i](p1[0], p1[1], p2[0], p2[1])
                steps_for_angle.append(steps)
                x = p2[0]
                y = p2[1]
                p2[0] = p1[0] + (x - p1[0]) * cos(radians(angle)) + (y - p1[1]) * sin(radians(angle))
                p2[1] = p1[1] + (y - p1[1]) * cos(radians(angle)) - (x - p1[0]) * sin(radians(angle))
            steps_mes.append(steps_for_angle)
        plt.plot(angles, steps_mes[0], color='b', label='ЦДА')
        plt.plot(angles, steps_mes[1], color='g', label='Брезенхэм')
        plt.plot(angles, steps_mes[2], color='r', label='Брезенхэм (int)')
        plt.plot(angles, steps_mes[3], color='y', label='Брезенхэм (с устр ступ)')
        plt.plot(angles, steps_mes[4], color='m', label='Ву')
        plt.legend()
        plt.xlabel(f"Угол наклона отрезка длиной {len}")
        plt.ylabel("Количество ступенек")
        plt.show()



app = QtWidgets.QApplication(sys.argv)
pr = MainWindow()
pr.show()
sys.exit(app.exec_())
