import py5

def setup():
    py5.size(600, 400)
    py5.background(0)

def draw():
    # Tip: Don't call py5.background() here if you want a "paint" effect!
    
    # Map mouse position to color
    # red = mouse_x, green = mouse_y
    py5.stroke(py5.mouse_x % 255, py5.mouse_y % 255, 200)
    py5.stroke_weight(5)
    
    # Draw line from previous mouse position to current
    py5.line(py5.pmouse_x, py5.pmouse_y, py5.mouse_x, py5.mouse_y)

py5.run_sketch()
