import matplotlib.pyplot as plt

# Data: Hours studied vs. Test Score
hours = [2, 4, 6, 8, 10]
scores = [65, 72, 78, 88, 95]

# Using Hex Codes for the color argument
# #4B2E83 is a deep purple
# #85754D is a metallic gold
plt.plot(hours, scores, color='#4B2E83', marker='o', linewidth=3)

plt.title("Study Habits and Success", color='#85754D') # You can color text too!
plt.xlabel("Hours Studied")
plt.ylabel("Test Score")

plt.show()
