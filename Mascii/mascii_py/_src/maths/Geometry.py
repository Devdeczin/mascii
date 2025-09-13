# Geometry.py
import math
import random

class Geometry2D:
    @staticmethod
    def make_canvas(width: int, height: int, fill: str = " ") -> list[list[str]]:
        return [[fill for _ in range(width)] for _ in range(height)]

    @staticmethod
    def render(canvas: list[list[str]]) -> str:
        return "\n".join("".join(row) for row in canvas)

    @staticmethod
    def point(canvas, x: int, y: int, char: str = "#"):
        if 0 <= y < len(canvas) and 0 <= x < len(canvas[0]):
            canvas[y][x] = char

    @staticmethod
    def line(canvas, x1: int, y1: int, x2: int, y2: int, char: str = "#"):
        dx = abs(x2 - x1)
        dy = abs(y2 - y1)
        sx = 1 if x1 < x2 else -1
        sy = 1 if y1 < y2 else -1
        err = dx - dy

        while True:
            Geometry2D.point(canvas, x1, y1, char)
            if x1 == x2 and y1 == y2:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x1 += sx
            if e2 < dx:
                err += dx
                y1 += sy

    @staticmethod
    def circle(canvas, cx: int, cy: int, r: int, char: str = "."):
        steps = 360
        for t in range(steps):
            angle = 2 * math.pi * t / steps
            x = int(cx + r * math.cos(angle))
            y = int(cy + r * math.sin(angle))
            Geometry2D.point(canvas, x, y, char)

    @staticmethod
    def rectangle(canvas, x: int, y: int, w: int, h: int, char: str = "[]"):
        Geometry2D.line(canvas, x, y, x + w, y, char)
        Geometry2D.line(canvas, x + w, y, x + w, y + h, char)
        Geometry2D.line(canvas, x + w, y + h, x, y + h, char)
        Geometry2D.line(canvas, x, y + h, x, y, char)


class Fractals:
    @staticmethod
    def mandelbrot(width: int, height: int, max_iter: int = 80, charset: str = " .:-=+*#%()<>@") -> str:
        canvas = Geometry2D.make_canvas(width, height, " ")

        for y in range(height):
            for x in range(width):
                re = 3.5 * (x / width - 0.5)
                im = 2.0 * (y / height - 0.5)
                c = complex(re, im)
                z = 0
                iter_count = 0

                while abs(z) <= 2 and iter_count < max_iter:
                    z = z * z + c
                    iter_count += 1

                shade_index = int((iter_count / max_iter) * (len(charset) - 1))
                canvas[y][x] = charset[shade_index]

        return Geometry2D.render(canvas)

    @staticmethod
    def julia(width: int, height: int, c: complex = complex(-0.7, 0.27015),
              max_iter: int = 80, charset: str = " .:-=+*#%@") -> str:
        canvas = Geometry2D.make_canvas(width, height, " ")

        for y in range(height):
            for x in range(width):
                re = 3.0 * (x / width - 0.5)
                im = 2.0 * (y / height - 0.5)
                z = complex(re, im)
                iter_count = 0

                while abs(z) <= 2 and iter_count < max_iter:
                    z = z * z + c
                    iter_count += 1

                shade_index = int((iter_count / max_iter) * (len(charset) - 1))
                canvas[y][x] = charset[shade_index]

        return Geometry2D.render(canvas)

    @staticmethod
    def sierpinski(width: int, height: int, depth: int = 6,
                   charset: str = ".:-=+*#%@") -> str:
        canvas = Geometry2D.make_canvas(width, height, " ")

        def draw(x, y, size, level):
            if level == 0:
                Geometry2D.point(canvas, x, y, random.choice(charset))
            else:
                half = size // 2
                draw(x, y, half, level - 1)
                draw(x - half, y + half, half, level - 1)
                draw(x + half, y + half, half, level - 1)

        draw(width // 2, 0, width // 2, depth)
        return Geometry2D.render(canvas)