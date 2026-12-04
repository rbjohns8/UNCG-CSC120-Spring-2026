import re

# Write the following string on the board:    
text = "Contact help@uncg.edu or support@google.com for assistance."

# Write a single re.findall() statement that extracts only the username (the part before the '@') but only for '.edu' addresses.

# Solution:
result = re.findall(r'(\S+)@\S+\.edu', text)
print(result)
