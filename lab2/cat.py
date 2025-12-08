from PyQt5 import QtWidgets, uic, QtGui
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from math import sin, cos
from copy import deepcopy
EPS = 1e-8


def ellipse_to_points(h, k, a, b):
    points = list()
    x = h - a
    step = 1000
    while x <= h + a:
        a1 = 1
        b1 = (- 2) * k
        c1 = k ** 2 + ((x - h) * b / a) ** 2 - b ** 2
        d = b1 ** 2 - 4 * a1 * c1
        if d < 0:
            return [0]
        y1 = (- b1 + d ** 0.5) / (2 * a1)
        points.append([x, y1])
        x += (2 * a) / step
    x -= (2 * a) / step
    while x >= h - a:
        a1 = 1
        b1 = (- 2) * k
        c1 = k ** 2 + ((x - h) * b / a) ** 2 - b ** 2
        d = b1 ** 2 - 4 * a1 * c1
        if d < 0:
            return [0]
        y1 = (- b1 - d ** 0.5) / (2 * a1)
        points.append([x, y1])
        x -= (2 * a) / step
    return points


class Cat:
    def __init__(self, init=True):
        if init:
            self.head = ellipse_to_points(500, 300, 50, 50)
            whisker1 = [[500, 313], [575, 275]]
            whisker2 = [[500, 313], [575, 300]]
            whisker3 = [[500, 313], [575, 325]]
            whisker4 = [[500, 313], [425, 275]]
            whisker5 = [[500, 313], [425, 300]]
            whisker6 = [[500, 313], [425, 325]]
            self.whiskers = whisker1 + whisker2 + whisker3 + whisker4 + whisker5 + whisker6
            self.body = ellipse_to_points(500, 450, 65, 100)
            self.left_eye = ellipse_to_points(520, 284, 10, 10)
            self.right_eye = ellipse_to_points(480, 284, 10, 10)
            self.left_ear = [[510, 251], [545, 227], [543, 276]]
            self.right_ear = [[490, 251], [455, 227], [457, 276]]
            self.centre = [[500, 400]]
        else:
            self.head = []
            self.whiskers = []
            self.body = []
            self.left_eye = []
            self.right_eye = []
            self.left_ear = []
            self.right_ear = []
            self.centre = []

    def draw(self, picture):
        painter = QtGui.QPainter(picture.pixmap())
        pen = QtGui.QPen()
        pen.setWidth(2)
        painter.setPen(pen)

        head_path = QPainterPath(QPointF(self.head[0][0], self.head[0][1]))
        for i in self.head:
            head_path.lineTo(i[0], i[1])
        painter.drawPath(head_path)

        for i in range(0, len(self.whiskers), 2):
            painter.drawLine(QLineF(self.whiskers[i][0], self.whiskers[i][1],
                                    self.whiskers[i + 1][0], self.whiskers[i + 1][1]))

        body_path = QPainterPath(QPointF(self.body[0][0], self.body[0][1]))
        for i in self.body:
            body_path.lineTo(i[0], i[1])
        painter.drawPath(body_path)

        left_eye_path = QPainterPath(QPointF(self.left_eye[0][0], self.left_eye[0][1]))
        for i in self.left_eye:
            left_eye_path.lineTo(i[0], i[1])
        painter.drawPath(left_eye_path)
        right_eye_path = QPainterPath(QPointF(self.right_eye[0][0], self.right_eye[0][1]))
        for i in self.right_eye:
            right_eye_path.lineTo(i[0], i[1])
        painter.drawPath(right_eye_path)

        painter.drawLine(QPointF(self.left_ear[0][0], self.left_ear[0][1]),
                         QPointF(self.left_ear[1][0], self.left_ear[1][1]))
        painter.drawLine(QPointF(self.left_ear[2][0], self.left_ear[2][1]),
                         QPointF(self.left_ear[1][0], self.left_ear[1][1]))
        painter.drawLine(QPointF(self.right_ear[0][0], self.right_ear[0][1]),
                         QPointF(self.right_ear[1][0], self.right_ear[1][1]))
        painter.drawLine(QPointF(self.right_ear[2][0], self.right_ear[2][1]),
                         QPointF(self.right_ear[1][0], self.right_ear[1][1]))

        pen.setWidth(5)
        painter.setPen(pen)
        painter.drawPoint(QPointF(self.centre[0][0], self.centre[0][1]))
        font = QFont()
        font.setFamily('Times')
        font.setPointSize(8)
        font.setBold(True)
        painter.setFont(font)
        painter.drawText(int(self.centre[0][0]) - 40, int(self.centre[0][1]) - 10,
            f"[{self.centre[0][0]:.4g}, {self.centre[0][1]:.4g}]")
        picture.update()

    def move_points(self, points, dx, dy):
        for i in range(len(points)):
            points[i][0] += dx
            points[i][1] += dy
        return points

    def move(self, dx, dy):
        self.head = self.move_points(self.head, dx, dy)
        self.body = self.move_points(self.body, dx, dy)
        self.whiskers = self.move_points(self.whiskers, dx, dy)
        self.left_eye = self.move_points(self.left_eye, dx, dy)
        self.right_eye = self.move_points(self.right_eye, dx, dy)
        self.left_ear = self.move_points(self.left_ear, dx, dy)
        self.right_ear = self.move_points(self.right_ear, dx, dy)
        self.centre = self.move_points(self.centre, dx, dy)

    def rotate_points(self, points, xc, yc, angle):
        for i in range(len(points)):
            x = points[i][0]
            y = points[i][1]
            points[i][0] = xc + (x - xc) * cos(angle) + (y - yc) * sin(angle)
            points[i][1] = yc + (y - yc) * cos(angle) - (x - xc) * sin(angle)
        return points

    def rotate(self, x, y, angle):
        self.head = self.rotate_points(self.head, x, y, angle)
        self.body = self.rotate_points(self.body, x, y, angle)
        self.whiskers = self.rotate_points(self.whiskers, x, y, angle)
        self.left_eye = self.rotate_points(self.left_eye, x, y, angle)
        self.right_eye = self.rotate_points(self.right_eye, x, y, angle)
        self.left_ear = self.rotate_points(self.left_ear, x, y, angle)
        self.right_ear = self.rotate_points(self.right_ear, x, y, angle)
        self.centre = self.rotate_points(self.centre, x, y, angle)

    def scale_points(self, points, xc, yc, kx, ky):
        for i in range(len(points)):
            points[i][0] = points[i][0] * kx + (1 - kx) * xc
            points[i][1] = points[i][1] * ky + (1 - ky) * yc
        return points

    def scale(self, xc, yc, kx, ky):
        self.head = self.scale_points(self.head, xc, yc, kx, ky)
        self.body = self.scale_points(self.body, xc, yc, kx, ky)
        self.whiskers = self.scale_points(self.whiskers, xc, yc, kx, ky)
        self.left_eye = self.scale_points(self.left_eye, xc, yc, kx, ky)
        self.right_eye = self.scale_points(self.right_eye, xc, yc, kx, ky)
        self.left_ear = self.scale_points(self.left_ear, xc, yc, kx, ky)
        self.right_ear = self.scale_points(self.right_ear, xc, yc, kx, ky)
        self.centre = self.scale_points(self.centre, xc, yc, kx, ky)

    def copy(self):
        copy_cat = Cat(init=False)
        copy_cat.head = deepcopy(self.head)
        copy_cat.body = deepcopy(self.body)
        copy_cat.left_ear = deepcopy(self.left_ear)
        copy_cat.right_ear = deepcopy(self.right_ear)
        copy_cat.left_eye = deepcopy(self.left_eye)
        copy_cat.right_eye = deepcopy(self.right_eye)
        copy_cat.whiskers = deepcopy(self.whiskers)
        copy_cat.centre = deepcopy(self.centre)
        return copy_cat