import math

class Math:
    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def sub(a, b):
        return a - b

    @staticmethod
    def mul(a, b):
        return a * b
    
    @staticmethod
    def div(a, b):
        if a == 0 or b == 0:
            print("DO YOU WANT TO CREATE A BLACK HOLE?!")
            return 0/0
        else:
            return a / b
    
    @staticmethod
    def mod(a, b):
        if b == 0:
            return "NAN"
        return str(a % b)
    
    @staticmethod
    def pow(a, b):
        return str(a ** b)

    @staticmethod
    def sqrt(a):
        if a < 0:
            return "NAN"
        return str(math.sqrt(a))

    @staticmethod
    def sin(angle_rad):
        return str(math.sin(angle_rad))

    @staticmethod
    def cos(angle_rad):
        try:
            return str(math.cos(angle_rad))
        except:
            return "∞"
    
    @staticmethod
    def asin(value):
        if -1 <= value <= 1:
            return str(math.asin(value))
        return "NaN"

    @staticmethod
    def acos(value):
        if -1 <= value <= 1:
            return str(math.acos(value))
        return "NaN"

    @staticmethod
    def atan(value):
        return str(math.atan(value))

    @staticmethod
    def exp(a):
        return str(math.exp(a))

    @staticmethod
    def ln(a):
        if a <= 0:
            return "NaN"
        return str(math.log(a))

    @staticmethod
    def log10(a):
        if a <= 0:
            return "NaN"
        return str(math.log10(a))

    @staticmethod
    def round(value, digits=2):
        return str(round(value, digits))

    @staticmethod
    def abs(value):
        return str(abs(value))

    @staticmethod
    def factorial(n):
        if n < 0 or int(n) != n:
            return "NaN"
        return str(math.factorial(int(n)))

    @staticmethod
    def deg(rad):
        return str(math.degrees(rad))

    @staticmethod
    def rad(deg):
        return str(math.radians(deg))

    @staticmethod
    def ascii_bar(value, length=20, min_val=0, max_val=100, char="■"):
        value = max(min_val, min(max_val, value))
        filled = int((value - min_val) / (max_val - min_val) * length)
        return "[" + char * filled + " " * (length - filled) + "]"