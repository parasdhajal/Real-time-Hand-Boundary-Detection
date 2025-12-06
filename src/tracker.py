import cv2
import numpy as np


class TrackerManager:
    def __init__(self, redetect_every=10):
        self.redetect_every = redetect_every
        self._frame_count = 0
        self.prev_gray = None
        self.prev_pt = None

    def is_initialized(self):
        return self.prev_gray is not None and self.prev_pt is not None

    def init(self, frame, pt):
        self.prev_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        self.prev_pt = np.array([[pt]], dtype=np.float32)
        self._frame_count = 0

    def update(self, frame):
        self._frame_count += 1
        if not self.is_initialized():
            return None
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        next_pt, st, err = cv2.calcOpticalFlowPyrLK(
            self.prev_gray,
            gray,
            self.prev_pt,
            None,
            winSize=(21, 21),
            maxLevel=2,
            criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 10, 0.03),
        )
        self.prev_gray = gray
        if st is None or st[0][0] == 0:
            self.reset()
            return None
        self.prev_pt = next_pt
        pt = tuple(int(v) for v in next_pt[0][0])
        return pt

    def reset(self):
        self._frame_count = 0
        self.prev_gray = None
        self.prev_pt = None
