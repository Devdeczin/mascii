# Masciik/_masciik/_core/Layer.py
class Layer:
    def __init__(self, name, width, height, visible=True):
        self.name = name
        self.width = width
        self.height = height
        self.visible = visible
        self.clear()

    def clear(self):
        self.buffer = [[' ']*self.width for _ in range(self.height)]

    def draw_char(self, x, y, char):
        if 0 <= x < self.width and 0 <= y < self.height and char != ' ':
            self.buffer[y][x] = char

    def composite_to(self, target_grid):
        if not self.visible:
            return
        for y in range(self.height):
            for x in range(self.width):
                c = self.buffer[y][x]
                if c != ' ':
                    target_grid[y][x] = c

layer = Layer