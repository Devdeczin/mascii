# Masciik/_masciik/_core/Entity.py
class Entity:
    def __init__(self, x, y, w, h, char='@'):
        self.x = x
        self.y = y
        self.width = w
        self.height = h
        self.char = char
        self.vx = 0.0
        self.vy = 0.0
        self.ax = 0.0
        self.ay = 0.0
        self.visible = True
    
    def update(self, dt):
        # move de verdade
        self.vx += self.ax * dt
        self.vy += self.ay * dt
        self.x += self.vx * dt
        self.y += self.vy * dt

    def draw(self, screen):
        if self.visible:
            screen.draw_char(int(self.x), int(self.y), self.char)

ent = Entity