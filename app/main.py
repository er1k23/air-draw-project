import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import cv2, time
import numpy as np
import math
from app.gestures import *
from app.drawing import *
from app.settings import *
from app.state import AppState
import pyvirtualcam


state = AppState()

# Create landmarker options
options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=model_path),
    running_mode=VisionRunningMode.VIDEO, # Live stream mode?
    num_hands=1,
    # result_callback=print_result
)

# Open webcam
cap = cv2.VideoCapture(0)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

# Set camera resolution (change 640, 480 to your desired width and height)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = 30

with pyvirtualcam.Camera(width=width, height=height, fps=fps) as cam:
    with HandLandmarker.create_from_options(options) as landmarker:
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            frame = cv2.flip(frame, 1)

            # default value for current frame
            eraser_active = False

            # Convert to MediaPipe Image
            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame)

            timestamp_ms = int(time.time() * 1000)

            result = landmarker.detect_for_video(mp_image, timestamp_ms)

            # Draw on frame
            if result.hand_landmarks:
                show_connections(frame, result.hand_landmarks[0])

                hand = result.hand_landmarks[0]
                index_finger_tip = hand[8]

                # UNDO
                if is_undo_gesture(hand) and state.drawing_segments:
                    state.drawing_segments.pop()
                    time.sleep(0.5)

                h, w, _ = frame.shape
                x_px = int(index_finger_tip.x * w)
                y_px = int(index_finger_tip.y * h)

                is_drawing_gesture = activate_drawing(hand)
                is_color_change_gesture = change_color(hand)
                eraser_active = is_erasing(hand)

                # Color change logic
                if is_color_change_gesture and not state.color_change_blocked:
                    state.pen_color = colors[(colors.index(state.pen_color) + 1) % len(colors)]
                    state.color_change_blocked = True
                    time.sleep(0.3)

                if not is_color_change_gesture:
                    state.color_change_blocked = False

                # GESTURE STABILITY LOGIC for drawing
                if is_drawing_gesture:
                    state.drawing_stable_counter += 1
                    state.not_drawing_stable_counter = 0
                else:
                    state.not_drawing_stable_counter += 1
                    state.drawing_stable_counter = 0

                # START DRAWING (stable 5 frames)
                if state.drawing_stable_counter == STABLE_FRAMES and not state.drawing_active:
                    state.drawing_active = True

                # END DRAWING (stable 5 frames)
                if state.not_drawing_stable_counter == STABLE_FRAMES:
                    state.drawing_active = False

                    if len(state.current_segment) > 1:
                        state.drawing_segments.append({"points": state.current_segment, "color": state.pen_color})

                    state.current_segment = []

                if eraser_active:
                    # Eraser mode
                    state.drawing_active = False
                    eraser = eraser_center(hand, w, h)
                    cv2.circle(frame, eraser, ERASER_RADIUS, (255, 255, 255), 3)
                    state.drawing_segments = erase_segments(state.drawing_segments, eraser)
                    state.current_segment = []

                # ACTUAL DRAWING ===========================================================================
                if state.drawing_active:
                    if not state.current_segment:
                        state.current_segment.append(smooth_point(x_px, y_px, None))
                    else:
                        last_x, last_y = state.current_segment[-1]
                        distance = math.hypot(x_px - last_x, y_px - last_y) # Calculates euclidean distance between last point and current point

                        if distance > MIN_DIST:
                            state.current_segment.append(smooth_point(x_px, y_px, state.current_segment[-1]))

                continue_drawing(frame, state.drawing_segments, state.current_segment, state.pen_color)

            else:
                state.not_drawing_stable_counter += 1
                state.drawing_stable_counter = 0
                state.color_change_blocked = False

                if state.not_drawing_stable_counter == STABLE_FRAMES:
                    state.drawing_active = False

                    if len(state.current_segment) > 1:
                        state.drawing_segments.append({"points": state.current_segment, "color": state.pen_color})

                    state.current_segment = []

                continue_drawing(frame, state.drawing_segments, state.current_segment, state.pen_color)

            # ===== UI =====
            if state.drawing_active:
                cv2.putText(frame, "DRAWING", (10, 40),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

            if eraser_active:
                cv2.putText(frame, "ERASER", (10, 80),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

            cv2.rectangle(frame, (10, 100), (60, 150), state.pen_color, -1)
            cv2.putText(frame, "COLOR", (10, 90),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            cam.send(frame_rgb)
            cam.sleep_until_next_frame()

cap.release()