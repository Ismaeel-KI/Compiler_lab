# Simple Operator Precedence Parser in Python
# Grammar:
# E -> E + E
# E -> E * E
# E -> id

# Input: id + id * id

# Precedence Table
precedence = {
    '+': 1,
    '*': 2,
    '$': 0
}

# Input tokens
tokens = ['id', '+', 'id', '*', 'id', '$']

# Stack
stack = ['$']

index = 0

print("{:<30} {:<25} {}".format("STACK", "INPUT", "ACTION"))

while True:

    top = stack[-1]
    current = tokens[index]

    print("{:<30} {:<25}".format(
        " ".join(stack),
        " ".join(tokens[index:])
    ), end=" ")

    # SHIFT condition
    if current == 'id':
        stack.append('id')
        index += 1
        print("SHIFT id")

    elif top == 'id':
        # REDUCE id -> E
        stack.pop()
        stack.append('E')
        print("REDUCE E -> id")

    elif top in precedence and current in precedence:

        if precedence[top] < precedence[current]:
            # SHIFT operator
            stack.append(current)
            index += 1
            print(f"SHIFT {current}")

        else:
            # REDUCE E op E -> E
            if len(stack) >= 3:

                right = stack.pop()
                op = stack.pop()
                left = stack.pop()

                if left == 'E' and right == 'E':
                    stack.append('E')
                    print(f"REDUCE E -> E {op} E")
                else:
                    print("ERROR")
                    break
            else:
                print("ERROR")
                break

    # ACCEPT condition
    if stack == ['$', 'E'] and current == '$':
        print("{:<30} {:<25} ACCEPT".format(
            " ".join(stack),
            "$"
        ))
        break