# An example of write using newline.

# Opening a file for writing ('w')
fhand = open('output.txt', 'w')

# The first write does not include newline.
fhand.write('One')
fhand.write('Two\n')
fhand.write('Three\n')

# Always close the file to ensure the data is saved
fhand.close()
