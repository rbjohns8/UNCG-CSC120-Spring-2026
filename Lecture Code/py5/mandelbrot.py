import py5

def setup():
    py5.size(600, 400)
    py5.no_loop() # We only need to draw this once

def draw():
    # Set the range of the complex plane we want to see
    w = 4.0
    h = (w * py5.height) / py5.width
    xmin, ymin = -2.0, -1.2
    
    py5.load_pixels()
    
    # Loop through every pixel on the screen
    for x in range(py5.width):
        for y in range(py5.height):
            # Map pixel position to the complex plane
            a = py5.remap(x, 0, py5.width, xmin, xmin + w)
            b = py5.remap(y, 0, py5.height, ymin, ymin + h)
            
            ca, cb = a, b
            n = 0
            # The "Wild" Loop: Infinite complexity from a simple square
            while n < 100:
                aa, bb = a * a, b * b
                if aa + bb > 4.0:
                    break
                twoab = 2.0 * a * b
                a = aa - bb + ca
                b = twoab + cb
                n += 1
            
            # Color the pixel based on how many iterations it survived
            if n == 100:
                py5.pixels[y * py5.width + x] = py5.color(0)
            else:
                py5.pixels[y * py5.width + x] = py5.color(n * 15 % 255, 100, 255)
                
    py5.update_pixels()

py5.run_sketch()
