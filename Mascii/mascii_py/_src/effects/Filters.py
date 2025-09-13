from __future__ import annotations
import math
from typing import List, Tuple, Optional, Dict

Canvas = List[List[str]]

class Filters:
    @staticmethod
    def canvas_size(canvas: Canvas) -> Tuple[int, int]:
        h = len(canvas)
        w = len(canvas[0]) if h > 0 else 0
        return w, h

    @staticmethod
    def clone_canvas(canvas: Canvas) -> Canvas:
        return [row[:] for row in canvas]
    
    @staticmethod
    def normalize_canvas_input(c) -> Canvas:
        if not c:
            return []
        if isinstance(c[0], str):
            return [list(line) for line in c]
        return Filters.clone_canvas(c)

    @staticmethod
    def render_canvas(canvas: Canvas) -> str:
        return "\n".join("".join(row) for row in canvas)

    @staticmethod
    def charset_map(charset: str) -> Dict[str, float]:
        out = {}
        n = max(1, len(charset) - 1)
        for i, ch in enumerate(charset):
            out[ch] = i / n if n > 0 else 0.0
        return out

    @staticmethod
    def canvas_to_luminance(canvas: Canvas, charset: str = " .:-=+*#%@") -> List[List[float]]:
        cmap = Filters.charset_map(charset)
        w, h = Filters.canvas_size(canvas)
        mat = [[0.0] * w for _ in range(h)]
        default = 0.0
        if charset and charset[0] == " ":
            default = 0.0
        else:
            default = 0.5
        for y in range(h):
            for x in range(w):
                ch = canvas[y][x]
                mat[y][x] = cmap.get(ch, default)
        return mat

    @staticmethod
    def luminance_to_canvas(mat: List[List[float]], charset: str = " .:-=+*#%@") -> Canvas:
        h = len(mat)
        w = len(mat[0]) if h else 0
        out = [[" " for _ in range(w)] for _ in range(h)]
        n = len(charset)
        for y in range(h):
            for x in range(w):
                v = mat[y][x]
                if math.isnan(v):
                    idx = 0
                else:
                    v = max(0.0, min(1.0, v))
                    idx = int(v * (n - 1))
                out[y][x] = charset[idx]
        return out

    @staticmethod
    def make_gaussian_kernel(radius: int, sigma: Optional[float] = None) -> List[List[float]]:
        if radius <= 0:
            return [[1.0]]
        if sigma is None:
            sigma = max(0.3, radius / 2.0)
        size = radius * 2 + 1
        kernel = [[0.0] * size for _ in range(size)]
        sum_val = 0.0
        for i in range(size):
            for j in range(size):
                x = i - radius
                y = j - radius
                k = math.exp(-(x * x + y * y) / (2 * sigma * sigma))
                kernel[i][j] = k
                sum_val += k
        if sum_val != 0:
            for i in range(size):
                for j in range(size):
                    kernel[i][j] /= sum_val
        return kernel
    
    @staticmethod
    def convolve(mat: List[List[float]], kernel: List[List[float]], clamp: bool = True) -> List[List[float]]:
        h = len(mat)
        w = len(mat[0]) if h else 0
        kr = len(kernel) // 2
        kc = len(kernel[0]) // 2
        out = [[0.0] * w for _ in range(h)]
        for y in range(h):
            for x in range(w):
                acc = 0.0
                for ky in range(len(kernel)):
                    for kx in range(len(kernel[0])):
                        iy = y + (ky - kr)
                        ix = x + (kx - kc)
                        if 0 <= iy < h and 0 <= ix < w:
                            acc += mat[iy][ix] * kernel[ky][kx]
                out[y][x] = acc
        if clamp:
            for y in range(h):
                for x in range(w):
                    out[y][x] = max(0.0, min(1.0, out[y][x]))
        return out

    @staticmethod
    def blur(canvas: Canvas, radius: int = 1, charset: str = " .:-=+*#%@") -> Canvas:
        c = Filters.normalize_canvas_input(canvas)
        mat = Filters.canvas_to_luminance(c, charset)
        kernel = Filters.make_gaussian_kernel(radius)
        mat_blur = Filters.convolve(mat, kernel)
        return Filters.luminance_to_canvas(mat_blur, charset)

    @staticmethod
    def box_blur(canvas: Canvas, radius: int = 1, charset: str = " .:-=+*#%@") -> Canvas:
        c = Filters.normalize_canvas_input(canvas)
        mat = Filters.canvas_to_luminance(c, charset)
        h = len(mat)
        w = len(mat[0]) if h else 0
        out = [[0.0] * w for _ in range(h)]
        size = radius * 2 + 1
        for y in range(h):
            for x in range(w):
                s = 0.0
                cnt = 0
                for oy in range(-radius, radius + 1):
                    for ox in range(-radius, radius + 1):
                        iy = y + oy
                        ix = x + ox
                        if 0 <= iy < h and 0 <= ix < w:
                            s += mat[iy][ix]
                            cnt += 1
                out[y][x] = s / cnt if cnt else 0.0
        return Filters.luminance_to_canvas(out, charset)

    @staticmethod
    def sharpen(canvas: Canvas, amount: float = 1.0, radius: int = 1, charset: str = " .:-=+*#%@") -> Canvas:
        c = Filters.normalize_canvas_input(canvas)
        mat = Filters.canvas_to_luminance(c, charset)
        kernel = Filters.make_gaussian_kernel(radius)
        blurred = Filters.convolve(mat, kernel)
        h = len(mat)
        w = len(mat[0]) if h else 0
        out = [[0.0] * w for _ in range(h)]
        for y in range(h):
            for x in range(w):
                v = mat[y][x] + amount * (mat[y][x] - blurred[y][x])
                out[y][x] = max(0.0, min(1.0, v))
        return Filters.luminance_to_canvas(out, charset)

    @staticmethod
    def emboss(canvas: Canvas, strength: float = 1.0, charset: str = " .:-=+*#%@") -> Canvas:
        c = Filters.normalize_canvas_input(canvas)
        mat = Filters.canvas_to_luminance(c, charset)
        kernel = [
            [-2.0, -1.0, 0.0],
            [-1.0, 1.0, 1.0],
            [0.0, 1.0, 2.0]
        ]
        conv = Filters.convolve(mat, kernel, clamp=False)
        h = len(conv)
        w = len(conv[0]) if h else 0
        out = [[0.0] * w for _ in range(h)]
        a_min = min(min(row) for row in conv) if h else 0.0
        a_max = max(max(row) for row in conv) if h else 1.0
        span = a_max - a_min if (a_max - a_min) != 0 else 1.0
        for y in range(h):
            for x in range(w):
                v = (conv[y][x] - a_min) / span
                v = 0.5 + (v - 0.5) * strength
                out[y][x] = max(0.0, min(1.0, v))
        return Filters.luminance_to_canvas(out, charset)

    @staticmethod
    def sobel_edge(canvas: Canvas, charset: str = " .:-=+*#%@") -> Canvas:
        c = Filters.normalize_canvas_input(canvas)
        mat = Filters.canvas_to_luminance(c, charset)
        Gx = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]
        Gy = [[-1, -2, -1], [0, 0, 0], [1, 2, 1]]
        h = len(mat)
        w = len(mat[0]) if h else 0
        outm = [[0.0] * w for _ in range(h)]
        for y in range(h):
            for x in range(w):
                gx = 0.0
                gy = 0.0
                for ky in range(3):
                    for kx in range(3):
                        iy = y + ky - 1
                        ix = x + kx - 1
                        if 0 <= iy < h and 0 <= ix < w:
                            gx += mat[iy][ix] * Gx[ky][kx]
                            gy += mat[iy][ix] * Gy[ky][kx]
                mag = math.sqrt(gx * gx + gy * gy)
                outm[y][x] = mag
        mmin = min(min(row) for row in outm) if h else 0.0
        mmax = max(max(row) for row in outm) if h else 1.0
        span = mmax - mmin if (mmax - mmin) != 0 else 1.0
        for y in range(h):
            for x in range(w):
                outm[y][x] = (outm[y][x] - mmin) / span
        return Filters.luminance_to_canvas(outm, charset)

    @staticmethod
    def prewitt_edge(canvas: Canvas, charset: str = " .:-=+*#%@") -> Canvas:
        c = Filters.normalize_canvas_input(canvas)
        mat = Filters.canvas_to_luminance(c, charset)
        Gx = [[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]]
        Gy = [[-1, -1, -1], [0, 0, 0], [1, 1, 1]]
        h = len(mat)
        w = len(mat[0]) if h else 0
        outm = [[0.0] * w for _ in range(h)]
        for y in range(h):
            for x in range(w):
                gx = gy = 0.0
                for ky in range(3):
                    for kx in range(3):
                        iy = y + ky - 1
                        ix = x + kx - 1
                        if 0 <= iy < h and 0 <= ix < w:
                            gx += mat[iy][ix] * Gx[ky][kx]
                            gy += mat[iy][ix] * Gy[ky][kx]
                outm[y][x] = math.sqrt(gx * gx + gy * gy)
        mmin = min(min(row) for row in outm) if h else 0.0
        mmax = max(max(row) for row in outm) if h else 1.0
        span = mmax - mmin if (mmax - mmin) != 0 else 1.0
        for y in range(h):
            for x in range(w):
                outm[y][x] = (outm[y][x] - mmin) / span
        return Filters.luminance_to_canvas(outm, charset)

    @staticmethod
    def dither_floyd_steinberg(canvas: Canvas, charset: str = " .:-=+*#%@") -> Canvas:
        c = Filters.normalize_canvas_input(canvas)
        mat = Filters.canvas_to_luminance(c, charset)
        h = len(mat)
        w = len(mat[0]) if h else 0
        n_levels = len(charset)
        out = [[0.0] * w for _ in range(h)]

        for y in range(h):
            for x in range(w):
                old = mat[y][x]
                idx = int(round(old * (n_levels - 1)))
                newv = idx / (n_levels - 1) if n_levels > 1 else 0.0
                out[y][x] = newv
                err = old - newv
                if x + 1 < w:
                    mat[y][x + 1] += err * 7 / 16
                if x - 1 >= 0 and y + 1 < h:
                    mat[y + 1][x - 1] += err * 3 / 16
                if y + 1 < h:
                    mat[y + 1][x] += err * 5 / 16
                if x + 1 < w and y + 1 < h:
                    mat[y + 1][x + 1] += err * 1 / 16
        return Filters.luminance_to_canvas(out, charset)

    @staticmethod
    def wave_distort(canvas: Canvas, amplitude: float = 2.0, wavelength: float = 8.0,
                    axis: str = "x", phase: float = 0.0, charset: str = " .:-=+*#%@") -> Canvas:
        c = Filters.normalize_canvas_input(canvas)
        w, h = Filters.canvas_size(c)
        out = [[" " for _ in range(w)] for _ in range(h)]
        if axis == "x":
            for y in range(h):
                offset = int(math.sin((y / wavelength) + phase) * amplitude)
                for x in range(w):
                    nx = x + offset
                    if 0 <= nx < w:
                        out[y][nx] = c[y][x]
        else:
            for x in range(w):
                offset = int(math.sin((x / wavelength) + phase) * amplitude)
                for y in range(h):
                    ny = y + offset
                    if 0 <= ny < h:
                        out[ny][x] = c[y][x]
        return out

    @staticmethod
    def ripple(canvas: Canvas, cx: Optional[int] = None, cy: Optional[int] = None,
            amplitude: float = 3.0, wavelength: float = 10.0, phase: float = 0.0) -> Canvas:
        c = Filters.normalize_canvas_input(canvas)
        w, h = Filters.canvas_size(c)
        if cx is None:
            cx = w // 2
        if cy is None:
            cy = h // 2
        out = [[" " for _ in range(w)] for _ in range(h)]
        for y in range(h):
            for x in range(w):
                dx = x - cx
                dy = y - cy
                r = math.sqrt(dx * dx + dy * dy) + 1e-9
                offset = int(math.sin(r / wavelength + phase) * amplitude)
                nx = int(cx + dx + (dx / r) * offset)
                ny = int(cy + dy + (dy / r) * offset)
                if 0 <= nx < w and 0 <= ny < h:
                    out[ny][nx] = c[y][x]
        return out

    @staticmethod
    def shear(canvas: Canvas, factor_x: float = 0.0, factor_y: float = 0.0) -> Canvas:
        c = Filters.normalize_canvas_input(canvas)
        w, h = Filters.canvas_size(c)
        out = [[" " for _ in range(w)] for _ in range(h)]
        for y in range(h):
            for x in range(w):
                nx = int(x + factor_x * y)
                ny = int(y + factor_y * x)
                if 0 <= nx < w and 0 <= ny < h:
                    out[ny][nx] = c[y][x]
        return out

    @staticmethod
    def twirl(canvas: Canvas, cx: Optional[int] = None, cy: Optional[int] = None, strength: float = 2.0) -> Canvas:
        c = Filters.normalize_canvas_input(canvas)
        w, h = Filters.canvas_size(c)
        if cx is None:
            cx = w // 2
        if cy is None:
            cy = h // 2
        out = [[" " for _ in range(w)] for _ in range(h)]
        max_r = math.hypot(max(cx, w - cx), max(cy, h - cy))
        for y in range(h):
            for x in range(w):
                dx = x - cx
                dy = y - cy
                r = math.hypot(dx, dy)
                if r == 0:
                    out[y][x] = c[y][x]
                    continue
                angle = strength * (max_r - r) / max_r
                s = math.sin(angle)
                co = math.cos(angle)
                nx = int(cx + dx * co - dy * s)
                ny = int(cy + dx * s + dy * co)
                if 0 <= nx < w and 0 <= ny < h:
                    out[ny][nx] = c[y][x]
        return out

    @staticmethod
    def scanlines(canvas: Canvas, strength: float = 0.5, charset: str = " .:-=+*#%@") -> Canvas:
        c = Filters.normalize_canvas_input(canvas)
        mat = Filters.canvas_to_luminance(c, charset)
        w, h = Filters.canvas_size(c)
        for y in range(h):
            if y % 2 == 0:
                for x in range(w):
                    mat[y][x] = max(0.0, mat[y][x] * (1.0 - strength))
        return Filters.luminance_to_canvas(mat, charset)

    @staticmethod
    def palette_swap(canvas: Canvas, mapping: Dict[str, str]) -> Canvas:
        c = Filters.normalize_canvas_input(canvas)
        w, h = Filters.canvas_size(c)
        out = [[" " for _ in range(w)] for _ in range(h)]
        for y in range(h):
            for x in range(w):
                out[y][x] = mapping.get(c[y][x], c[y][x])
        return out

    @staticmethod
    def alpha_blend(top: Canvas, bottom: Canvas, alpha: float = 0.5, charset: str = " .:-=+*#%@") -> Canvas:
        t = Filters.normalize_canvas_input(top)
        b = Filters.normalize_canvas_input(bottom)
        w1, h1 = Filters.canvas_size(t)
        w2, h2 = Filters.canvas_size(b)
        w, h = min(w1, w2), min(h1, h2)
        mt = Filters.canvas_to_luminance(t, charset)
        mb = Filters.canvas_to_luminance(b, charset)
        out = [[0.0] * w for _ in range(h)]
        for y in range(h):
            for x in range(w):
                out[y][x] = max(0.0, min(1.0, mt[y][x] * alpha + mb[y][x] * (1.0 - alpha)))
        return Filters.luminance_to_canvas(out, charset)

    @staticmethod
    def motion_blur(canvas: Canvas, direction: Tuple[int, int] = (1, 0), length: int = 6, charset: str = " .:-=+*#%@") -> Canvas:
        c = Filters.normalize_canvas_input(canvas)
        mat = Filters.canvas_to_luminance(c, charset)
        w, h = Filters.canvas_size(c)
        out = [[0.0] * w for _ in range(h)]
        dx, dy = direction
        for y in range(h):
            for x in range(w):
                s = 0.0
                cnt = 0
                for i in range(length):
                    ix = x - i * dx
                    iy = y - i * dy
                    if 0 <= ix < w and 0 <= iy < h:
                        s += mat[iy][ix]
                        cnt += 1
                out[y][x] = s / cnt if cnt else mat[y][x]
        return Filters.luminance_to_canvas(out, charset)

    @staticmethod
    def outline(canvas: Canvas, charset: str = " .:-=+*#%@") -> Canvas:
        c = Filters.normalize_canvas_input(canvas)
        edges = Filters.sobel_edge(c, charset=charset)
        w, h = Filters.canvas_size(edges)
        mat = Filters.canvas_to_luminance(edges, charset)
        out = [[" " for _ in range(w)] for _ in range(h)]
        threshold = 0.5
        for y in range(h):
            for x in range(w):
                if mat[y][x] > threshold:
                    out[y][x] = charset[-1]
        return out

    @staticmethod
    def invert(canvas: Canvas, charset: str = " .:-=+*#%@") -> Canvas:
        c = Filters.normalize_canvas_input(canvas)
        mat = Filters.canvas_to_luminance(c, charset)
        h = len(mat)
        w = len(mat[0]) if h else 0
        for y in range(h):
            for x in range(w):
                mat[y][x] = 1.0 - mat[y][x]
        return Filters.luminance_to_canvas(mat, charset)

    @staticmethod
    def threshold(canvas: Canvas, level: float = 0.5, charset: str = " .:-=+*#%@") -> Canvas:
        c = Filters.normalize_canvas_input(canvas)
        mat = Filters.canvas_to_luminance(c, charset)
        h = len(mat)
        w = len(mat[0]) if h else 0
        out = [[" " for _ in range(w)] for _ in range(h)]
        for y in range(h):
            for x in range(w):
                out[y][x] = charset[-1] if mat[y][x] >= level else charset[0]
        return out

    @staticmethod
    def posterize(canvas: Canvas, levels: int = 4, charset: str = " .:-=+*#%@") -> Canvas:
        c = Filters.normalize_canvas_input(canvas)
        mat = Filters.canvas_to_luminance(c, charset)
        h = len(mat)
        w = len(mat[0]) if h else 0
        out = [[" " for _ in range(w)] for _ in range(h)]
        for y in range(h):
            for x in range(w):
                v = mat[y][x]
                idx = int((v * levels))
                idx = min(levels - 1, max(0, idx))
                char_idx = int((idx / (levels - 1)) * (len(charset) - 1))
                out[y][x] = charset[char_idx]
        return out