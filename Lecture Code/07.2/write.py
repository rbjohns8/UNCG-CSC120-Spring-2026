# Writing to a New File
# When you open a file with the 'w' mode, Python creates the file if it doesn't exist. 
# Note: If the file already exists, this mode will overwrite everything in it.

# Opening a file for writing ('w')
fhand = open('output.txt', 'w')

# The write() method puts data into the file
line1 = "This is the first line of my new file.\n"
fhand.write(line1)

line2 = "Writing data is just as easy as reading it!\n"
fhand.write(line2)

# Always close the file to ensure the data is saved
fhand.close()
