class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

# Функція знаходження мінімального значення
def find_min_value(root):
    if root is None:
        return None  # дерево порожнє
    current = root
    while current.left is not None:
        current = current.left
    return current.key

# Створимо просте BST
root = Node(20)
root.left = Node(10)
root.left.left = Node(5)
root.right = Node(30)

# Перевірка перед викликом функції:
if root is not None:
    print("Найменше значення:", find_min_value(root))
else:
    print("Дерево порожнє.")
