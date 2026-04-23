from app.settings import PEN_COLOR


class AppState:
    def __init__(self):
        self.drawing_segments = []
        self.current_segment = []

        self.drawing_stable_counter = 0
        self.not_drawing_stable_counter = 0

        self.drawing_active = False
        self.pen_color = PEN_COLOR

        self.color_change_blocked = False