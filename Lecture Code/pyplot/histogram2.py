import matplotlib.pyplot as plt

scores = [85, 92, 88, 70, 95, 82, 91, 78, 88, 90]

plt.hist(scores, bins=5, edgecolor='black')
plt.title("Distribution of Exam Scores")
plt.xlabel("Score Range")
plt.ylabel("Number of Students")
plt.show()
