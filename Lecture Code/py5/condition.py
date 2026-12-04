import py5

def setup():
    py5.size(600, 400)
    py5.background(0)
    py5.fill(0, 255, 0)
    
def draw():
    if py5.is_mouse_pressed:
        py5.fill(255, 0, 0) # Red if clicking
    else:
        py5.fill(0, 255, 0) # Green if not
        
    # This draws a circle that follows your mouse
    py5.circle(py5.mouse_x, py5.mouse_y, 50)

py5.run_sketch()
