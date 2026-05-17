code = [
    "t1 = 5 + 3",
    "t2 = t1",
    "t3 = t2 * 2",
    "t4 = 10",
    "a = t3"
]

optimized_code = []
variable_used = set()
values = {}

# Find used variables
for line in code:

    left, right = line.split("=")

    right = right.strip()

    tokens = right.replace("*", " ").replace("+", " ").split()

    for token in tokens:
        if token.isalpha() or token.startswith('t'):
            variable_used.add(token)

# Optimization
for line in code:

    left, right = line.split("=")

    left = left.strip()
    right = right.strip()

    # Constant Folding
    if "+" in right:

        op1, op2 = right.split("+")

        op1 = op1.strip()
        op2 = op2.strip()

        if op1.isdigit() and op2.isdigit():
            right = str(int(op1) + int(op2))

        else:
            right = f"{op1} + {op2}"

    elif "*" in right:

        op1, op2 = right.split("*")

        op1 = op1.strip()
        op2 = op2.strip()

        # Copy propagation
        if op1 in values:
            op1 = values[op1]

        if op2 in values:
            op2 = values[op2]

        if op1.isdigit() and op2.isdigit():
            result = int(op1) * int(op2)
            right = str(result)

        else:
            right = f"{op1} * {op2}"

    # Copy propagation
    if right in values:
        right = values[right]

    values[left] = right

    # Dead code elimination
    if left not in variable_used and left != "a":
        continue

    optimized_code.append(f"{left} = {right}")

# Output
print("OPTIMIZED CODE:\n")

for line in optimized_code:
    print(line)