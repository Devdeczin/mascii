import os
import math
import tempfile
from pathlib import Path

try:
    from moviepy import VideoFileClip
    _HAS_MOVIEPY = True
except Exception:
    VideoFileClip = None
    _HAS_MOVIEPY = False

try:
    from PIL import Image
    _HAS_PIL = True
except Exception:
    Image = None
    _HAS_PIL = False

try:
    import numpy as np
    _HAS_NUMPY = True
except Exception:
    np = None
    _HAS_NUMPY = False

try:
    from scipy import signal
    _HAS_SCIPY = True
except Exception:
    signal = None
    _HAS_SCIPY = False

try:
    import soundfile as sf
    _HAS_SOUNDFILE = True
except Exception:
    sf = None
    _HAS_SOUNDFILE = False


# -------------------------
# Helpers
# -------------------------
def _ensure_numpy():
    if not _HAS_NUMPY:
        raise RuntimeError("Numpy is required. Install with: pip install numpy")

def _ensure_pil():
    if not _HAS_PIL:
        raise RuntimeError("Pillow (PIL) is required. Install with: pip install pillow")

def _ensure_moviepy():
    if not _HAS_MOVIEPY:
        raise RuntimeError("moviepy is required. Install with: pip install moviepy and ensure ffmpeg is available in PATH")

def _normalize_charset(charset: str):
    seen = set()
    out = []
    for c in charset:
        if c not in seen:
            seen.add(c)
            out.append(c)
    return "".join(out)


def _map_pixels_to_chars(pixels, charset):
    charset = _normalize_charset(charset)
    n = len(charset)
    if _HAS_NUMPY and isinstance(pixels, np.ndarray):
        idx = (pixels / 255.0 * (n - 1)).astype(int)
        rows = ["".join([charset[i] for i in row]) for row in idx]
        return rows
    else:
        rows = []
        for row in pixels:
            s = ""
            for p in row:
                i = int((p / 255.0) * (n - 1))
                s += charset[i]
            rows.append(s)
        return rows


class VideoToASCII:
    @staticmethod
    def video_to_ascii_frames(video_path: str,
                              width: int = 80,
                              height: int = 40,
                              charset: str = " .:-=+*#%@",
                              fps: float = None,
                              max_frames: int = None,
                              out_dir: str = None):
        _ensure_moviepy()
        _ensure_pil()
        _ensure_numpy()

        clip = VideoFileClip(video_path)
        src_fps = clip.fps or 24
        target_fps = fps or src_fps

        duration = clip.duration
        total_frames = int(duration * target_fps)
        if max_frames:
            total_frames = min(total_frames, int(max_frames))

        frames = []
        if out_dir:
            Path(out_dir).mkdir(parents=True, exist_ok=True)

        for i in range(total_frames):
            t = i / target_fps
            try:
                frame = clip.get_frame(t)
            except Exception:
                break
            img = Image.fromarray(frame.astype('uint8'), 'RGB')
            img = img.convert('L')
            img = img.resize((width, height), resample=Image.BILINEAR)
            arr = np.array(img)
            rows = _map_pixels_to_chars(arr, charset)
            frames.append(rows)
            if out_dir:
                with open(Path(out_dir) / f"frame_{i:05d}.txt", "w", encoding="utf-8") as f:
                    f.write("\n".join(rows))
        clip.reader.close()
        clip.audio = None
        return frames

class AudioToASCII:
    @staticmethod
    def _read_audio(audio_path):
        _ensure_numpy()
        if _HAS_SOUNDFILE:
            data, sr = sf.read(audio_path, always_2d=False)
            arr = np.array(data, dtype=np.float32)
            if arr.ndim == 2:
                arr = arr.mean(axis=1)
            if arr.dtype != np.float32:
                maxv = np.max(np.abs(arr)) or 1.0
                arr = arr.astype(np.float32) / maxv
            return arr, sr
        else:
            raise RuntimeError("soundfile is required to read audio files. Install with: pip install soundfile")

    @staticmethod
    def audio_to_waveform_ascii(audio_path: str,
                                width: int = 80,
                                height: int = 20,
                                charset: str = " .:-=+*#%@",
                                seconds_window: float = None):
        _ensure_numpy()
        samples, sr = AudioToASCII._read_audio(audio_path)
        if seconds_window:
            samples = samples[:int(seconds_window * sr)]

        total = len(samples)
        if total == 0:
            return [" " * width for _ in range(height)]

        block = max(1, total // width)
        values = []
        for i in range(0, total, block):
            seg = samples[i:i+block]
            values.append(float(np.mean(np.abs(seg))))
        values = np.array(values[:width])
        if values.max() > 0:
            values = values / values.max()
        else:
            values = values

        rows = [[" "]*width for _ in range(height)]
        mid = height // 2
        for x, v in enumerate(values):
            h = int(v * (height//2 - 1))
            for yy in range(mid - h, mid + h + 1):
                if 0 <= yy < height:
                    rows[yy][x] = charset[-1]
        return ["".join(r) for r in rows]

    @staticmethod
    def audio_to_spectrogram_ascii(audio_path: str,
                                   width: int = 80,
                                   height: int = 40,
                                   charset: str = " .:-=+*#%@",
                                   nperseg: int = 1024,
                                   noverlap: int = 512,
                                   freq_limit: tuple = None):
        _ensure_numpy()
        if not _HAS_SCIPY:
            raise RuntimeError("scipy is required for spectrogram. Install with: pip install scipy")
        samples, sr = AudioToASCII._read_audio(audio_path)
        freqs, times, Sxx = signal.spectrogram(samples, fs=sr, nperseg=nperseg, noverlap=noverlap)
        S = np.log1p(Sxx)

        if freq_limit:
            fmin, fmax = freq_limit
            mask = (freqs >= fmin) & (freqs <= fmax)
            S = S[mask, :]
        else:
            S = S

        freq_bins, time_bins = S.shape
        rows = []
        for r in range(height):
            start = int(r * freq_bins / height)
            end = int((r+1) * freq_bins / height)
            if end <= start:
                end = start + 1
            band = S[start:end, :]
            row_vals = band.mean(axis=0)
            if _HAS_NUMPY:
                indices = np.linspace(0, len(row_vals)-1, num=width).astype(int)
                sampled = row_vals[indices]
            else:
                step = max(1, len(row_vals)//width)
                sampled = [row_vals[i] for i in range(0, len(row_vals), step)][:width]

            rows.append(sampled)

        Smat = np.array(rows)
        Smin, Smax = Smat.min(), Smat.max()
        if Smax - Smin > 1e-9:
            norm = (Smat - Smin) / (Smax - Smin) * 255.0
        else:
            norm = np.clip(Smat, 0, 255)

        norm = np.flipud(norm)
        return _map_pixels_to_chars(norm.astype(int), charset)