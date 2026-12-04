# The "Inventory Manager" (Mutability & Append)
# This example builds on the idea of a collection being like a "carry-on bag". It demonstrates how lists change over time, unlike strings.

# Starting with an empty inventory
inventory = list()

# Adding items as the 'player' finds them
inventory.append('torch')
inventory.append('map')
inventory.append('bread')
print('Current Inventory:', inventory)

# The player uses the map and finds a sword instead
inventory[1] = 'sword' # Replacing 'map' via index
print('Updated Inventory:', inventory)

# Check if the player has food
print('Has bread?', 'bread' in inventory)
