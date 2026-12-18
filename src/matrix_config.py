from rgbmatrix import RGBMatrix, RGBMatrixOptions

def create_matrix():
    options = RGBMatrixOptions()
    options.rows = 64
    options.cols = 64
    options.chain_length = 1
    options.hardware_mapping = 'regular'
    options.gpio_slowdown = 4
    return RGBMatrix(options=options)