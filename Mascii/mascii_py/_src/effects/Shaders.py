import math
import random

class Shader:
    def apply(self, canvas, t=0.0):
        return canvas

class WaveShader(Shader):
    def __init__(self, amplitude=2, frequency=0.2, speed=2.0):
        self.amplitude = amplitude
        self.frequency = frequency
        self.speed = speed

    def apply(self, canvas, t=0.0):
        height = len(canvas)
        width = len(canvas[0]) if height > 0 else 0
        new_canvas = [[" " for _ in range(width)] for _ in range(height)]

        for y in range(height):
            for x in range(width):
                offset = int(self.amplitude * math.sin(self.frequency * y + self.speed * t))
                new_x = (x + offset) % width
                new_canvas[y][x] = canvas[y][new_x]

        return new_canvas

class InvertShader(Shader):
    def __init__(self, charset=" .:-=+*#%@"):
        self.charset = charset
        self.map = {c: charset[-(i+1)] for i, c in enumerate(charset)}

    def apply(self, canvas, t=0.0):
        return [[self.map.get(c, c) for c in row] for row in canvas]

class NoiseShader(Shader):
    def __init__(self, charset=" .:-=+*#%@", intensity=0.05):
        self.charset = charset
        self.intensity = intensity

    def apply(self, canvas, t=0.0):
        height = len(canvas)
        width = len(canvas[0]) if height > 0 else 0
        new_canvas = [row[:] for row in canvas]

        for y in range(height):
            for x in range(width):
                if random.random() < self.intensity:
                    new_canvas[y][x] = random.choice(self.charset)
        return new_canvas

class GlowShader(Shader):
    def __init__(self, glow_char="."):
        self.glow_char = glow_char

    def apply(self, canvas, t=0.0):
        height = len(canvas)
        width = len(canvas[0]) if height > 0 else 0
        new_canvas = [row[:] for row in canvas]

        for y in range(height):
            for x in range(width):
                if canvas[y][x] != " ":
                    for dy in (-1, 0, 1):
                        for dx in (-1, 0, 1):
                            ny, nx = y + dy, x + dx
                            if 0 <= ny < height and 0 <= nx < width and new_canvas[ny][nx] == " ":
                                new_canvas[ny][nx] = self.glow_char
        return new_canvas


class ShaderPipeline:
    def __init__(self, shaders=None):
        self.shaders = shaders if shaders else []

    def add(self, shader):
        self.shaders.append(shader)

    def apply(self, canvas, t=0.0):
        for shader in self.shaders:
            canvas = shader.apply(canvas, t)
        return canvas