EPS = 1e-8


def float_eq(x1, x2):
    return abs(x1 - x2) < EPS


def dda(x1, y1, x2, y2):
    res = [[round(x1), round(y1)]]
    if float_eq(x1, x2) and float_eq(y1, y2):
        return res
    dx = abs(x1 - x2)
    dy = abs(y1 - y2)
    L = max(dx, dy)
    dx = (x2 - x1) / L
    dy = (y2 - y1) / L
    i = 0
    #print(x1, y2, dx, dy)
    prev_step = x1 if float_eq(dy, 1) else y1
    steps = 1
    while i < L:
        i += 1
        x1 += dx
        y1 += dy
        int_x1, int_y1 = round(x1), round(y1)
        next_step = int_x1 if float_eq(abs(dy), 1) else int_y1
        if next_step != prev_step:
            prev_step = next_step
            steps += 1
        res.append([int_x1, int_y1])
    return res, steps


def sign(x):
    if x < 0:
        return -1
    elif x > 0:
        return 1
    else:
        return 0


def bresenham(x1, y1, x2, y2):
    dx, dy = abs(x1 - x2), abs(y1 - y2)
    sx, sy = sign(x2 - x1), sign(y2 - y1)
    x1, x2, y1, y2 = round(x1), round(x2), round(y1), round(y2)
    if x1 == x2 and y1 == y2:
        return [[x1, y1]]
    swapped = False
    if dx < dy:
        dx, dy = dy, dx
        swapped = True
    m = dy / dx
    e = m - 0.5
    res = []
    steps = 1
    i = 0
    while i < (dx + 1):
        res.append([x1, y1])
        if e > 0:
            if swapped:
                x1 += sx
            else:
                y1 += sy
            e -= 1
            steps += 1
        if swapped:
            y1 += sy
        else:
            x1 += sx
        e += m
        i += 1
    return res, steps


def bresenham_int(x1, y1, x2, y2):
    dx = abs(x1 - x2)
    dy = abs(y1 - y2)
    sx, sy = sign(x2 - x1), sign(y2 - y1)
    x1, x2, y1, y2 = round(x1), round(x2), round(y1), round(y2)
    if x1 == x2 and y1 == y2:
        return [[x1, y1]]
    swapped = False
    if dx < dy:
        dx, dy = dy, dx
        swapped = True
    e = 2 * dy - dx
    dx2 = 2 * dx
    dy2 = 2 * dy
    res = []
    i = 0
    steps = 1
    while i < (dx + 1):
        res.append([x1, y1])
        if e > 0:
            if swapped:
                x1 += sx
            else:
                y1 += sy
            e -= dx2
            steps += 1
        if swapped:
            y1 += sy
        else:
            x1 += sx
        e += dy2
        i += 1
    return res, steps


def bresenham_without_grad(x1, y1, x2, y2):
    dx = abs(x1 - x2)
    dy = abs(y1 - y2)
    sx, sy = sign(x2 - x1), sign(y2 - y1)
    x1, x2, y1, y2 = round(x1), round(x2), round(y1), round(y2)
    if x1 == x2 and y1 == y2:
        return [[x1, y1, 1]]
    swapped = False
    if dx < dy:
        dx, dy = dy, dx
        swapped = True
    m = dy / dx
    e = 0.5
    res = []
    i = 0
    w = 1 - m
    steps = 1
    while i < (dx + 1):
        res.append([x1, y1, e])
        if float_eq(e, w) or e > w:
            if swapped:
                x1 += sx
            else:
                y1 += sy
            e -= 1
            steps += 1
        if swapped:
            y1 += sy
        else:
            x1 += sx
        e += m
        i += 1
    return res, steps


def vu(x1, y1, x2, y2):
    dx, dy = abs(x1 - x2), abs(y1 - y2)
    sx, sy = sign(x2 - x1), sign(y2 - y1)
    x1, x2, y1, y2 = round(x1), round(x2), round(y1), round(y2)
    if float_eq(x1, x2) and float_eq(y1, y2):
        return [[round(x1), round(y1), 1]]
    swapped = False
    prev_step = y1
    if dx < dy:
        dx, dy = dy, dx
        prev_step = x1
        swapped = True
    x = x1
    y = y1
    m = dy / dx
    i = 0
    res = []
    steps = 1
    while i < dx + 1:
        int_x = int(x)
        int_y = int(y)
        if swapped:
            res.append([int_x, int_y, 1 - (x - int_x)])
            res.append([int_x + 1, int_y, x - int_x])
            x += sx * m
            next_step = int(x)
            if next_step != prev_step:
                prev_step = next_step
                steps += 1
            y += sy
        else:
            res.append([int_x, int_y, 1 - (y - int_y)])
            res.append([int_x, int_y + 1, y - int_y])
            x += sx
            y += sy * m
            next_step = int(y)
            if next_step != prev_step:
                prev_step = next_step
                steps += 1
        i += 1
    return res, steps
