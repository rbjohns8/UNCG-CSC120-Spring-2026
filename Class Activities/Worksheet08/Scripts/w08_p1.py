import re

evidence = "Connection from: admin_office@uncg.edu via port 443"

# Task: Find the email address
print(re.findall(r'\S+@\S+', evidence))
