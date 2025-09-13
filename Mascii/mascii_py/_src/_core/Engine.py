# Mascii/mascii_c/_src/_core/Engine.py
import os, sys
import time, math

sys.path.append(os.path.abspath(os.path.dirname(__file__)))
from .Screen import Screen
from .Scene import SceneManager
from mascii_py._src.utils.Helpers import Helpers

class Engine:
    def __init__(self, width=100, height=50, fps=20):
        self.screen = Screen(width=width, height=height)
        self.scene_mgr = SceneManager()
        self.fps = fps
        self.running = False

    @staticmethod
    def config(config):
        match config:
            case "SWcursor":
                Helpers.show_cursor()
            case "HEcursor":
                Helpers.hide_cursor()

    def run(self, duration=None):
        if duration == "INF":
            duration = math.inf
        self.running = True
        previous = time.time()
        frame_time = 1.0 / self.fps
        start = previous

        while self.running:
            now = time.time()
            dt = now - previous
            previous = now

            scene = self.scene_mgr.get_active()
            if scene:
                scene.update(dt)
                scene.render(self.screen)

            self.screen.frame_diffswap()

            elapsed = time.time() - now
            sleep_for = frame_time - elapsed
            if sleep_for > 0:
                time.sleep(sleep_for)

            if duration and (time.time() - start) >= duration:
                self.running = False
eng = Engine