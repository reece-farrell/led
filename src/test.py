import time
from matrix_config import create_matrix

matrix = create_matrix()

try:
    for color in [(255, 0, 0), (0, 255, 0), (0, 0, 255)]:
        matrix.Fill(*color)
        time.sleep(1)
finally:
    matrix.Clear()


try:
    matrix.Fill(0, 0, 0)
    for x in range(64):
        matrix.SetPixel(x, 32, 255, 255, 255)   # white line across the middle
    time.sleep(5)
finally:
    matrix.Clear()