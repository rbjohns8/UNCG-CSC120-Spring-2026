import matplotlib.pyplot as plt

flavors = ['Vanilla', 'Chocolate', 'Strawberry', 'Mint']
votes = [25, 30, 15, 20]

plt.bar(flavors, votes, color=['gold', 'saddlebrown', 'pink', 'lightgreen'])
plt.title("Favorite Ice Cream Flavors")
plt.ylabel("Number of Votes")
plt.show()
