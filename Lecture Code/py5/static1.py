import py5

def setup():
    # Set the window size (width, height)
    py5.size(400, 400)
    py5.background(255) # White
    
    # Draw a circle: (x, y, diameter)
    py5.fill(255, 100, 100)
    py5.circle(200, 200, 210)
    
    # Draw a rectangle: (x, y, width, height)
    py5.fill(100, 150, 255)
    py5.rect(120, 115, 160, 170)
    

py5.run_sketch()
