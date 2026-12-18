import os
import queue
import threading
import time
from PIL import Image, ImageSequence
from matrix_config import create_matrix
from font import FONT

PANEL = 64
FOLDERS = [os.path.expanduser("~/led/logos_64"), os.path.expanduser("~/led/images")]
EXTS = (".png", ".gif", ".webp", ".jpg", ".jpeg")


def prepare(frame):
    frame = frame.convert("RGBA")
    frame.thumbnail((PANEL, PANEL))
    canvas = Image.new("RGB", (PANEL, PANEL), (0, 0, 0))
    canvas.paste(frame, ((PANEL - frame.width) // 2, (PANEL - frame.height) // 2), frame)
    return canvas


def load_image(path):
    img = Image.open(path)
    frames = []
    for frame in ImageSequence.Iterator(img):
        delay = max(frame.info.get("duration", 100) / 1000.0, 0.02)
        frames.append((prepare(frame), delay))
    return frames


def text_frames(text, per_line=10, char_w=6, line_h=9):
    img = Image.new("RGB", (PANEL, PANEL), (0, 0, 0))
    px = img.load()
    lines = [text[i:i + per_line] for i in range(0, len(text), per_line)][:7]
    y = (PANEL - (len(lines) * line_h - 2)) // 2
    for line in lines:
        x = (PANEL - len(line) * char_w + 1) // 2
        for ch in line:
            for r, bits in enumerate(FONT.get(ch, FONT["?"])):
                for c, bit in enumerate(bits):
                    if bit == "#":
                        px[x + c, y + r] = (255, 255, 255)
            x += char_w
        y += line_h
    return [(img, 0.5)]


# Build the list of screens: (name, function that returns frames)
screens = []
for folder in FOLDERS:
    if os.path.isdir(folder):
        for name in sorted(os.listdir(folder)):
            if name.lower().endswith(EXTS):
                path = os.path.join(folder, name)
                screens.append((name, lambda p=path: load_image(p)))

if not screens:
    screens.append(("welcome", lambda: text_frames("Hello")))

commands = queue.Queue()

print("Looking in:", FOLDERS)
print("Found", len(screens), "screens")

def read_input():
    while True:
        try:
            commands.put(input().strip())
        except EOFError:
            commands.put("q")
            return


def print_menu():
    print("\nScreens:")
    for i, (name, _) in enumerate(screens):
        print(f"  {i}: {name}")
    print("Commands: Enter/n = next, p = previous, a number = jump,")
    print("          t your text = show text, l = list, q = quit\n")


threading.Thread(target=read_input, daemon=True).start()

matrix = create_matrix()
canvas = matrix.CreateFrameCanvas()

index = 0
frames = screens[index][1]()
frame_i = 0
running = True
print_menu()

try:
    while running:
        changed = False
        while not commands.empty():
            cmd = commands.get()
            if cmd in ("", "n"):
                index = (index + 1) % len(screens)
                changed = True
            elif cmd == "p":
                index = (index - 1) % len(screens)
                changed = True
            elif cmd.isdigit() and int(cmd) < len(screens):
                index = int(cmd)
                changed = True
            elif cmd.startswith("t "):
                text = cmd[2:]
                screens.append((f"text: {text}", lambda t=text: text_frames(t)))
                index = len(screens) - 1
                changed = True
            elif cmd == "l":
                print_menu()
            elif cmd == "q":
                running = False
        if not running:
            break
        if changed:
            frames = screens[index][1]()
            frame_i = 0
            print("Showing:", screens[index][0])
        image, delay = frames[frame_i % len(frames)]
        canvas.SetImage(image)
        canvas = matrix.SwapOnVSync(canvas)
        frame_i += 1
        time.sleep(delay)
except KeyboardInterrupt:
    pass
finally:
    matrix.Clear()