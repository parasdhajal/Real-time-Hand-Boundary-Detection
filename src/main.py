import cv2
import time
import numpy as np
from capture import CameraCapture
from preprocess import resize, blur
from detector import detect_hand_mask, largest_contour_from_mask, estimate_fingertip
from tracker import TrackerManager
from geometry import point_to_rect_distance
from state_machine import StateMachine
from ui import overlay_virtual_object, draw_fingertip, draw_state_label, draw_fps, draw_danger_flash


def main():
    print("Starting Hand Boundary Detection POC...")
    print("Press 'q' to quit")
    cap = CameraCapture(device=0, width=640, height=480)
    ok = cap.start_capture()
    if not ok:
        print("Error: Could not open camera. Please check if a camera is connected.")
        return
    print("Camera initialized. Detecting hand...")
    sm = StateMachine(T_warn=150, T_danger=60, hysteresis_frames=3)
    tracker = TrackerManager(redetect_every=10)
    last_time = time.time()
    fps = 0.0
    rect = (220, 140, 200, 160)
    tip_smooth = None
    while True:
        frame = cap.read()
        if frame is None:
            break
        f = resize(frame, (640, 480))
        f = blur(f, 3)
        mask = detect_hand_mask(f)
        contour = largest_contour_from_mask(mask)
        tip = estimate_fingertip(contour)
        tpt = tracker.update(f)
        if tip is None and tpt is not None:
            tip = tpt
        elif tip is not None and not tracker.is_initialized():
            tracker.init(f, tip)
        if tip is not None:
            if tip_smooth is None:
                tip_smooth = (float(tip[0]), float(tip[1]))
            else:
                tip_smooth = (0.7 * tip[0] + 0.3 * tip_smooth[0], 0.7 * tip[1] + 0.3 * tip_smooth[1])
        tdraw = tip
        if tip_smooth is not None:
            tdraw = (int(tip_smooth[0]), int(tip_smooth[1]))
        dist = None
        if tdraw is not None:
            dist = point_to_rect_distance(tdraw, rect)
        state = sm.update(dist)
        overlay_virtual_object(f, rect)
        draw_fingertip(f, tdraw)
        draw_state_label(f, state)
        now = time.time()
        dt = now - last_time
        last_time = now
        if dt > 0:
            fps = 1.0 / dt
        draw_fps(f, fps)
        if state == "DANGER":
            draw_danger_flash(f)
        cv2.imshow("Hand Boundary POC", f)
        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break
    cap.stop_capture()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
