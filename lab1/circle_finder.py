def intersec_perp_bis(p1, p2, p3):
    k1 = (p1[1] - p2[1]) / (p1[0] - p2[0])
    b1 = p2[1] - k1 * p2[0]
    k2 = (p2[1] - p3[1]) / (p2[0] - p3[0])
    b2 = p3[1] - k2 * p3[0]
    x_centre_1 = (p1[0] + p2[0]) / 2
    y_centre_1 = (p1[1] + p2[1]) / 2
    x_centre_2 = (p2[0] + p3[0]) / 2
    y_centre_2 = (p2[1] + p3[1]) / 2
    if abs(k1) > 1e-8 and abs(k2) > 1e-8:
        k_perp_1 = -1 / k1
        b_perp_1 = y_centre_1 - k_perp_1 * x_centre_1
        k_perp_2 = -1 / k2
        b_perp_2 = y_centre_2 - k_perp_2 * x_centre_2

        centre_x = (b_perp_2 - b_perp_1) / (k_perp_1 - k_perp_2)
        centre_y = k_perp_1 * centre_x + b_perp_1
    elif abs(k1) < 1e-8 and abs(k2) < 1e-8:
        return [0]
    elif abs(k1) < 1e-8:
        centre_x = x_centre_1
        k_perp_2 = -1 / k2
        b_perp_2 = y_centre_2 - k_perp_2 * x_centre_2
        centre_y = k_perp_2 * centre_x + b_perp_2
    else:
        centre_x = x_centre_2
        k_perp_1 = -1 / k1
        b_perp_1 = y_centre_1 - k_perp_1 * x_centre_1
        centre_y = k_perp_1 * centre_x + b_perp_1
    return [centre_x, centre_y]


def get_circle(p1, p2, p3):
    if abs((p2[1] - p1[1]) * (p3[0] - p1[0]) - (p3[1] - p1[1]) * (p2[0] - p1[0])) < 1e-8:
        return [0]
    if p1[0] != p2[0] and p2[0] != p3[0]:
        centre = intersec_perp_bis(p1, p2, p3)
        if len(centre) == 1:
            return [0]
    elif p1[0] != p2[0] and p1[0] != p3[0]:
        centre = intersec_perp_bis(p2, p1, p3)
        if len(centre) == 1:
            return [0]
    elif p2[0] != p3[0] and p1[0] != p3[0]:
        centre = intersec_perp_bis(p1, p3, p2)
        if len(centre) == 1:
            return [0]
    else:
        return [0]
    radius = length(p1, centre)
    return centre, radius


def length(p1, p2):
    return ((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2) ** 0.5


def is_tangent(p1, p2, c, r):
    #print(p1, p2)
    if p1[0] != p2[0]:
        k = (p1[1] - p2[1]) / (p1[0] - p2[0])
        l = p2[1] - k * p2[0]
        #print(f"k = {p1[1]} - {p2[1]} / {p1[0]} - {p2[0]} = {k}, l = {l}")
        a = k ** 2 + 1
        b = 2 * k * l - 2 * c[0] - 2 * c[1] * k
        s = c[0] ** 2 + l ** 2 + c[1] ** 2 - r ** 2 - 2 * l * c[1]
        #print(f"a = {a}, b = {b}, c = {s}")
        d = b ** 2 - 4 * a * s
        #print(1, d)
        if abs(d) <= 1e-8:
            x = (-b) / (2 * a)
            y = k * x + l
            return [x, y]
        else:
            return [0]
    else:
        a = 1
        b = - 2 * c[1]
        s = c[1] ** 2 + (c[0] - p1[0]) ** 2 - r ** 2
        d = b ** 2 - 4 * a * s
        #print(2, d)
        if abs(d) <= 1e-8:
            x = p1[0]
            y = (-b) / (2 * a)
            return [x, y]
        else:
            return [0]


def trian_s(p1, p2, p3):
    a = length(p1, p2)
    b = length(p2, p3)
    c = length(p1, p3)
    p = (a + b + c) / 2
    s = (p * (p - a) * (p - b) * (p - c)) ** 0.5
    return s


def trian_c(p1, p2, p3):
    x = list()
    x.append((p1[0] + p2[0]) / 2)
    x.append((p1[1] + p2[1]) / 2)
    o = list()
    o.append((p3[0] + 2 * x[0]) / 3)
    o.append((p3[1] + 2 * x[1]) / 3)
    return o


def max_circle(points, trian):
    try:
        circle_exist = False
        for i in range(len(points) - 2):
            for j in range(i + 1, len(points) - 1):
                for k in range(j + 1, len(points)):
                    #print("\n", points[i], points[j], points[k])
                    circle = get_circle(points[i], points[j], points[k])
                    #print("circle", circle[0])
                    if len(circle) == 1:
                        continue
                    if len(is_tangent(trian[0], trian[1], circle[0], circle[1])) != 1:
                        touch_point = is_tangent(trian[0], trian[1], circle[0], circle[1])
                        trian_center = trian_c(trian[0], trian[1], trian[2])
                        cur_area = trian_s(touch_point, trian_center, circle[0])
                        if circle_exist:
                            if max_area <= cur_area:
                                max_area = cur_area
                                max_c = circle
                                res = [[i + 1, points[i]], [j + 1, points[j]], [k + 1, points[k]]]
                                if length(touch_point, trian[0]) < length(touch_point, trian[1]):
                                    tangent = [touch_point, trian[0]]
                                else:
                                    tangent = [touch_point, trian[1]]
                        else:
                            max_area = cur_area
                            max_c = circle
                            res = [[i + 1, points[i]], [j + 1, points[j]], [k + 1, points[k]]]
                            if length(touch_point, trian[0]) < length(touch_point, trian[1]):
                                tangent = [touch_point, trian[0]]
                            else:
                                tangent = [touch_point, trian[1]]
                            circle_exist = True
                    if len(is_tangent(trian[0], trian[2], circle[0], circle[1])) != 1:
                        touch_point = is_tangent(trian[0], trian[2], circle[0], circle[1])
                        trian_center = trian_c(trian[0], trian[1], trian[2])
                        cur_area = trian_s(touch_point, trian_center, circle[0])
                        if circle_exist:
                            if max_area <= cur_area:
                                max_area = cur_area
                                max_c = circle
                                res = [[i + 1, points[i]], [j + 1, points[j]], [k + 1, points[k]]]
                                if length(touch_point, trian[0]) < length(touch_point, trian[2]):
                                    tangent = [touch_point, trian[0]]
                                else:
                                    tangent = [touch_point, trian[2]]
                        else:
                            max_area = cur_area
                            max_c = circle
                            res = [[i + 1, points[i]], [j + 1, points[j]], [k + 1, points[k]]]
                            if length(touch_point, trian[0]) < length(touch_point, trian[2]):
                                tangent = [touch_point, trian[0]]
                            else:
                                tangent = [touch_point, trian[2]]
                            circle_exist = True
                    if len(is_tangent(trian[2], trian[1], circle[0], circle[1])) != 1:
                        touch_point = is_tangent(trian[2], trian[1], circle[0], circle[1])
                        trian_center = trian_c(trian[0], trian[1], trian[2])
                        cur_area = trian_s(touch_point, trian_center, circle[0])
                        if circle_exist:
                            if max_area <= cur_area:
                                max_area = cur_area
                                max_c = circle
                                res = [[i + 1, points[i]], [j + 1, points[j]], [k + 1, points[k]]]
                                if length(touch_point, trian[1]) < length(touch_point, trian[2]):
                                    tangent = [touch_point, trian[1]]
                                else:
                                    tangent = [touch_point, trian[2]]
                        else:
                            max_area = cur_area
                            max_c = circle
                            res = [[i + 1, points[i]], [j + 1, points[j]], [k + 1, points[k]]]
                            if length(touch_point, trian[1]) < length(touch_point, trian[2]):
                                tangent = [touch_point, trian[1]]
                            else:
                                tangent = [touch_point, trian[2]]
                            circle_exist = True
        if circle_exist:
            return max_c, max_area, tangent, res
        else:
            return [0]
    except Exception as e:
        print(e)
