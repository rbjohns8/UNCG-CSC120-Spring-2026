import py5

def setup():
    py5.size(500, 500)
    py5.background(20)
    py5.no_fill()
    py5.stroke(0, 255, 0)

def draw():
    py5.background(20) # Clear frame
    
    # Use a loop to draw 10 concentric circles
    for i in range(1, 11):
        radius = i * 20
        # Add some wiggle based on mouse position
        offset = py5.mouse_x / 10
        py5.circle(250, 250, radius + offset)

py5.run_sketch()
