class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        self.root = self._insert_rekursif(self.root, value)

    def _insert_rekursif(self, node, value):
        if node is None:
            return Node(value)

        if value < node.value:
            node.left = self._insert_rekursif(node.left, value)

        elif value > node.value:
            node.right = self._insert_rekursif(node.right, value)

        return node

    def search(self, value):
        return self._search_rekursif(self.root, value)

    def _search_rekursif(self, node, value):
        if node is None or node.value == value:
            return node

        if value < node.value:
            return self._search_rekursif(node.left, value)

        return self._search_rekursif(node.right, value)

    def in_order(self, node, hasil=None):
        if hasil is None:
            hasil = []

        if node:
            self.in_order(node.left, hasil)
            hasil.append(node.value)
            self.in_order(node.right, hasil)

        return hasil

bst = BinarySearchTree()

for nilai in [50, 30, 70, 20, 40, 60, 80]:
    bst.insert(nilai)

print("Traversal In Order:")
print(bst.in_order(bst.root))

print("Cari 40:")
print(bst.search(40) is not None)

print("Cari 100:")
print(bst.search(100) is not None)