import matplotlib.pyplot as plt

# Data: Minutes spent on a phone per day (30 people)
usage_data = [45, 60, 65, 80, 120, 150, 40, 55, 200, 180, 75, 90, 110, 130, 45, 60, 70, 85, 140, 160, 300, 45, 55, 65, 80, 100, 120, 140, 190, 210]

# plt.hist() automatically counts how many numbers fall into each range
# edgecolor='black' helps separate the bars visually
plt.hist(usage_data, bins=6, color='#4CAF50', edgecolor='black')

plt.title("Daily Social Media Usage")
plt.xlabel("Minutes Spent")
plt.ylabel("Number of People")

plt.show()
