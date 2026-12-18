import sys
import time
from matrix_config import create_matrix
from font import FONT

# this is a file to display hello on the matirx



def draw_text(matrix, text, x, y, color=(255, 255, 255)):
    for ch in text.upper():
        glyph = FONT.get(ch, FONT[' '])   # unknown letters show as blank
        for row, line in enumerate(glyph):
            for col, pixel in enumerate(line):
                if pixel == '#':
                    matrix.SetPixel(x + col, y + row, *color)
        x += 6   # 5 pixels wide + 1 pixel gap

text = sys.argv[1] if len(sys.argv) > 1 else "HELLO"

matrix = create_matrix()
try:
    matrix.Clear()
    draw_text(matrix, text, 2, 28)
    time.sleep(5)
finally:
    matrix.Clear()