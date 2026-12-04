import py5

def setup():
    py5.size(400, 400)
    py5.fill(255, 0, 0)

def draw():
    py5.background(240)
    py5.circle(py5.mouse_x, py5.mouse_y, 50)

py5.run_sketch()
