import re

evidence = "File accessed: [[STAFF_SALARIES.PDF]] during session."

# Task: A "non-greedy" match (*?) stops at the first possible bracket.
print(re.findall(r'\[\[(.*?)\]\]', evidence))
