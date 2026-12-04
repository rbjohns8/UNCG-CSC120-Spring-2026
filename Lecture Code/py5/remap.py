import py5

def setup():
    py5.size(500, 500)
    py5.background(0)
    
def draw():
    color = py5.remap(py5.mouse_y, 0, py5.height, 0, 255)
    py5.background(color)
    
py5.run_sketch()
