# bintree.py

class Node:
    def __init__(self, value: int):
        self.value = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def preorder(self):
        def traverse(node):
            if node is not None:
                print(node.value, end=" ")
                traverse(node.left)
                traverse(node.right)

        traverse(self.root)
        print()

    def postorder(self):
        def traverse(node):
            if node is not None:
                traverse(node.left)
                traverse(node.right)
                print(node.value, end=" ")

        traverse(self.root)
        print()

    def inorder(self):
        def traverse(node):
            if node is not None:
                traverse(node.left)
                print(node.value, end=" ")
                traverse(node.right)

        traverse(self.root)
        print()

    def breadthfirst(self):
        if self.root is None:
            print()
            return

        queue = [self.root]

        while queue:
            current = queue.pop(0)

            print(current.value, end=" ")

            if current.left is not None:
                queue.append(current.left)

            if current.right is not None:
                queue.append(current.right)

        print()

    def insert(self, key: int):
        new_node = Node(key)

        if self.root is None:
            self.root = new_node
            return

        current = self.root

        while True:
            if key < current.value:
                if current.left is None:
                    current.left = new_node
                    return
                current = current.left

            elif key > current.value:
                if current.right is None:
                    current.right = new_node
                    return
                current = current.right

            else:
                return

    def search(self, key: int):
        current = self.root

        while current is not None:
            if key == current.value:
                return True
            elif key < current.value:
                current = current.left
            else:
                current = current.right

        return False

    def remove(self, key: int):
        self.root = self._remove(self.root, key)

    def _remove(self, node, key):
        if node is None:
            return None

        if key < node.value:
            node.left = self._remove(node.left, key)

        elif key > node.value:
            node.right = self._remove(node.right, key)

        else:
            if node.left is None:
                return node.right

            if node.right is None:
                return node.left

            max_node = node.left

            while max_node.right is not None:
                max_node = max_node.right

            node.value = max_node.value
            node.left = self._remove(node.left, max_node.value)

        return node
