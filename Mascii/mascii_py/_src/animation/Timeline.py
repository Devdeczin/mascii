import time
from .Animator import Animator, Animation

class TimelineEvent:
    def __init__(self, start_time: float, action, duration: float = 0.0):
        self.start_time = start_time
        self.action = action
        self.duration = duration
        self.started = False
        self.finished = False
        self.anim_instance: Animation | None = None

class Timeline:
    def __init__(self, fps: int = 60):
        self.fps = fps
        self.events: list[TimelineEvent] = []
        self.current_time = 0.0
        self.running = False
        self.animator = Animator(fps=fps)

    def add_animation(self, start_time: float, animation: Animation):
        event = TimelineEvent(start_time, animation, animation.duration)
        self.events.append(event)

    def add_callback(self, start_time: float, callback):
        event = TimelineEvent(start_time, callback, 0.0)
        self.events.append(event)

    def play(self):
        self.running = True
        self.current_time = 0.0
        frame_time = 1.0 / self.fps
        last_time = time.time()

        while self.running and (any(not ev.finished for ev in self.events) or self.animator.animations):
            now = time.time()
            dt = now - last_time
            last_time = now
            self.current_time += dt

            for ev in self.events:
                if not ev.started and self.current_time >= ev.start_time:
                    if isinstance(ev.action, Animation):
                        self.animator.add(ev.action)
                        ev.anim_instance = ev.action
                    else:
                        ev.action()
                        ev.finished = True
                    ev.started = True

                if ev.anim_instance and not ev.finished:
                    if ev.anim_instance._elapsed >= ev.anim_instance.duration:
                        ev.finished = True

            still_running = []
            for anim in self.animator.animations:
                if anim.update(dt):
                    still_running.append(anim)
            self.animator.animations = still_running

            time.sleep(frame_time)

    def stop(self):
        self.running = False
        self.animator.clear()
        for ev in self.events:
            ev.finished = True