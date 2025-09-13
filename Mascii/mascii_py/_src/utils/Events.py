class Event:
    def __init__(self, duration: float, callback=None, repeat=False):
        self.duration = duration
        self.callback = callback
        self.repeat = repeat

        self.elapsed = 0.0
        self.active = True

    def update(self, dt: float):
        if not self.active:
            return

        self.elapsed += dt
        if self.elapsed >= self.duration:
            if self.callback:
                self.callback()

            if self.repeat:
                self.elapsed = 0.0
            else:
                self.active = False

class EventManager:
    def __init__(self):
        self.events = []

    def add_event(self, event: Event):
        self.events.append(event)

    def update(self, dt: float):
        for event in self.events:
            event.update(dt)
        self.events = [e for e in self.events if e.active]

    def clear(self):
        self.events.clear()

class FadeEvent(Event):
    def __init__(self, duration: float, on_update, reverse=False, callback=None):
        super().__init__(duration, callback=callback, repeat=False)
        self.on_update = on_update
        self.reverse = reverse

    def update(self, dt: float):
        if not self.active:
            return

        self.elapsed += dt
        progress = min(self.elapsed / self.duration, 1.0)

        if self.reverse:
            value = 1.0 - progress
        else:
            value = progress

        self.on_update(value)

        if self.elapsed >= self.duration:
            if self.callback:
                self.callback()
            self.active = False