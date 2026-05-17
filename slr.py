# Simple SLR Parser in Python
# Grammar:
# E -> E + T | T
# T -> id

# Input string: id + id

# ACTION TABLE
action = {
    (0, 'id'): ('S', 3),

    (1, '+'): ('S', 4),
    (1, '$'): ('ACC',),

    (2, '+'): ('R', 2),
    (2, '$'): ('R', 2),

    (3, '+'): ('R', 3),
    (3, '$'): ('R', 3),

    (4, 'id'): ('S', 3),

    (5, '+'): ('R', 1),
    (5, '$'): ('R', 1),
}

# GOTO TABLE
goto = {
    (0, 'E'): 1,
    (0, 'T'): 2,

    (4, 'T'): 5,
}

# Productions
# Number : Production
productions = {
    1: ('E', ['E', '+', 'T']),
    2: ('E', ['T']),
    3: ('T', ['id'])
}

# Input
tokens = ['id', '+', 'id', '$']

# Stack
stack = [0]

index = 0

print("{:<20} {:<20} {:<20}".format("STACK", "INPUT", "ACTION"))

while True:

    state = stack[-1]
    current_token = tokens[index]

    act = action.get((state, current_token))

    print("{:<20} {:<20} {}".format(
        str(stack),
        " ".join(tokens[index:]),
        act
    ))

    if act[0] == 'S':
        # SHIFT
        stack.append(current_token)
        stack.append(act[1])
        index += 1

    elif act[0] == 'R':
        # REDUCE
        prod_num = act[1]
        lhs, rhs = productions[prod_num]

        pop_count = len(rhs) * 2

        for _ in range(pop_count):
            stack.pop()

        state = stack[-1]

        stack.append(lhs)
        stack.append(goto[(state, lhs)])

        print(f"Reduce using {lhs} -> {' '.join(rhs)}")

    elif act[0] == 'ACC':
        print("\nString Accepted")
        break

    else:
        print("\nSyntax Error")
        break