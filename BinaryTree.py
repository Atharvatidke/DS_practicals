# Binary Search Tree Implementation

class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    # -------- Insertion --------
    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, root, key):
        if root is None:
            return Node(key)
        if key < root.key:
            root.left = self._insert(root.left, key)
        elif key > root.key:
            root.right = self._insert(root.right, key)
        return root

    # -------- Search --------
    def search(self, key):
        return self._search(self.root, key)

    def _search(self, root, key):
        if root is None:
            return False
        if root.key == key:
            return True
        if key < root.key:
            return self._search(root.left, key)
        return self._search(root.right, key)

    # -------- Deletion --------
    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, root, key):
        if root is None:
            return None
        if key < root.key:
            root.left = self._delete(root.left, key)
        elif key > root.key:
            root.right = self._delete(root.right, key)
        else:
            # Node found
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            # Node with two children
            min_larger = self._min_value(root.right)
            root.key = min_larger
            root.right = self._delete(root.right, min_larger)
        return root

    def _min_value(self, node):
        while node.left:
            node = node.left
        return node.key

    # -------- Display (Inorder) --------
    def display(self):
        print("BST Inorder Traversal:", end=" ")
        self._inorder(self.root)
        print()

    def _inorder(self, root):
        if root:
            self._inorder(root.left)
            print(root.key, end=" ")
            self._inorder(root.right)

# ---------------- Menu ----------------
tree = BST()

while True:
    print("\n--- Binary Search Tree Menu ---")
    print("1. Insert Node")
    print("2. Delete Node")
    print("3. Search Node")
    print("4. Display Tree (Inorder)")
    print("5. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        key = int(input("Enter value to insert: "))
        tree.insert(key)
        print("Node inserted successfully.")
    elif ch == 2:
        key = int(input("Enter value to delete: "))
        tree.delete(key)
        print("Node deleted (if present).")
    elif ch == 3:
        key = int(input("Enter value to search: "))
        print("Found!" if tree.search(key) else "Not found.")
    elif ch == 4:
        tree.display()
    elif ch == 5:
        print("Exiting...")
        break
    else:
        print("Invalid choice! Try again.")
