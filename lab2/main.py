import sys
from PyQt5 import QtWidgets, uic, QtGui
from PyQt5.QtCore import *
from cat import Cat
EPS = 1e-8


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("design.ui", self)
        self.move_button.clicked.connect(self.move_picture)
        self.rotate_button.clicked.connect(self.rotate_picture)
        self.scale_button.clicked.connect(self.scale_picture)
        self.orig_button.clicked.connect(self.original)
        self.back_button.clicked.connect(self.step_back)
        self.dx_input.setPlaceholderText("Введите смещение dх")
        self.dy_input.setPlaceholderText("Введите смещение dy")
        self.centre_x_input.setPlaceholderText("Введите х центра преобразования")
        self.centre_y_input.setPlaceholderText("Введите y центра преобразования")
        self.kx_input.setPlaceholderText("Kоэф. масштаб. kх")
        self.ky_input.setPlaceholderText("Kоэф. масштаб. ky")
        self.angle_input.setPlaceholderText("Введите угол в градусах")
        self.clear_picture()
        self.set_valid()
        self.cat = Cat()
        self.prev = 0
        self.cat.draw(self.picture)

    def set_valid(self):
        reg_ex = QRegExp("[-]?[0-9]+[.]?[0-9]+")
        input_validator = QtGui.QRegExpValidator(reg_ex, self.dx_input)
        self.dx_input.setValidator(input_validator)
        self.dy_input.setValidator(input_validator)
        self.centre_x_input.setValidator(input_validator)
        self.centre_y_input.setValidator(input_validator)
        self.kx_input.setValidator(input_validator)
        self.ky_input.setValidator(input_validator)
        self.angle_input.setValidator(input_validator)

    def clear_picture(self):
        canvas = QtGui.QPixmap(940, 940)
        canvas.fill(Qt.white)
        self.picture.setPixmap(canvas)

    def move_picture(self):
        dx = self.dx_input.displayText()
        dy = self.dy_input.displayText()
        if dx == '' or dy == '':
            error = QtWidgets.QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText(f"Введены не все координаты")
            error.exec()
        else:
            self.prev = self.cat.copy()
            self.cat.move(float(dx), float(dy))
        self.clear_picture()
        self.cat.draw(self.picture)

    def rotate_picture(self):
        x = self.centre_x_input.displayText()
        y = self.centre_y_input.displayText()
        if x == '' or y == '':
            error = QtWidgets.QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText(f"Введены не все координаты")
            error.exec()
        angle = self.angle_input.displayText()
        if angle == '':
            error = QtWidgets.QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText(f"Угол не введен")
            error.exec()
        else:
            angle = float(angle) * 3.14 / 180
            self.prev = self.cat.copy()
            self.cat.rotate(float(x), float(y), float(angle))
        self.clear_picture()
        self.cat.draw(self.picture)

    def scale_picture(self):
        x = self.centre_x_input.displayText()
        y = self.centre_y_input.displayText()
        if x == '' or y == '':
            error = QtWidgets.QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText(f"Введены не все координаты")
            error.exec()
        kx = self.kx_input.displayText()
        ky = self.ky_input.displayText()
        if kx == '' or ky == '':
            error = QtWidgets.QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText(f"Коэффициенты не введены")
            error.exec()
        if abs(float(kx)) < EPS or abs(float(ky)) < EPS:
            error = QtWidgets.QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText(f"Введен нулевой коэффициент")
            error.exec()
        else:
            self.prev = self.cat.copy()
            self.cat.scale(float(x), float(y), float(kx), float(ky))
        self.clear_picture()
        self.cat.draw(self.picture)

    def original(self):
        self.prev = self.cat.copy()
        self.cat = Cat()
        self.clear_picture()
        self.cat.draw(self.picture)

    def step_back(self):
        if self.prev == 0:
            error = QtWidgets.QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText(f"Действия еще не были произведены")
            error.exec()
        elif self.prev == 1:
            error = QtWidgets.QMessageBox()
            error.setWindowTitle("Ошибка")
            error.setText(f"Невозможно сделать больше одного шага назад")
            error.exec()
        else:
            self.cat = self.prev.copy()
            self.clear_picture()
            self.cat.draw(self.picture)
            self.prev = 1


app = QtWidgets.QApplication(sys.argv)
pr = MainWindow()
pr.show()
sys.exit(app.exec_())
