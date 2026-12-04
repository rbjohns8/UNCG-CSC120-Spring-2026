import matplotlib.pyplot as plt

# 1. The Data: 30 simulated test scores
scores = [
    55, 62, 67, 71, 74, 75, 78, 80, 81, 82, 
    83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 
    93, 94, 95, 98, 79, 81, 84, 86, 72, 68
]

# 2. The Plot
# 'bins=5' divides the range into 5 equal chunks
# '#3498db' is a professional "Flat UI" Blue
plt.hist(scores, bins=5, color='#3498db', edgecolor='white')

# 3. Customization
plt.title("Distribution of Class Test Scores", fontsize=14)
plt.xlabel("Score Range")
plt.ylabel("Number of Students")

# 4. Adding a subtle grid to help count students
plt.grid(axis='y', alpha=0.3)

plt.show()
