# Simple Code Generator in Python
# Converts Intermediate Code to Assembly-like Code

# Intermediate Code (Three Address Code)
intermediate_code = [
    "t1 = c * d",
    "t2 = b + t1",
    "a = t2"
]

print("INTERMEDIATE CODE:")
for line in intermediate_code:
    print(line)

print("\nTARGET CODE GENERATION:\n")

# Generate Assembly-like Code
for line in intermediate_code:

    # Split instruction
    left, right = line.split("=")

    left = left.strip()
    right = right.strip()

    # Check operation
    if "*" in right:
        op1, op2 = right.split("*")
        op1 = op1.strip()
        op2 = op2.strip()

        print(f"MOV R0, {op1}")
        print(f"MUL R0, {op2}")
        print(f"MOV {left}, R0\n")

    elif "+" in right:
        op1, op2 = right.split("+")
        op1 = op1.strip()
        op2 = op2.strip()

        print(f"MOV R0, {op1}")
        print(f"ADD R0, {op2}")
        print(f"MOV {left}, R0\n")

    else:
        # Simple assignment
        print(f"MOV R0, {right}")
        print(f"MOV {left}, R0\n")