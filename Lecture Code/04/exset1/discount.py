# The "Discount Calculator" (Fruitful Function)
# Demonstates how a function can "send back" a result using the return keyword.
# Concept: A "fruitful" function produces a result that can be used in an expression.
# Board Tip: Show that once the return statement is hit, the function execution ends immediately.

def apply_discount(price):
    if price > 100:
        return price * 0.9  # 10% off
    else:
        return price

# We store the 'fruit' (the result) in a variable
final_bill = apply_discount(120)
print('Your total is:', final_bill)
