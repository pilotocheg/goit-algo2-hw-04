from collections import deque
from prettytable import PrettyTable

# Функція для пошуку збільшуючого шляху (BFS)
def bfs(capacity_matrix, flow_matrix, source, target, parent):
    visited = [False] * len(capacity_matrix)
    queue = deque([source])
    visited[source] = True

    while queue:
        current_node = queue.popleft()

        for neighbor in range(len(capacity_matrix)):
            # Перевірка, чи є залишкова пропускна здатність у каналі
            if not visited[neighbor] and capacity_matrix[current_node][neighbor] - flow_matrix[current_node][neighbor] > 0:
                parent[neighbor] = current_node
                visited[neighbor] = True
                if neighbor == target:
                    return True
                queue.append(neighbor)

    return False

# Основна функція для обчислення максимального потоку
def edmonds_karp(capacity_matrix, source, target):
    num_nodes = len(capacity_matrix)
    flow_matrix = [[0] * num_nodes for _ in range(num_nodes)]  # Ініціалізуємо матрицю потоку нулем
    parent = [-1] * num_nodes
    max_flow = 0

    # Поки є збільшуючий шлях, додаємо потік
    while bfs(capacity_matrix, flow_matrix, source, target, parent):
        # Знаходимо мінімальну пропускну здатність уздовж знайденого шляху (вузьке місце)
        path_flow = float('Inf')
        current_node = target

        while current_node != source:
            previous_node = parent[current_node]
            path_flow = min(path_flow, capacity_matrix[previous_node][current_node] - flow_matrix[previous_node][current_node])
            current_node = previous_node

        # Оновлюємо потік уздовж шляху, враховуючи зворотний потік
        current_node = target
        while current_node != source:
            previous_node = parent[current_node]
            flow_matrix[previous_node][current_node] += path_flow
            flow_matrix[current_node][previous_node] -= path_flow
            current_node = previous_node

        # Збільшуємо максимальний потік
        max_flow += path_flow

    return max_flow

# Матриця пропускної здатності для вузлів у логістичній мережі (capacity_matrix)
# 20 вузлів: 2 термінали + 4 склади + 14 магазинів
capacity_matrix = [
    #    T1  T2  С1  С2  С3  С4  М1  М2  М3  М4  М5  М6  М7  М8  М9 М10 М11 М12 М13 М14
    [0,  0, 25, 20, 15,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Термінал 1
    [0,  0,  0, 10, 15, 30,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Термінал 2
    [0,  0,  0,  0,  0,  0, 15, 10, 20,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Склад 1
    [0,  0,  0,  0,  0,  0,  0,  0,  0, 15, 10, 25,  0,  0,  0,  0,  0,  0,  0,  0],  # Склад 2
    [0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0, 20, 15, 10,  0,  0,  0,  0,  0],  # Склад 3
    [0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0, 20, 10, 15,  5, 10],  # Склад 4
    [0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Магазин 1
    [0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Магазин 2
    [0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Магазин 3
    [0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Магазин 4
    [0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Магазин 5
    [0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Магазин 6
    [0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Магазин 7
    [0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Магазин 8
    [0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Магазин 9
    [0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Магазин 10
    [0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Магазин 11
    [0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Магазин 12
    [0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Магазин 13
    [0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0],  # Магазин 14
]

index_to_name = {
    0: "Термінал 1",
    1: "Термінал 2",
    2: "Склад 1",
    3: "Склад 2",
    4: "Склад 3",
    5: "Склад 4",
    6: "Магазин 1",
    7: "Магазин 2",
    8: "Магазин 3",
    9: "Магазин 4",
    10: "Магазин 5",
    11: "Магазин 6",
    12: "Магазин 7",
    13: "Магазин 8",
    14: "Магазин 9",
    15: "Магазин 10",
    16: "Магазин 11",
    17: "Магазин 12",
    18: "Магазин 13",
    19: "Магазин 14",
}

if __name__ == "__main__":
    print(f"Пошук максимального потоку в логістичній мережі:")
    results = []

    for source in range(2):
        for target in range(6, len(capacity_matrix[0])):
              mf = edmonds_karp(capacity_matrix, source, target)

              if mf > 0:
                  results.append((source, target, mf))

    max_flow = 0
    max_flow_source_index = 0
    max_flow_target_index = 0
    table = PrettyTable(["Термінал", "Магазин", "Фактичний Потік (одиниць)"])

    for result in results:
        table.add_row([index_to_name[result[0]], index_to_name[result[1]], result[2]])

        if result[2] > max_flow:
            max_flow = result[2]
            max_flow_source_index = result[0]
            max_flow_target_index = result[1]

    print(f"Максимальний потік: {max_flow} від {index_to_name[max_flow_source_index]} до {index_to_name[max_flow_target_index]}")
    print("\n" + "-" * 50 + "\n")
    print(table)