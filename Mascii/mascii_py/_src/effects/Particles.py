import random
import math

class Particle:
    def __init__(self, x, y, char="*", lifetime=1.0, velocity=(0, 0)):
        self.x = x
        self.y = y
        self.char = char
        self.lifetime = lifetime
        self.age = 0.0
        self.vx, self.vy = velocity
        self.alive = True

    def update(self, dt=0.1, gravity=0.0):
        if not self.alive:
            return

        self.vy += gravity * dt

        self.x += self.vx * dt
        self.y += self.vy * dt

        self.age += dt
        if self.age >= self.lifetime:
            self.alive = False

    def render(self, canvas):
        if self.alive:
            ix, iy = int(self.x), int(self.y)
            if 0 <= iy < len(canvas) and 0 <= ix < len(canvas[0]):
                canvas[iy][ix] = self.char

class Emitter:
    def __init__(self, x, y, rate=10, spread=math.pi * 2, speed=1.0, 
                 lifetime=1.5, charset=".*oO@"):
        self.x = x
        self.y = y
        self.rate = rate
        self.spread = spread
        self.speed = speed
        self.lifetime = lifetime
        self.charset = charset
        self.particles = []
        self.time_acc = 0.0

    def emit(self, dt):
        self.time_acc += dt
        count = int(self.rate * self.time_acc)
        for _ in range(count):
            angle = random.uniform(0, self.spread)
            speed = random.uniform(0.5, self.speed)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            char = random.choice(self.charset)
            lifetime = random.uniform(0.5, self.lifetime)
            self.particles.append(Particle(self.x, self.y, char, lifetime, (vx, vy)))
        self.time_acc -= count / self.rate if count > 0 else 0

    def update(self, dt=0.1, gravity=0.0):
        self.emit(dt)
        for p in self.particles:
            p.update(dt, gravity)
        self.particles = [p for p in self.particles if p.alive]

    def render(self, width, height):
        canvas = [[" " for _ in range(width)] for _ in range(height)]
        for p in self.particles:
            p.render(canvas)
        return "\n".join("".join(row) for row in canvas)