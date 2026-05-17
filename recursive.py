# Recursive Descent Parser
# Grammar:
# E -> id + E
# E -> id

tokens = ['id', '+', 'id', '$']
index = 0

# Match function
def match(expected):
    global index

    if tokens[index] == expected:
        print(f"Matched: {expected}")
        index += 1
    else:
        print("Syntax Error")
        exit()

# Parser function for E
def E():

    match('id')

    if tokens[index] == '+':
        match('+')
        E()

# Start parsing
E()

# Check successful parsing
if tokens[index] == '$':
    print("String Accepted")
else:
    print("String Rejected")