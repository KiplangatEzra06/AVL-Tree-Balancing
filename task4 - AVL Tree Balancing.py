class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1

def height(n):
    return n.height if n else 0

def balance(n):
    return height(n.left) - height(n.right) if n else 0

def update(n):
    n.height = 1 + max(height(n.left), height(n.right))

def rotate_right(y):
    x = y.left
    y.left = x.right
    x.right = y
    update(y)
    update(x)
    return x

def rotate_left(x):
    y = x.right
    x.right = y.left
    y.left = x
    update(x)
    update(y)
    return y

def insert(root, key):
    # 1. Normal BST insert
    if not root:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    else:
        return root  # duplicates not allowed

    # 2. Update height
    update(root)

    # 3. Rebalance
    b = balance(root)

    if b > 1 and key < root.left.key:      # Left-Left
        return rotate_right(root)
    if b < -1 and key > root.right.key:    # Right-Right
        return rotate_left(root)
    if b > 1 and key > root.left.key:      # Left-Right
        root.left = rotate_left(root.left)
        return rotate_right(root)
    if b < -1 and key < root.right.key:    # Right-Left
        root.right = rotate_right(root.right)
        return rotate_left(root)

    return root

def preorder(n, out):
    if n:
        out.append(n.key)
        preorder(n.left, out)
        preorder(n.right, out)
    return out

root = None
for k in [40, 30, 50, 20, 60, 35, 45, 46, 41, 70]:
    root = insert(root, k)

print("Before:", preorder(root, []))
root = insert(root, 44)          # triggers the RL rotation at node 40
print("After: ", preorder(root, []))
print("Root:", root.key)
