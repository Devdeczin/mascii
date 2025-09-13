import time
from .Tween import Tween

class Animation:
    def __init__(self, start, end, duration, easing=Tween.linear,
                 on_update=None, on_complete=None, loop=False, pingpong=False):
        self.start = start
        self.end = end
        self.duration = duration
        self.easing = easing
        self.on_update = on_update
        self.on_complete = on_complete

        self.loop = loop
        self.pingpong = pingpong
        self._elapsed = 0.0
        self._running = True
        self._reversed = False

    def update(self, dt: float) -> bool:
        if not self._running:
            return True  # pausa

        self._elapsed += dt
        t = min(self._elapsed / self.duration, 1.0)
        eased = self.easing(t)

        if isinstance(self.start, (int, float)) and isinstance(self.end, (int, float)):
            value = self.start + (self.end - self.start) * eased
        else:
            max_len = int(len(self.end) * eased)
            value = self.end[:max_len]

        if self.on_update:
            self.on_update(value)

        if t >= 1.0:
            if self.pingpong:
                self.start, self.end = self.end, self.start
                self._elapsed = 0.0
                return True
            elif self.loop:
                self._elapsed = 0.0
                return True
            else:
                if self.on_complete:
                    self.on_complete()
                return False

        return True

    def pause(self):
        self._running = False

    def resume(self):
        self._running = True

    def stop(self):
        self._running = False
        self._elapsed = self.duration


class Animator:
    def __init__(self, fps: int = 60):
        self.animations: list[Animation] = []
        self.fps = fps

    def add(self, animation: Animation):
        self.animations.append(animation)

    def run(self):
        frame_time = 1.0 / self.fps
        last_time = time.time()

        while self.animations:
            now = time.time()
            dt = now - last_time
            last_time = now

            still_running = []
            for anim in self.animations:
                if anim.update(dt):
                    still_running.append(anim)
            self.animations = still_running

            time.sleep(frame_time)

    def clear(self):
        self.animations.clear()