import cv2


def resize(frame, size):
    return cv2.resize(frame, size, interpolation=cv2.INTER_LINEAR)


def blur(frame, ksize):
    return cv2.GaussianBlur(frame, (ksize, ksize), 0)
