class Timer:
    def __init__(self):
        self.t = 0.0

    def reset(self):
        self.t = 0.0

    def update(self, condition, dt):
        if condition:
            self.t += dt
        else:
            self.reset()

    def exceeded(self, threshold):
        return self.t >= threshold
