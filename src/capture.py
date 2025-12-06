import cv2


class CameraCapture:
    def __init__(self, device=0, width=640, height=480):
        self.device = device
        self.width = width
        self.height = height
        self.cap = None

    def start_capture(self):
        self.cap = cv2.VideoCapture(self.device)
        if self.cap is None or not self.cap.isOpened():
            return False
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
        return True

    def stop_capture(self):
        if self.cap is not None:
            self.cap.release()
        self.cap = None

    def read(self):
        if self.cap is None:
            return None
        ok, frame = self.cap.read()
        if not ok:
            return None
        return frame
