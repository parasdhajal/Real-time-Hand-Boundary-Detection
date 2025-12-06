import math


def point_to_line_distance(p, a, b):
    px, py = p
    ax, ay = a
    bx, by = b
    vx = bx - ax
    vy = by - ay
    wx = px - ax
    wy = py - ay
    c = abs(vx * wy - vy * wx)
    l = math.hypot(vx, vy)
    if l == 0:
        return math.hypot(wx, wy)
    return c / l


def point_in_rect(p, rect):
    x, y, w, h = rect
    return x <= p[0] <= x + w and y <= p[1] <= y + h


def point_in_circle(p, center, radius):
    dx = p[0] - center[0]
    dy = p[1] - center[1]
    return dx * dx + dy * dy <= radius * radius


def point_to_rect_distance(p, rect):
    x, y, w, h = rect
    dx = max(x - p[0], 0, p[0] - (x + w))
    dy = max(y - p[1], 0, p[1] - (y + h))
    if dx > 0 or dy > 0:
        return math.hypot(dx, dy)
    d_left = p[0] - x
    d_right = x + w - p[0]
    d_top = p[1] - y
    d_bottom = y + h - p[1]
    return min(d_left, d_right, d_top, d_bottom)
