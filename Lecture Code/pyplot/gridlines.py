import matplotlib.pyplot as plt

x = ["Mon", "Tue", "Wed", "Thu"]
y = [10, 15, 12, 18]

plt.plot(x, y)

# plt.grid() adds the lines
# linestyle='--' makes them dashed so they don't distract from the main line
plt.grid(True, linestyle='--', linewidth=1, alpha=0.3)

plt.title("Example: Adding Gridlines")
plt.show()
