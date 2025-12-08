from math import *


def get_all_quarters(xc, yc, p, painter, draw=True):
    if not draw:
        return
    dx = p[0] - xc
    dy = p[1] - yc
    painter.drawPoint(p[0], p[1])
    painter.drawPoint(xc + dx, yc - dy)
    painter.drawPoint(xc - dx, yc - dy)
    painter.drawPoint(xc - dx, yc + dy)


def canon_ellipse(xc, yc, rx, ry, painter, draw=True):
    for x in range(round(xc), round(xc + rx ** 2 / sqrt(rx ** 2 + ry ** 2)) + 1):
        y = round(yc + sqrt(ry ** 2 - (x - xc) ** 2 * ry ** 2 / rx ** 2))
        get_all_quarters(xc, yc, [x, y], painter, draw)
    for y in range(round(yc), round(yc + ry ** 2 / sqrt(rx ** 2 + ry ** 2)) + 1):
        x = round(xc + sqrt(rx ** 2 - (y - yc) ** 2 * rx ** 2 / ry ** 2))
        get_all_quarters(xc, yc, [x, y], painter, draw)


def param_ellipse(xc, yc, rx, ry, painter, draw=True):
    t = 0
    step = 1 / max(rx, ry)
    while t <= pi / 2:
        x = round(xc + rx * cos(t))
        y = round(yc + ry * sin(t))
        get_all_quarters(xc, yc, [x, y], painter, draw)
        t += step


def bresenham_ellipse(xc, yc, rx, ry, painter, draw=True):
    xc, yc = round(xc), round(yc)
    x = 0
    y = round(ry)
    d_diag = (x + 1) ** 2 * ry ** 2 + (y - 1) ** 2 * rx ** 2 - rx ** 2 * ry ** 2
    get_all_quarters(xc, yc, [xc + x, yc + y], painter, draw)
    while y >= 0:
        if d_diag == 0:
            x += 1
            y -= 1
            d_diag += 2 * (x * ry ** 2 - y * rx ** 2) + rx ** 2 + ry ** 2
        elif d_diag < 0:
            d_hor = d_diag + (2 * y - 1) * rx ** 2
            x += 1
            if d_hor < 0:
                d_diag += (2 * x + 1) * ry ** 2
            else:
                if d_hor + d_diag < 0:
                    d_diag += (2 * x + 1) * ry ** 2
                else:
                    y -= 1
                    d_diag += 2 * (x * ry ** 2 - y * rx ** 2) + rx ** 2 + ry ** 2
        else:
            d_vert = d_diag - (2 * x + 1) * ry ** 2
            y -= 1
            if d_vert > 0:
                d_diag += (- 2 * y + 1) * rx ** 2
            else:
                if d_diag + d_vert > 0:
                    d_diag += (- 2 * y + 1) * rx ** 2
                else:
                    x += 1
                    d_diag += 2 * (x * ry ** 2 - y * rx ** 2) + rx ** 2 + ry ** 2
        get_all_quarters(xc, yc, [xc + x, yc + y], painter, draw)


def mid_point_ellipse(xc, yc, rx, ry, painter, draw=True):
    xc, yc = round(xc), round(yc)
    x = 0
    y = round(ry)
    sqr_rx = rx ** 2
    sqr_ry = ry ** 2
    sqr_rx2 = 2 * rx ** 2
    sqr_ry2 = 2 * ry ** 2
    f_prob = sqr_ry - sqr_rx * ry + 0.25 * sqr_rx
    dx = sqr_ry2 * x
    dy = sqr_rx2 * y
    x_limit = round(sqr_rx / sqrt(sqr_rx + sqr_ry))
    get_all_quarters(xc, yc, [x + xc, y + yc], painter, draw)
    while x <= x_limit:
        x += 1
        if f_prob >= 0:
            dy -= sqr_rx2
            y -= 1
            f_prob -= sqr_rx2 * y
        dx += sqr_ry2
        f_prob += sqr_ry + dx
        get_all_quarters(xc, yc, [x + xc, y + yc], painter, draw)
    f_prob += 3 / 4 * (sqr_rx - sqr_ry) - (sqr_ry * x + sqr_rx * y)
    while y >= 0:
        y -= 1
        if f_prob <= 0:
            dx += sqr_ry2
            x += 1
            f_prob += sqr_ry2 * x
        dy -= sqr_rx2
        f_prob += sqr_rx - dy
        get_all_quarters(xc, yc, [x + xc, y + yc], painter, draw)


    # xc, yc = round(xc), round(yc)
    # bd = 2 * ry ** 2
    # ad = 2 * rx ** 2
    # x = 0
    # y = round(ry)
    # dx = 3 * ry ** 2
    # dy = - 2 * rx ** 2 * (y - 0.5) + rx ** 2
    # f = ry ** 2 - rx ** 2 * ry + rx ** 2 / 4
    # get_all_quarters(xc, yc, [xc + x, yc + y], painter, draw)
    # while x <= rx ** 2 / sqrt(rx ** 2 + ry ** 2):
    #     x += 1
    #     if f > 0:
    #         f += dy
    #         dy += ad
    #         y -= 1
    #     f += dx
    #     dx += bd
    #     get_all_quarters(xc, yc, [xc + x, yc + y], painter, draw)
    # f += ry ** 2 * (-1) * (x + 3 / 4) + rx ** 2 * (3 / 4 - y)
    # while y >= 0:
    #     y -= 1
    #     if f < 0:
    #         f += dx
    #         dx += bd
    #         x += 1
    #     f += dy
    #     dy += ad
    #     get_all_quarters(xc, yc, [xc + x, yc + y], painter, draw)


# def mid_point_quarter_ellipse(xc, yc, rx, ry):
#     xc, yc = round(xc), round(yc)
#     # bd = 2 * ry ** 2
#     # dx = bd
#     df = 3 * ry ** 2
#     x = 0
#     y = round(ry)
#     m = [1, y - 0.5]
#     f = ry ** 2 * m[0] ** 2 + rx ** 2 * m[1] ** 2 - rx ** 2 * ry ** 2
#     res = [[xc + x, yc + y]]
#     while x <= rx ** 2 / sqrt(rx ** 2 + ry ** 2):
#         x += 1
#         if f > 0:
#             f -= 2 * rx ** 2 * m[1]
#             y -= 1
#             m[1] -= 1
#         #f += ry ** 2 * (2 * m[0] + 1)
#         f += df
#         #dx += bd
#         df += 2 * ry ** 2
#         m[0] += 1
#         res.append([xc + x, yc + y])
#     m[0] -= 0.5
#     m[1] -= 0.5
#     f += 3 / 4 * (rx ** 2 - ry ** 2) - (ry ** 2 * m[0] + rx ** 2 * m[1])
#     df = - 2 * rx ** 2 * y + rx ** 2
#     while y >= 0:
#         y -= 1
#         if f < 0:
#             f += 2 * ry ** 2 * m[0]
#             x += 1
#             m[0] += 1
#         # f += rx ** 2 * (1 - 2 * m[1])
#         f += df
#         # dy -= ad
#         df += 2 * rx ** 2
#         m[1] -= 1
#         res.append([xc + x, yc + y])
#     return res
