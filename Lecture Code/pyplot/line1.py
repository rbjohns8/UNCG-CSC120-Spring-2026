import matplotlib.pyplot as plt

# The Data
x = [1, 2, 3, 4]
y = [10, 25, 20, 30]

# The Plotting
plt.plot(x, y)

# The "Anatomy" (Adding the labels)
plt.title("My First Graph")
plt.xlabel("Time")
plt.ylabel("Score")

# The Output
plt.show()
