import re

evidence = "[2026-04-09 14:05:01] SYSTEM: Server boot initiated."

# Task: Use parentheses () to extract ONLY the hour (the two digits before the colon)
print(re.findall(r' ([0-9]+):', evidence))
