CONSTANTS = {}


def ema_smooth(values, alpha):
    if not values:
        return []
    out = [values[0]]
    for i in range(1, len(values)):
        out.append(alpha * values[i] + (1 - alpha) * out[-1])
    return out


def median_filter(values, k):
    if k <= 1:
        return values[:]
    n = len(values)
    out = []
    half = k // 2
    for i in range(n):
        s = max(0, i - half)
        e = min(n, i + half + 1)
        window = sorted(values[s:e])
        out.append(window[len(window) // 2])
    return out


import numpy as np


class Kalman2D:
    def __init__(self):
        self.x = np.zeros((4, 1), dtype=np.float32)
        self.P = np.eye(4, dtype=np.float32) * 1000.0
        self.Q = np.eye(4, dtype=np.float32) * 0.01
        self.R = np.eye(2, dtype=np.float32) * 5.0

    def predict(self, dt):
        F = np.array([[1, 0, dt, 0], [0, 1, 0, dt], [0, 0, 1, 0], [0, 0, 0, 1]], dtype=np.float32)
        self.x = F @ self.x
        self.P = F @ self.P @ F.T + self.Q
        return int(self.x[0, 0]), int(self.x[1, 0])

    def update(self, z):
        H = np.array([[1, 0, 0, 0], [0, 1, 0, 0]], dtype=np.float32)
        z = np.array([[float(z[0])], [float(z[1])]], dtype=np.float32)
        y = z - H @ self.x
        S = H @ self.P @ H.T + self.R
        K = self.P @ H.T @ np.linalg.inv(S)
        self.x = self.x + K @ y
        I = np.eye(4, dtype=np.float32)
        self.P = (I - K @ H) @ self.P
        return int(self.x[0, 0]), int(self.x[1, 0])
