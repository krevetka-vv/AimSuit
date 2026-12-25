SPEED = 6.0


class Parallax:
    def __init__(self, speed=SPEED):
        self.speed = speed
        self.mouse_x = 0.0
        self.mouse_y = 0.0
        self.focus_x = 0.0
        self.focus_y = 0.0

    def reset(self, mouse_x, mouse_y):
        self.mouse_x = mouse_x
        self.mouse_y = mouse_y
        self.focus_x = 0.0
        self.focus_y = 0.0

    def track(self, mouse_x, mouse_y):
        self.mouse_x = mouse_x
        self.mouse_y = mouse_y

    def aim(self, width, height):
        half_width = width / 2
        half_height = height / 2
        x = (self.mouse_x - half_width) / half_width
        y = (self.mouse_y - half_height) / half_height
        return max(-1.0, min(1.0, x)), max(-1.0, min(1.0, y))

    def update(self, delta_time, width, height):
        target_x, target_y = self.aim(width, height)
        step = min(1.0, delta_time * self.speed)
        self.focus_x += (target_x - self.focus_x) * step
        self.focus_y += (target_y - self.focus_y) * step

    def offset(self, depth):
        return self.focus_x * depth[0], self.focus_y * depth[1]
