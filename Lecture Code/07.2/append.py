# Appending to an Existing File
# If you want to add data to the end of a file without deleting the existing content, use the 'a' (append) mode.

# Opening a file for appending ('a')
fhand = open('output.txt', 'a')

# This will be added to the end of the existing content
fhand.write("This line is being appended to the end.\n")

fhand.close()