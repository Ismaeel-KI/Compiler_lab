# AST and Intermediate Code Generator in Python

class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


# ---------------------------------
# Construct AST for:
# a = b + c * d
# ---------------------------------

mul_node = Node('*', Node('c'), Node('d'))

add_node = Node('+', Node('b'), mul_node)

root = Node('=', Node('a'), add_node)


# ---------------------------------
# Print AST
# ---------------------------------

def print_ast(node, level=0):

    if node is not None:

        print("   " * level + node.value)

        print_ast(node.left, level + 1)
        print_ast(node.right, level + 1)


print("ABSTRACT SYNTAX TREE:\n")

print_ast(root)


# ---------------------------------
# Intermediate Code Generation
# ---------------------------------

temp_count = 1

def generate_code(node):

    global temp_count

    # Leaf node
    if node.left is None and node.right is None:
        return node.value

    # Generate code for left and right subtree
    left = generate_code(node.left)
    right = generate_code(node.right)

    # Assignment operation
    if node.value == '=':
        print(f"{left} = {right}")
        return left

    # Temporary variable
    temp = f"t{temp_count}"
    temp_count += 1

    print(f"{temp} = {left} {node.value} {right}")

    return temp


print("\nINTERMEDIATE CODE:\n")

generate_code(root)