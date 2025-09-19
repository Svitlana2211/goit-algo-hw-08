class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

# Функція для обчислення суми всіх значень у дереві
def sum_of_values(root):
    if root is None:
        return 0
    return root.key + sum_of_values(root.left) + sum_of_values(root.right)

# Створимо приклад дерева
root = Node(20)
root.left = Node(10)
root.left.left = Node(5)
root.right = Node(30)

# Виведемо суму
if root is not None:
    print("Сума всіх значень у дереві:", sum_of_values(root))
else:
    print("Дерево порожнє.")
