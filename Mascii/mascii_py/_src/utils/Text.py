from _core.Layer import Layer
from _core.Entity import Entity

class Text(Entity):
    def __init__(self, x, y, messages, speed=20, loop=True):
        super().__init__()
        self.x, self.y = x, y
        self.messages = messages
        self.speed = speed
        self.loop = loop
        self.message_index, self.char_index = 0
        self._acc = 0.0
    
    def update(self, dt):
        if self.message_index >= len(self.messages):
            return
        msg = self.messages[self.message_index]
        self._acc += dt
        if self.char_index < len(msg):
            if self._acc >= 1.0/self.speed:
                self.char_index += 1
                self._acc = 0.0
        else:
            if self._acc >= 2.0:
                self.message_index += 1
                if self.message_index >= len(self.messages):
                    self.message_index = 0 if self.loop else len(self.messages) - 1
                self.char_index = 0
                self._acc = 0.0
    
    def draw(self, layer: Layer):
        msg = self.messages[self.message_index][:self.char_index]
        for i, ch in enumerate(msg):
            layer.draw_char(int(self.x)+i, int(self.y), ch)