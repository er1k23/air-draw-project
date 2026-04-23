import numpy as np
import cv2
from app.settings import PEN_SIZE, ERASER_RADIUS

# Exponential moving average (EMA) smoothing
def smooth_point(new_x, new_y, prev_point, alpha=0.4) -> tuple[float, float]:
    if prev_point is None:
        return float(new_x), float(new_y)

    prev_x, prev_y = prev_point
    smooth_x = alpha * new_x + (1 - alpha) * prev_x
    smooth_y = alpha * new_y + (1 - alpha) * prev_y
    return smooth_x, smooth_y

def continue_drawing(frame, drawing_segments, current_segment, pen_color):
    for segment in drawing_segments:
        if len(segment['points']) > 1:
            pts = np.array(segment['points'], dtype=np.int32)
            cv2.polylines(frame,
                          [pts],
                          isClosed=False,
                          color=segment['color'],
                          thickness=PEN_SIZE,
                          lineType=cv2.LINE_AA)

    if len(current_segment) > 1:
        pts = np.array(current_segment, dtype=np.int32)
        cv2.polylines(frame,
                      [pts],
                      isClosed=False,
                      color=pen_color,
                      thickness=PEN_SIZE,
                      lineType=cv2.LINE_AA)

# Erase segments that have a point within radius of eraser
def erase_segments(segments, eraser_pos, radius=ERASER_RADIUS):
    radius_sq = radius ** 2
    ex, ey = eraser_pos

    return [
        seg for seg in segments
        if not any(
            (px - ex) ** 2 + (py - ey) ** 2 <= radius_sq
            for px, py in seg["points"]
        )
    ]