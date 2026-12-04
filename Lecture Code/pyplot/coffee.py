import matplotlib.pyplot as plt

# 1. Prepare the Data
hours = ["8am", "9am", "10am", "11am", "12pm", "1pm", "2pm", "3pm"]
cups_sold = [45, 80, 65, 40, 55, 75, 30, 20]

# 2. Create the Plot
# 'marker' adds a dot at each data point
# 'linewidth' makes the line easier to see
plt.plot(hours, cups_sold, marker='o', color='brown', linestyle='-', linewidth=2)

# 3. Add Descriptions
plt.title("Coffee Sales Throughout the Day", fontsize=14)
plt.xlabel("Time of Day")
plt.ylabel("Number of Cups Sold")

# 4. Add a Grid (helps with reading exact values)
plt.grid(axis='y', linestyle='--', alpha=0.7)

# 5. Display
plt.show()
