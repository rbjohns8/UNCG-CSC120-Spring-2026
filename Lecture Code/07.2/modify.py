# Basic r+ Example: Overwriting a Header
# Imagine you have a file named data.txt that starts with the text Status: Pending. You want to change "Pending" to "Success" without recreating the whole file.

# Open for both reading and writing
# The file must already exist, or Python will throw an error
fhand = open('data.txt', 'r+') 
print('File location after open():', fhand.tell())

# 1. Read the first line
line = fhand.readline()
print('File location after readline():', fhand.tell())

if line.startswith('Status: '):
    # 2. Move the pointer to skip "Status: "
    fhand.seek(len('Status: '))
    
    print('File location after seek():', fhand.tell())
    
    # 3. Writing now will overwrite what follows.
    fhand.write('Success') 

# 4. Close the handle to save changes
fhand.close()