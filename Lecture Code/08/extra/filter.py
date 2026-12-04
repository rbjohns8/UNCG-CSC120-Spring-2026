# List Math & Filtering (Functions & Loops)
# This example combines built-in functions like sum() and len() with a loop to perform a basic "filtering" task.

# A list of student scores
scores = [85, 92, 78, 60, 88, 95, 45]

# Using built-ins to get quick stats
average = sum(scores) / len(scores)
print('Class Average:', average)
print('Highest Score:', max(scores))

# Finding who passed (score > 70)
passing_scores = []
for score in scores:
    if score > 70:
        passing_scores.append(score)

passing_scores.sort()
print('Sorted Passing Scores:', passing_scores)
