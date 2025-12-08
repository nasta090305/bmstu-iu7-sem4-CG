from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *

import numpy as np
import time


def bresenham_int(x0, y0, x, y, painter):
    dx, dy = x - x0, y - y0
    x_cur, y_cur = int(x0), int(y0)
    sx, sy = int(np.sign(dx)), int(np.sign(dy))
    dx, dy = abs(dx), abs(dy)
    swap = 0
    if (int(dx) == 0) and (int(dy) == 0):
        painter.drawPoint(round(x), round(y))
        return
    if dx < dy:
        swap = 1
        dx, dy = dy, dx
    e = 2 * dy - dx
    dx2 = 2 * dx
    dy2 = 2 * dy
    for i in range(int(dx) + 1):
        painter.drawPoint(x_cur, y_cur)
        if e >= 0:
            if swap == 0:
                y_cur += sy
            else:
                x_cur += sx
            e -= dx2
        if swap == 0:
            x_cur += sx
        else:
            y_cur += sy
        e += dy2


def get_painter(canvas, color):
    painter = QPainter(canvas)
    pen = QPen()
    pen.setColor(color)
    painter.setPen(pen)
    return painter


def draw_fill(label_canvas: QLabel, edges, y_min, color, delay):
    canvas = label_canvas.pixmap()
    painter = get_painter(canvas, color)
    y_max = edges[0][0]
    cur_y = y_max
    while cur_y >= y_min:
        i = 0
        x = []
        while i < len(edges) and cur_y <= edges[i][0]:
            x.append(edges[i][1])
            edges[i][1] += edges[i][3]
            edges[i][2] -= 1
            if edges[i][2] == 0:
                edges.pop(i)
            else:
                i += 1
        x.sort()
        for j in range(0, len(x), 2):
            bresenham_int(x[j], cur_y, x[j + 1], cur_y, painter)
            if delay != 0:
                label_canvas.setPixmap(canvas)
                label_canvas.repaint()
                time.sleep(delay)
        cur_y -= 1
    painter.end()
    label_canvas.setPixmap(canvas)