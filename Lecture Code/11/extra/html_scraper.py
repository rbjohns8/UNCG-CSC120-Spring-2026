# The "Greedy vs. Non-Greedy" HTML Scraping
# Since your slides introduce the ? character for "chilling out" repeat codes, this example provides a visual "A/B test" for your students.
# Teaching Point: Explain how the *? operator stops at the first possible match rather than the last.

import re

html_snippet = "<b>CS Dept</b> at <b>UNCG</b>"

# Greedy: Matches from the first <b> to the very last </b>
greedy = re.findall(r'<b>.*</b>', html_snippet)
# Output: ['<b>CS Dept</b> at <b>UNCG</b>']
print(greedy)

# Non-Greedy: Matches each tag individually
non_greedy = re.findall(r'<b>.*?</b>', html_snippet)
# Output: ['<b>CS Dept</b>', '<b>UNCG</b>']
print(non_greedy)
