import cv2
import time


# Global variable for flashing effect
_flash_counter = 0


def overlay_virtual_object(frame, geometry):
    x, y, w, h = geometry
    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)


def draw_fingertip(frame, pt):
    if pt is None:
        return
    cv2.circle(frame, pt, 6, (0, 0, 255), -1)


def draw_state_label(frame, state):
    color = (255, 255, 255)
    if state == "SAFE":
        color = (0, 255, 0)
    elif state == "WARNING":
        color = (0, 255, 255)
    elif state == "DANGER":
        color = (0, 0, 255)
    cv2.putText(frame, state, (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2, cv2.LINE_AA)


def draw_fps(frame, fps):
    cv2.putText(frame, f"FPS: {fps:.1f}", (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2, cv2.LINE_AA)


def draw_danger_flash(frame):
    global _flash_counter
    _flash_counter += 1
    
    # Red overlay with flashing intensity
    overlay = frame.copy()
    flash_intensity = 0.2 + 0.1 * (1 if (_flash_counter // 5) % 2 == 0 else 0)
    cv2.rectangle(overlay, (0, 0), (frame.shape[1], frame.shape[0]), (0, 0, 255), -1)
    cv2.addWeighted(overlay, flash_intensity, frame, 1.0 - flash_intensity, 0, frame)
    
    # Large, prominent "DANGER DANGER" text in center
    h, w = frame.shape[:2]
    text = "DANGER DANGER"
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = 2.0
    thickness = 5
    
    # Get text size for centering
    (text_w, text_h), baseline = cv2.getTextSize(text, font, font_scale, thickness)
    text_x = (w - text_w) // 2
    text_y = (h + text_h) // 2
    
    # Draw text with outline for better visibility
    cv2.putText(frame, text, (text_x, text_y), font, font_scale, (0, 0, 0), thickness + 2, cv2.LINE_AA)
    cv2.putText(frame, text, (text_x, text_y), font, font_scale, (0, 0, 255), thickness, cv2.LINE_AA)
