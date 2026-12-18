from rgbmatrix import RGBMatrix, RGBMatrixOptions
import time

options = RGBMatrixOptions()
options.rows = 64
options.cols = 64
options.chain_length = 1
options.hardware_mapping = 'adafruit-hat-pwm'
options.gpio_slowdown = 4

matrix = RGBMatrix(options=options)

try:
    for color in [(255, 0, 0), (0, 255, 0), (0, 0, 255)]:
        matrix.Fill(*color)
        time.sleep(1)
finally:
    matrix.Clear()