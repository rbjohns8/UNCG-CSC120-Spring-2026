# The "Interactive Debugger" (Spot the Errors)
# Non-majors often struggle with syntax. You can put this on the board and ask them why it won't run or why it produces a TypeError.

# What to highlight on the board:
# Missing Colon: Point out that the def line must end with a colon :.
# Indentation: The print statement must be indented to be part of the function.
# Argument Mismatch: We defined one parameter (name), so we must provide one argument when calling it.

def greet(name)
print("Hello" + name)

greet()
