# The "Point Tracker" (Multiple Parameters)
# This example shows how functions can make a game or a grading system easier to manage by using multiple arguments.

# Key Concepts to explain:
# Store and Reuse: We wrote the addition logic once and used it twice.
# Fruitful Function: This function is "fruitful" because it uses the return keyword to send the new_total back to the main program.

def update_score(current, bonus):
    new_total = current + bonus
    return new_total

player_score = 100
# Store and reuse: we can use the same logic for different bonuses
player_score = update_score(player_score, 10)
player_score = update_score(player_score, 25)

print("Final Score:", player_score)
