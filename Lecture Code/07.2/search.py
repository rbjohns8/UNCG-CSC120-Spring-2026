# Here is a complete script that prompts the user for a search term, reads mbox-short.txt, and writes any matching lines to a new file called results.txt.

# Open the source file for reading
fhand = open('mbox-short.txt', 'r')

# Open (or create) a destination file for writing
fout = open('results.txt', 'w')

count = 0
#search_term = '@uct.ac.za' # Example search criteria
search_term = input('Enter a search term: ')

for line in fhand:
    # Remove newlines so we don't get double-spacing
    line = line.rstrip() 
    
    # Check if the line contains our search term
    if search_term in line:
        # Write the match to our new file 
        fout.write(line + '\n') 
        count = count + 1

# Critical step: 
# close both handles to save data and free up memory
fhand.close()
fout.close()

print('Done! Wrote', count, 'lines to results.txt')