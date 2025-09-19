import heapq

# Функція для обчислення мінімальних витрат на з’єднання кабелів
# Вона також зберігає порядок об’єднань на кожному кроці
def min_total_cost_with_steps(cables):
    heapq.heapify(cables)
    total_cost = 0
    steps = []

    while len(cables) > 1:
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)
        cost = first + second
        total_cost += cost
        heapq.heappush(cables, cost)

        steps.append((first, second, cost))  

    return total_cost, steps

# Приклад
cables = [5, 2, 4, 3]
total, merge_steps = min_total_cost_with_steps(cables)

print("Мінімальні витрати на з'єднання:", total)
print("Порядок об'єднань:")
for i, (a, b, cost) in enumerate(merge_steps, 1):
    print(f"{i}) {a} + {b} = {cost}")

