import re

evidence = "File accessed: [[STAFF_SALARIES.PDF]] during session."

# Task: A "greedy" match (*) grabs the biggest possible chunk.
print(re.findall(r'\[\[(.*)\]\]', evidence))
