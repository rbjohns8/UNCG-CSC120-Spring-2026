import py5
import random

def setup():
    py5.size(500, 500)
    py5.background(255)
    py5.stroke_weight(2)
    
    spacing = 20
    for x in range(spacing, py5.width, spacing):
        for y in range(spacing, py5.height, spacing):
            # 50/50 chance to tilt left or right
            if random.random() > 0.5:
                py5.line(x, y, x + spacing, y + spacing)
            else:
                py5.line(x + spacing, y, x, y + spacing)

py5.run_sketch()
