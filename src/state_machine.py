class StateMachine:
    def __init__(self, T_warn=150, T_danger=60, hysteresis_frames=3):
        self.T_warn = T_warn
        self.T_danger = T_danger
        self.hysteresis_frames = hysteresis_frames
        self.state = "SAFE"
        self.hysteresis = 0

    def update(self, distance):
        target = self.state
        if distance is None:
            return self.state
        if distance <= self.T_danger:
            target = "DANGER"
        elif distance <= self.T_warn:
            target = "WARNING"
        else:
            target = "SAFE"
        if target != self.state:
            self.hysteresis += 1
            if self.hysteresis >= self.hysteresis_frames:
                self.state = target
                self.hysteresis = 0
        else:
            self.hysteresis = 0
        return self.state
