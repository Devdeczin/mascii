import sys, os, time
from pathlib import Path
import platform

class Helpers:
    @staticmethod
    def clearall():
        os.system("cls" if os.name == "nt" else "clear")
    
    @staticmethod
    def get_platafrom():
        return platform.system()
    
    @staticmethod
    def get_terminal_size():
        try:
            return os.get_terminal_size()
        except OSError:
            return (80, 24)
    
    @staticmethod
    def read_file(path: str, encoding="utf-8"):
        return Path(path).read_text(encoding=encoding)
    
    @staticmethod
    def write_file(path: str, data, encoding="utf-8"):
        Path(path).write_text(data=data, encoding=encoding)

    @staticmethod
    def file_exists(path: str):
        Path(path).exists()
    
    @staticmethod
    def now():
        return time.time()

    @staticmethod
    def sleep(seconds: float):
        time.sleep(seconds)
    
    @staticmethod
    def sleep_frames(frames: int, fps: int = 30):
        frame_time = 1.0 / fps
        time.sleep(frames * frame_time)

    @staticmethod    
    def hide_cursor():
        sys.stdout.write("\033[?25l")
        sys.stdout.flush()

    @staticmethod
    def show_cursor():
        sys.stdout.write("\033[?25h")
        sys.stdout.flush()