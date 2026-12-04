import py5

def setup():
    py5.size(600, 400)
    py5.background(0)
    py5.no_stroke()

def draw():
    # Create the "trail" effect
    py5.fill(0, 0, 0, 10) # Black with 10/255 opacity
    py5.rect(0, 0, py5.width, py5.height)
    
    # Draw the circle at mouse position
    py5.fill(0, 255, 200)
    py5.circle(py5.mouse_x, py5.mouse_y, 30)

py5.run_sketch()
