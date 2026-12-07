"""
Write frames straight into an MP4 with ffmpeg.

LEARN: instead of saving hundreds of PNGs and stitching them together later,
each frame's pixels are piped directly into ffmpeg as they're drawn.
"""
import subprocess


class VideoWriter:
    def __init__(self, path, size, fps=24, crf=20, vf=None):
        w, h = size
        self.proc = subprocess.Popen(
            ["ffmpeg", "-y", "-loglevel", "error",
             "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(fps), "-i", "-",
             *(["-vf", vf] if vf else []),
             "-c:v", "libx264", "-preset", "veryfast", "-crf", str(crf),
             "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(path)],
            stdin=subprocess.PIPE)

    def add(self, rgb):
        self.proc.stdin.write(rgb.tobytes())

    def close(self):
        self.proc.stdin.close()
        self.proc.wait()
