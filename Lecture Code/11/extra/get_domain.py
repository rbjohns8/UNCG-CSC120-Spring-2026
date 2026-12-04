# The "URL Sanitizer" (Extracting Domains)
# Building on the "Double Split" and "Double Split Pattern" slides, this example shows how to bypass the protocol and subdomains to get just the main domain name.
# Teaching Point: Discuss how (?:...) acts as a non-capturing group (useful for "skipping" text) vs. standard parentheses for extraction.

import re

log_data = "Visit us at https://www.uncg.edu/cs or http://scholar.google.com"

# The pattern:
# Raw String: r
# Look for '://'
# Skip everything until a '.' (subdomains)
# Start extracting [ ( ) ] everything that isn't a '.' or '/' [^./]+
domains = re.findall(r'://(?:[^./]+\.)*([^./]+)\.', log_data)

# Output: ['uncg', 'google']
print(domains) 
