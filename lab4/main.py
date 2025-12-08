import sys
from PyQt5 import QtWidgets, uic
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from circle_algs import *
from ellipse_algs import *
import matplotlib.pyplot as plt
import matplotlib
from time import perf_counter_ns


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("lab4.ui", self)
        self.clear_button.clicked.connect(self.clear_picture)
        self.draw_fig_button.clicked.connect(self.draw_figure)
        #self.figure_box.currentIndexChanged.connect(self.change_interface)
        self.draw_spect_button.clicked.connect(self.draw_spectrum)
        self.time_button.clicked.connect(self.time_analyzer)
        self.colors = [[0, 0, 0], [255, 255, 255], [255, 0, 0], [0, 255, 0], [255, 255, 0], [0, 0, 255]]
        self.algs_circle = [canon_circle, param_circle, bresenham_circle, mid_point_circle]
        self.algs_ellipse = [canon_ellipse, param_ellipse, bresenham_ellipse, mid_point_ellipse]
        self.clear_picture()
        self.set_valid()

    def clear_picture(self):
        canvas = QPixmap(900, 900)
        canvas.fill(Qt.white)
        self.picture.setPixmap(canvas)

    def set_valid(self):
        reg_ex = QRegExp("[-]?[0-9]+[.]?[0-9]+")
        input_validator = QRegExpValidator(reg_ex, self.input_x)
        self.input_x.setValidator(input_validator)
        self.input_y.setValidator(input_validator)
        self.input_rx1.setValidator(input_validator)
        self.input_drx.setValidator(input_validator)
        self.input_ry1.setValidator(input_validator)
        self.input_ry2.setValidator(input_validator)
        self.input_ry.setValidator(input_validator)
        self.input_rx.setValidator(input_validator)

    def get_painter(self, color):
        canvas = self.picture.pixmap()
        self.picture.setPixmap(canvas)
        painter = QPainter(self.picture.pixmap())
        pen = QPen()
        pen.setColor(QColor(*color))
        painter.setPen(pen)
        return painter

    def draw_figure(self):
        try:
            if self.figure_box.currentIndex() == 0:
                x, y, r, color = self.get_param_circle()
                if self.alg_box.currentIndex() == 0:
                    self.lib_draw_circle(x, y, r, color)
                else:
                    self.draw_circle(x, y, r, color)
            else:
                x, y, rx, ry, color = self.get_param_ellipse()
                if self.alg_box.currentIndex() == 0:
                    self.lib_draw_ellipse(x, y, rx, ry, color)
                else:
                    self.draw_ellipse(x, y, rx, ry, color)
        except Exception as e:
            print(e)

    def get_param_circle(self):
        r = self.input_rx.displayText()
        x = self.input_x.displayText()
        y = self.input_y.displayText()
        color = self.colors[self.color_box.currentIndex()]
        if r == '' or x == '' or y == '':
            error = QtWidgets.QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText(f"Введены не все координаты")
            error.exec()
            return 0
        return float(x), float(y), float(r), color

    def get_param_ellipse(self):
        rx = self.input_rx.displayText()
        ry = self.input_ry.displayText()
        x = self.input_x.displayText()
        y = self.input_y.displayText()
        color = self.colors[self.color_box.currentIndex()]
        if rx == '' or ry == '' or x == '' or y == '':
            error = QtWidgets.QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText(f"Введены не все координаты")
            error.exec()
            return 0
        return float(x), float(y), float(rx), float(ry), color

    def draw_circle(self, x, y, r, color):
        painter = self.get_painter(color)
        self.algs_circle[self.alg_box.currentIndex() - 1](x, y, r, painter)

    def draw_ellipse(self, x, y, rx, ry, color):
        painter = self.get_painter(color)
        self.algs_ellipse[self.alg_box.currentIndex() - 1](x, y, rx, ry, painter)

    def draw_spectrum(self):
        try:
            if self.figure_box.currentIndex() == 0:
                r1, drx, count, color = self.get_param_spect_circle()
                self.draw_circle_spect(r1, drx, count, color)
            else:
                rx1, drx, ry1, count, color = self.get_param_spect_ellipse()
                self.draw_ellipse_spect(rx1, drx, ry1, count, color)
        except Exception as e:
            print(e)

    def get_param_spect_circle(self):
        r1 = self.input_rx1.displayText()
        drx = self.input_drx.displayText()
        count = self.input_count.displayText()
        color = self.colors[self.color_box.currentIndex()]
        if r1 == '' or drx == '' or count == '':
            error = QtWidgets.QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText(f"Введены не все координаты")
            error.exec()
            return 0
        return float(r1), float(drx), int(count), color

    def draw_circle_spect(self, r1, drx, count, color):
        r = r1
        xc, yc = 450, 450
        for i in range(count):
            if self.alg_box.currentIndex() == 0:
                self.lib_draw_circle(xc, yc, r, color)
            else:
                self.draw_circle(xc, yc, r, color)
            r += drx
        print(r)

    def get_param_spect_ellipse(self):
        rx1 = self.input_rx1.displayText()
        drx = self.input_drx.displayText()
        ry1 = self.input_ry1.displayText()
        count = self.input_count.displayText()
        color = self.colors[self.color_box.currentIndex()]
        if rx1 == '' or drx == '' or ry1 == '' or count == '':
            error = QtWidgets.QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText(f"Введены не все координаты")
            error.exec()
            return 0
        dry = float(ry1) * float(drx) / float(rx1)
        self.input_ry2.setText(str(dry))
        return float(rx1), float(drx), float(ry1), int(count), color

    def draw_ellipse_spect(self, rx1, drx, ry1, count, color):
        dry = ry1 * drx / rx1
        rx, ry = rx1, ry1
        xc, yc = 450, 450
        for i in range(count):
            if self.alg_box.currentIndex() == 0:
                self.lib_draw_ellipse(xc, yc, rx, ry, color)
            else:
                self.draw_ellipse(xc, yc, rx, ry, color)
            rx += drx
            ry += dry

    def lib_draw_circle(self, x, y, r, color):
        canvas = self.picture.pixmap()
        self.picture.setPixmap(canvas)
        painter = QPainter(self.picture.pixmap())
        pen = QPen()
        pen.setColor(QColor(*color))
        painter.setPen(pen)
        painter.drawEllipse(int(x) - int(r), int(y) - int(r), int(r * 2), int(r * 2))
        painter.end()

    def lib_draw_ellipse(self, x, y, rx, ry, color):
        canvas = self.picture.pixmap()
        self.picture.setPixmap(canvas)
        painter = QPainter(self.picture.pixmap())
        pen = QPen()
        pen.setColor(QColor(*color))
        painter.setPen(pen)
        painter.drawEllipse(int(x) - int(rx), int(y) - int(ry), int(rx * 2), int(ry * 2))
        painter.end()

    def time_analyzer(self):
        try:
            mes_count = 100
            if self.figure_box.currentIndex() == 0:
                xlabel = "Радиус окружности"
                ylabel = f"Среднее время (мкс) для окружности"
                time_mes = []
                r1 = 100
                drx = 100
                count = 20
                for i in range(4):
                    time_for_r = []
                    rads = []
                    r = r1
                    xc, yc = 450, 450
                    for k in range(count):
                        rads.append(r)
                        t = 0
                        for j in range(mes_count):
                            start = perf_counter_ns()
                            painter = QPainter
                            self.algs_circle[i](xc, yc, r, painter, False)
                            end = perf_counter_ns()
                            t += end - start
                        time_for_r.append(t / (mes_count * 1000))
                        r += drx
                    time_mes.append(time_for_r)
            else:
                rx1 = 1
                ry1 = 2
                drx = 50
                dry = 100
                count = 20
                xlabel = "Полуось эллипса по оси Ох"
                ylabel = f"Среднее время (мкс) для эллипса"
                time_mes = []
                for i in range(4):
                    time_for_r = []
                    rads = []
                    rx, ry = rx1, ry1
                    xc, yc = 450, 450
                    for k in range(count):
                        rads.append(rx)
                        t = 0
                        for j in range(mes_count):
                            t -= perf_counter_ns()
                            painter = QPainter
                            self.algs_ellipse[i](xc, yc, rx, ry, painter, False)
                            t += perf_counter_ns()
                        time_for_r.append(t / (mes_count * 1000))
                        rx += drx
                        ry += dry
                    time_mes.append(time_for_r)
            plt.plot(rads, time_mes[0], color='b', label='Канон.')
            plt.plot(rads, time_mes[1], color='g', label='Парам.')
            plt.plot(rads, time_mes[2], color='r', label='Брезенхэм')
            plt.plot(rads, time_mes[3], color='y', label='Ср. точки')
            plt.legend()
            plt.xlabel(xlabel)
            plt.ylabel(ylabel)
            plt.show()
        except Exception as e:
            print(e)

    # def time_analyzer(self):
    #     if self.figure_box.currentIndex() == 0:
    #         try:
    #             r1, drx, count, color = self.get_param_spect_circle()
    #         except Exception as e:
    #             print(e)
    #             return
    #         r2 = r1 + drx * count
    #         ylabel = f"Среднее время (мкс) для спектра \nиз {count} окружностей с r: {r1} - {r2}"
    #         time_mes = []
    #         mes_count = 100
    #         for i in range(4):
    #             t = 0
    #             r = r1
    #             xc, yc = 450, 450
    #             for k in range(count):
    #                 for j in range(mes_count):
    #                     start = perf_counter_ns()
    #                     self.algs_circle[i](xc, yc, r)
    #                     end = perf_counter_ns()
    #                     t += end - start
    #                 r += drx
    #             t /= mes_count
    #             time_mes.append(t / 1000)
    #     else:
    #         rx1, drx, ry1, count, color = self.get_param_spect_ellipse()
    #         rx2 = rx1 + drx * count
    #         dry = ry1 * drx / rx1
    #         ry2 = ry1 + dry * count
    #         ylabel = f"Среднее время (мкс) для спектра из {count} эллипсов \nс rx:{rx1}-{rx2}, ry:{ry1}-{ry2}"
    #         time_mes = []
    #         mes_count = 100
    #         for i in range(4):
    #             t = 0
    #             for j in range(mes_count):
    #                 rx, ry = rx1, ry1
    #                 xc, yc = 450, 450
    #                 for k in range(count):
    #                     t -= perf_counter_ns()
    #                     self.algs_ellipse[i](xc, yc, rx, ry)
    #                     t += perf_counter_ns()
    #                     rx += drx
    #                     ry += dry
    #             t /= mes_count
    #             time_mes.append(t / 1000)
    #     labels = ["Каноническое", "Параметрическое", "Брезенхем", "Средняя точка"]
    #     font = {'weight': 'bold',
    #             'size': 18}
    #     matplotlib.rc('font', **font)
    #     plt.figure(figsize=(20, 10))
    #     plt.bar(labels, time_mes)
    #     plt.ylabel(ylabel)
    #     plt.show()


app = QtWidgets.QApplication(sys.argv)
pr = MainWindow()
pr.show()
sys.exit(app.exec_())