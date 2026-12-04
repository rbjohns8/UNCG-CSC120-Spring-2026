# Advanced Log Parsing: Status Codes & Latency
# This code example is a great follow-up to the X-DSPAM-Confidence example. It demonstrates extracting multiple specific types of data (numerical and categorical) from a single line.
# Teaching Point: Highlight the use of the escape character \ for the literal period and the $ anchor to ensure we are looking at the end of the line.

import re

line = "192.168.1.1 - - [07/Apr/2026] 'GET /index.html' 200 452 0.015s"

# Extracting the Status Code (3 digits) 
# and Latency (decimal before 's')
# [0-9]+ matches one or more digits
# \. matches a literal period
data = re.findall(r' ([0-9]{3}) .* ([0-9.]+)s$', line)

# Output: [('200', '0.015')]
print(data) 
