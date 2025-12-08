from math import *


def get_all_eights(xc, yc, p, painter, draw=True):
    if not draw:
        return
    dx = p[0] - xc
    dy = p[1] - yc
    painter.drawPoint(p[0], p[1])
    painter.drawPoint(p[0], yc - dy)
    painter.drawPoint(xc - dx, p[1])
    painter.drawPoint(xc - dx, yc - dy)
    painter.drawPoint(xc + dy, yc + dx)
    painter.drawPoint(xc + dy, yc - dx)
    painter.drawPoint(xc - dy, yc + dx)
    painter.drawPoint(xc - dy, yc - dx)


def canon_circle(xc, yc, r, painter, draw=True):
    for x in range(round(xc), round(xc + r / sqrt(2)) + 1):
        y = round(yc + sqrt(r ** 2 - (x - xc) ** 2))
        get_all_eights(xc, yc, [x, y], painter, draw)


def param_circle(xc, yc, r, painter, draw=True):
    step = 1 / r
    t = 0
    while t <= pi / 4:
        x = round(xc + r * cos(t))
        y = round(yc + r * sin(t))
        get_all_eights(xc, yc, [x, y], painter, draw)
        t += step


# def bresenham_quarter_circle(xc, yc, r):
#     xc, yc = round(xc), round(yc)
#     x = 0
#     y = round(r)
#     d_diag = 2 * (1 - r)
#     res = [[xc + x, yc + y]]
#     while y >= 0:
#         if d_diag == 0:
#             x += 1
#             y -= 1
#             d_diag += 2 * (x - y + 1)
#         elif d_diag < 0:
#             d_hor = d_diag + 2 * y - 1
#             x += 1
#             if d_hor < 0:
#                 d_diag += 2 * x + 1
#             else:
#                 if 2 * (d_diag + y) + 1 < 0:
#                     d_diag += 2 * x + 1
#                 else:
#                     y -= 1
#                     d_diag += 2 * (x - y + 1)
#         else:
#             d_vert = d_diag - 2 * x - 1
#             y -= 1
#             if d_vert > 0:
#                 d_diag += - 2 * y + 1
#             else:
#                 if 2 * (d_diag - x) - 1 > 0:
#                     d_diag += - 2 * y + 1
#                 else:
#                     x += 1
#                     d_diag += 2 * (x - y + 1)
#         res.append([xc + x, yc + y])
#     return res


def bresenham_circle(xc, yc, r, painter, draw=True):
    xc, yc = round(xc), round(yc)
    x = 0
    y = round(r)
    d_diag = 2 * (1 - r)
    get_all_eights(xc, yc, [xc + x, yc + y], painter, draw)
    x_final = r / sqrt(2)
    while x <= x_final:
        if d_diag < 0:
            x += 1
            if 2 * (d_diag + y) - 1 < 0:
                d_diag += 2 * x + 1
            else:
                y -= 1
                d_diag += 2 * x + 1 - 2 * y + 1
        else:
            x += 1
            y -= 1
            d_diag += 2 * x + 1 + - 2 * y + 1
        get_all_eights(xc, yc, [xc + x, yc + y], painter, draw)


def mid_point_circle(xc, yc, r, painter, draw=True):
    xc, yc = round(xc), round(yc)
    x = 0
    y = round(r)
    r_sqr = r ** 2
    r_sqr2 = r_sqr * 2
    f_prob = 1.25 * r_sqr - r_sqr * r
    dx = r_sqr2 * x
    dy = r_sqr2 * y
    get_all_eights(xc, yc, [xc + x, yc + y], painter, draw)
    x_final = r / sqrt(2)
    while x <= x_final:
        x += 1
        if f_prob >= 0:
            dy -= r_sqr2
            y -= 1
            f_prob -= dy
        dx += r_sqr2
        f_prob += r_sqr + dx
        get_all_eights(xc, yc, [xc + x, yc + y], painter, draw)

    # xc, yc = round(xc), round(yc)
    # x = 0
    # y = round(r)
    # dx = 1
    # dy = - 2 * (y - 0.5) + 1
    # f = 5 / 4 - r
    # res = [[xc + x, yc + y]]
    # x_final = r / sqrt(2)
    # while x <= x_final:
    #     x += 1
    #     if f > 0:
    #         f += dy
    #         dy += 2
    #         y -= 1
    #     f += dx
    #     dx += 2
    #     res.append([xc + x, yc + y])