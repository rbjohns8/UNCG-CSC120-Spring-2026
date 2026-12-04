import py5

time = 0

def setup():
    py5.size(800, 400)
    py5.stroke(255)
    py5.no_fill()

def draw():
    global time
    py5.background(20, 30, 50)
    
    py5.begin_shape()
    for x in range(0, py5.width + 10, 10):
        # Calculate y using a sine wave
        # Move the wave over time by adding 'time'
        y = py5.height / 2 + py5.sin(x * 0.01 + time) * 100
        py5.vertex(x, y)
    py5.end_shape()
    
    time += 0.05

py5.run_sketch()
