# The "Library" Approach (Breaking up Complexity)
# If a task is too long or complex, your slides suggest breaking it into "logical chunks". You can demonstrate this by making a "converter" library.

# Board Lesson:
# Type Conversions: Remind them that Python handles math automatically, but functions like int() or float() are built-in versions of what we just built.
#Local Variables: Explain that temp_c only exists inside the weather_advice function.

def to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

def weather_advice(temp_c):
    if temp_c < 10:
        return "Wear a coat!"
    else:
        return "Enjoy the day!"

# Combining them
current_f = 45
current_c = to_celsius(current_f)
print(weather_advice(current_c))
