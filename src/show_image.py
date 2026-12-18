import sys
import time
from PIL import Image, ImageSequence
from matrix_config import create_matrix

if len(sys.argv) < 2:
    print("Usage: sudo python3 show_image.py path/to/file.webp")
    sys.exit(1)

PANEL = 64

def prepare(frame):
    frame = frame.convert("RGBA")
    frame.thumbnail((PANEL, PANEL))              # shrink to fit, keep aspect ratio
    canvas = Image.new("RGB", (PANEL, PANEL), (0, 0, 0))
    x = (PANEL - frame.width) // 2               # center it
    y = (PANEL - frame.height) // 2
    canvas.paste(frame, (x, y), frame)           # transparent areas stay black
    return canvas

img = Image.open(sys.argv[1])

# Prepare every frame once, up front, so playback is smooth
frames = []
for frame in ImageSequence.Iterator(img):
    delay = frame.info.get("duration", 100) / 1000.0   # milliseconds to seconds
    frames.append((prepare(frame), max(delay, 0.02)))

print(f"Loaded {len(frames)} frame(s). Press Ctrl+C to stop.")

matrix = create_matrix()
canvas = matrix.CreateFrameCanvas()

try:
    while True:
        for image, delay in frames:
            canvas.SetImage(image)
            canvas = matrix.SwapOnVSync(canvas)
            time.sleep(delay)
        if len(frames) == 1:
            time.sleep(1)    # still image: don't spin the CPU
except KeyboardInterrupt:
    pass
finally:
    matrix.Clear()