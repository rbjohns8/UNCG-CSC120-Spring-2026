import matplotlib.pyplot as plt

# The Data
x = [8, 10, 12, 14, 16, 18, 20, 22, 24]
y = [95, 100, 90, 95, 85, 90, 85, 75, 50]

# The Plotting
plt.plot(x, y)

# Adding labels
plt.title("Daily Energy Chart")
plt.xlabel("Time")
plt.ylabel("Average Energy")

# The Output
plt.show()
