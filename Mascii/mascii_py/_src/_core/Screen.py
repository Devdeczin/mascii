# Mascii/mascii_c/_src/_core/Screen.py
import sys

class Screen:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.clear()
        self.prev_frame = [[' ']*width for _ in range(height)]
    
    def clear(self):
        self.grid = [[' ']*self.width for _ in range(self.height)]
    
    def draw_char(self, x, y, char):
        if 0 <= x < self.width and 0 <= y < self.height:
            self.grid[y][x] = char

    def render(self):
        sys.stdout.write("\033[H")
        for y in range(self.height):
            for x in range(self.width):
                if self.grid[y][x] != self.prev_frame[y][x]:
                    sys.stdout.write(f"\033[{y+1};{x+1}H{self.grid[y][x]}")
        self.prev_frame = [row[:] for row in self.grid]
        sys.stdout.flush()

    def frame_diffswap(self):
        self.render()