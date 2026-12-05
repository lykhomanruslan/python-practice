
class AVLNode:
    def __init__(self, value: int):
        self.value = value
        self.left = None
        self.right = None
        self.height = 1


class AVL:
    def __init__(self):
        self.root = None

    def height(self, node):
        return node.height if node else 0

    def update_height(self, node):
        node.height = 1 + max(self.height(node.left), self.height(node.right))

    def balance(self, node):
        return self.height(node.right) - self.height(node.left)

    def right_rotation(self, node: AVLNode):
        new_root = node.left
        node.left = new_root.right
        new_root.right = node
        self.update_height(node)
        self.update_height(new_root)
        return new_root

    def left_rotation(self, node: AVLNode):
        new_root = node.right
        node.right = new_root.left
        new_root.left = node
        self.update_height(node)
        self.update_height(new_root)
        return new_root

    def left_right_rotation(self, node: AVLNode):
        node.left = self.left_rotation(node.left)
        return self.right_rotation(node)

    def right_left_rotation(self, node: AVLNode):
        node.right = self.right_rotation(node.right)
        return self.left_rotation(node)

    def insert(self, key: int):
        self.root = self.insert_help(self.root, key)

    def insert_help(self, node, key: int):
        if node is None:
            return AVLNode(key)

        if key < node.value:
            node.left = self.insert_help(node.left, key)
        elif key > node.value:
            node.right = self.insert_help(node.right, key)
        else:
            return node

        self.update_height(node)
        balance = self.balance(node)

        if balance < -1:
            if self.balance(node.left) <= 0:
                return self.right_rotation(node)
            return self.left_right_rotation(node)

        if balance > 1:
            if self.balance(node.right) >= 0:
                return self.left_rotation(node)
            return self.right_left_rotation(node)

        return node

    def preorder(self):
        values = []

        def visit(node):
            if node is None:
                return
            balance = self.balance(node)
            sign = '+' if balance > 0 else '-' if balance < 0 else ''
            values.append(f'{node.value}{sign}')
            visit(node.left)
            visit(node.right)

        visit(self.root)
        print(' '.join(values))


if __name__ == '__main__':
    Tree = AVL()
    for key in [9, 10, 11, 3, 2, 6, 4, 7, 5, 1]:
        Tree.insert(key)
    Tree.preorder()
