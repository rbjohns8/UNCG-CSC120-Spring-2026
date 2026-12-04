# Operator Precedence
# This example demonstrates how Python evaluates complex expressions.

# Left to right for operators of the same level

result = 1 + 2 ** 3 / 4 * 5
print(result)

# Step 1: 2 ** 3 = 8
# Step 2: 8 / 4 = 2.0
# Step 3: 2.0 * 5 = 10.0
# Step 4: 1 + 10.0 = 11.0
