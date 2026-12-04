import re

evidence = "User account balance updated by $1250.50 today."

# Task: The '$' usually means 'end of line'. We must 'escape' it with a backslash.
print(re.findall(r'', evidence))
