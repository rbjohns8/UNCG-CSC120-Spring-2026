# The "Weather Reporter" (With Parameters)
# This demonstrates how parameters act as "handles" to make a function flexible.
# Concept: The arguments ('Greensboro', 85) are passed into the parameters (city, temp).
# Board Tip: Use different colored markers to trace how 'Greensboro' travels into the city variable.

def report_weather(city, temp):
    if temp > 80:
        print('It is hot in', city)
    else:
        print('It is nice in', city)

report_weather('Greensboro', 85)
report_weather('Chicago', 50)
