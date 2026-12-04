# The "Tax Assistant" (Multiple Parameters & Return)
# Combines multiple parameters, local variables and return.
# Concept: We match the number and order of arguments and parameters.
# Board Tip: Point out that amount and tax_rate only "live" inside the function; they are local handles.

def total_with_tax(amount, tax_rate):
    total = amount + (amount * tax_rate)
    return total

subtotal = 50.0
my_tax = 0.07

price = total_with_tax(subtotal, my_tax)

print('Final price:', price)
