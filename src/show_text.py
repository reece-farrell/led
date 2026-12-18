import sys
from matrix_config import create_matrix
from font import FONT

CHAR_W = 6        # 5 pixels wide + 1 pixel gap
LINE_H = 9        # 7 pixels tall + 2 pixel gap
PANEL = 64
PER_LINE = PANEL // CHAR_W   # 10 characters per line


def draw_text(matrix, text, color=(255, 255, 255)):
    matrix.Clear()
    lines = [text[i:i + PER_LINE] for i in range(0, len(text), PER_LINE)]
    lines = lines[:PANEL // LINE_H]          # drop anything that won't fit

    total_h = len(lines) * LINE_H - 2
    y = (PANEL - total_h) // 2               # center vertically

    for line in lines:
        x = (PANEL - len(line) * CHAR_W + 1) // 2   # center horizontally
        for ch in line:
            glyph = FONT.get(ch, FONT['?'])         # unknown characters show as ?
            for row, bits in enumerate(glyph):
                for col, pixel in enumerate(bits):
                    if pixel == '#':
                        matrix.SetPixel(x + col, y + row, *color)
            x += CHAR_W
        y += LINE_H


matrix = create_matrix()
try:
    if len(sys.argv) > 1:
        draw_text(matrix, " ".join(sys.argv[1:]))
        input("Showing text. Press Enter to quit.")
    else:
        while True:
            text = input("Text to display (blank to quit): ")
            if text == "":
                break
            draw_text(matrix, text)
finally:
    matrix.Clear()