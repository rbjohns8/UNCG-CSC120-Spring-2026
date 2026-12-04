import matplotlib.pyplot as plt

days = [1, 2, 3, 4, 5]
temperature = [72, 75, 71, 68, 70]

plt.plot(days, temperature, marker='o', color='skyblue', linestyle='--')
plt.title("Weekly Temperature")
plt.xlabel("Day of the Week")
plt.ylabel("Degrees (F)")
plt.grid(True) # Adds a background grid for readability
plt.show()
