import random

class Transition:
    def apply(self, canvas_a, canvas_b, progress: float):
        return canvas_b

class FadeTransition(Transition):
    def __init__(self, charset=" .:-=+*#%@"):
        self.charset = charset

    def apply(self, canvas_a, canvas_b, progress: float):
        height = len(canvas_a)
        width = len(canvas_a[0]) if height > 0 else 0
        new_canvas = [[" " for _ in range(width)] for _ in range(height)]

        for y in range(height):
            for x in range(width):
                char_a = canvas_a[y][x]
                char_b = canvas_b[y][x]
                idx_a = self.charset.find(char_a) if char_a in self.charset else 0
                idx_b = self.charset.find(char_b) if char_b in self.charset else len(self.charset) - 1
                mix = int(idx_a + (idx_b - idx_a) * progress)
                new_canvas[y][x] = self.charset[max(0, min(mix, len(self.charset) - 1))]
        return new_canvas

class WipeTransition(Transition):
    def apply(self, canvas_a, canvas_b, progress: float):
        height = len(canvas_a)
        width = len(canvas_a[0]) if height > 0 else 0
        cutoff = int(width * progress)
        new_canvas = [[" " for _ in range(width)] for _ in range(height)]

        for y in range(height):
            for x in range(width):
                if x < cutoff:
                    new_canvas[y][x] = canvas_b[y][x]
                else:
                    new_canvas[y][x] = canvas_a[y][x]
        return new_canvas

class SlideTransition(Transition):
    def apply(self, canvas_a, canvas_b, progress: float):
        height = len(canvas_a)
        width = len(canvas_a[0]) if height > 0 else 0
        offset = int(width * progress)
        new_canvas = [[" " for _ in range(width)] for _ in range(height)]

        for y in range(height):
            for x in range(width):
                xa = x - offset
                xb = x - offset + width
                if 0 <= xa < width:
                    new_canvas[y][x] = canvas_a[y][xa]
                elif 0 <= xb < width:
                    new_canvas[y][x] = canvas_b[y][xb]
        return new_canvas

class DissolveTransition(Transition):
    def apply(self, canvas_a, canvas_b, progress: float):
        height = len(canvas_a)
        width = len(canvas_a[0]) if height > 0 else 0
        new_canvas = [[" " for _ in range(width)] for _ in range(height)]
        threshold = int(progress * 100)

        for y in range(height):
            for x in range(width):
                if random.randint(0, 100) < threshold:
                    new_canvas[y][x] = canvas_b[y][x]
                else:
                    new_canvas[y][x] = canvas_a[y][x]
        return new_canvas

class GlitchTransition(Transition):
    def __init__(self, charset=" .:-=+*#%@"):
        self.charset = charset

    def apply(self, canvas_a, canvas_b, progress: float):
        height = len(canvas_a)
        width = len(canvas_a[0]) if height > 0 else 0
        new_canvas = [[" " for _ in range(width)] for _ in range(height)]

        for y in range(height):
            for x in range(width):
                if random.random() < progress * 0.7:
                    new_canvas[y][x] = canvas_b[y][x]
                elif random.random() < 0.1:
                    new_canvas[y][x] = random.choice(self.charset)
                else:
                    new_canvas[y][x] = canvas_a[y][x]
        return new_canvas

class TransitionManager:
    def __init__(self, transition):
        self.transition = transition

    def apply(self, canvas_a, canvas_b, progress: float):
        return self.transition.apply(canvas_a, canvas_b, progress)

tm = TransitionManager
gt = GlitchTransition
dt = DissolveTransition
st = SlideTransition
wt = WipeTransition
transition = Transition