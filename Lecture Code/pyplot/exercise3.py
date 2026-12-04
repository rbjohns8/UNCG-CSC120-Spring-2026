import matplotlib.pyplot as plt

# The Data
apps = ['TikTok', 'Instagram', 'YouTube', 'X']
users = [100, 85, 120, 60]

# The Plotting
plt.bar(apps, users, color='orange')

# Adding labels
plt.title("Most used Social Media Apps")
plt.xlabel("Social Media Apps")
plt.ylabel("Number of Users")

# The Output
plt.show()
