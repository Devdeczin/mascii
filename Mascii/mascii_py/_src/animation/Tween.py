# Tween.py
import math

class Tween:
    @staticmethod
    def linear(t: float) -> float:
        return t

    @staticmethod
    def ease_in_quad(t: float) -> float:
        return t * t

    @staticmethod
    def ease_out_quad(t: float) -> float:
        return t * (2 - t)

    @staticmethod
    def ease_in_out_quad(t: float) -> float:
        return 2 * t * t if t < 0.5 else -1 + (4 - 2 * t) * t

    @staticmethod
    def ease_in_cubic(t: float) -> float:
        return t ** 3

    @staticmethod
    def ease_out_cubic(t: float) -> float:
        return (t - 1) ** 3 + 1

    @staticmethod
    def ease_in_out_cubic(t: float) -> float:
        return 4 * t ** 3 if t < 0.5 else (t - 1) * (2 * t - 2) ** 2 + 1

    @staticmethod
    def ease_in_sine(t: float) -> float:
        return 1 - math.cos((t * math.pi) / 2)

    @staticmethod
    def ease_out_sine(t: float) -> float:
        return math.sin((t * math.pi) / 2)

    @staticmethod
    def ease_in_out_sine(t: float) -> float:
        return -(math.cos(math.pi * t) - 1) / 2

    @staticmethod
    def ease_in_circ(t: float) -> float:
        return 1 - math.sqrt(1 - t * t)

    @staticmethod
    def ease_out_circ(t: float) -> float:
        return math.sqrt(1 - (t - 1) ** 2)

    @staticmethod
    def ease_in_out_circ(t: float) -> float:
        if t < 0.5:
            return (1 - math.sqrt(1 - (2 * t) ** 2)) / 2
        return (math.sqrt(1 - (-2 * t + 2) ** 2) + 1) / 2

    @staticmethod
    def ease_in_expo(t: float) -> float:
        return 0 if t == 0 else 2 ** (10 * (t - 1))

    @staticmethod
    def ease_out_expo(t: float) -> float:
        return 1 if t == 1 else 1 - 2 ** (-10 * t)

    @staticmethod
    def ease_in_out_expo(t: float) -> float:
        if t == 0: return 0
        if t == 1: return 1
        if t < 0.5:
            return (2 ** (20 * t - 10)) / 2
        return (2 - 2 ** (-20 * t + 10)) / 2

    @staticmethod
    def ease_in_back(t: float, s: float = 1.70158) -> float:
        return (s + 1) * t ** 3 - s * t ** 2

    @staticmethod
    def ease_out_back(t: float, s: float = 1.70158) -> float:
        return 1 + (s + 1) * (t - 1) ** 3 + s * (t - 1) ** 2

    @staticmethod
    def ease_in_out_back(t: float, s: float = 1.70158) -> float:
        s *= 1.525
        if t < 0.5:
            return ((2 * t) ** 2 * ((s + 1) * 2 * t - s)) / 2
        return ((2 * t - 2) ** 2 * ((s + 1) * (t * 2 - 2) + s) + 2) / 2

    @staticmethod
    def ease_out_bounce(t: float) -> float:
        n1, d1 = 7.5625, 2.75
        if t < 1 / d1:
            return n1 * t * t
        elif t < 2 / d1:
            t -= 1.5 / d1
            return n1 * t * t + 0.75
        elif t < 2.5 / d1:
            t -= 2.25 / d1
            return n1 * t * t + 0.9375
        else:
            t -= 2.625 / d1
            return n1 * t * t + 0.984375

    @staticmethod
    def ease_in_bounce(t: float) -> float:
        return 1 - Tween.ease_out_bounce(1 - t)

    @staticmethod
    def ease_in_out_bounce(t: float) -> float:
        if t < 0.5:
            return (1 - Tween.ease_out_bounce(1 - 2 * t)) / 2
        return (1 + Tween.ease_out_bounce(2 * t - 1)) / 2