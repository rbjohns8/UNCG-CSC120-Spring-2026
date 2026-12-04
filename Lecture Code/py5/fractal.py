import py5

def setup():
    py5.size(600, 400)

def draw():
    py5.background(255)
    # Move the "pen" to the bottom center to start the trunk
    py5.translate(py5.width / 2, py5.height)
    # Draw the first branch (the trunk)
    draw_branch(100)

def draw_branch(length):
    # Base Case: Stop drawing if the branch is too short
    if length > 5:
        py5.line(0, 0, 0, -length) # Draw up (negative Y)
        py5.translate(0, -length)  # Move to the end of the branch
        
        # Draw the right branch
        py5.push_matrix()          # Save current position
        py5.rotate(py5.radians(30)) # Tilt right
        draw_branch(length * 0.7)  # Call itself with shorter length
        py5.pop_matrix()           # Go back to the split point
        
        # Draw the left branch
        py5.push_matrix()
        py5.rotate(py5.radians(-30)) # Tilt left
        draw_branch(length * 0.7)
        py5.pop_matrix()

py5.run_sketch()
