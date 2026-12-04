with open('data.txt', 'r') as fhand:
    for line in fhand:
        print(line.rstrip())
# No fhand.close() needed here!