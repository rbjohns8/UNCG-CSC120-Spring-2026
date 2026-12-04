import matplotlib.pyplot as plt

x = [10, 20, 30, 40]
y = [1, 4, 9, 16]

# 'marker' defines the shape: 'o' for circle, 's' for square, 'x' for x
# 'markersize' makes them easier to see
plt.plot(x, y, marker='o', markersize=10)

plt.title("Example: Using Markers (Squares)")
plt.show()
