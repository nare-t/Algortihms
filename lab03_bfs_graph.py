"""
Գրաֆի գագաթներն այցելում ենք շերտ առ շերտ։ Սկսում ենք մեկ գագաթից,
հետո այցելում ենք նրանից մեկ քայլ հեռու գտնվող գագաթները, հետո՝ երկու քայլ հեռուները։
Դրա համար օգտագործում ենք queue․ սկզբից հանում ենք մի գագաթ, իսկ վերջում
ավելացնում ենք այն հարևաններին, որոնց դեռ չենք հանդիպել։
"""

from collections import deque


def bfs(graph, start):
    queue = deque([start])
    visited = {start}
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D", "E"],
    "D": ["B", "C"],
    "E": ["C"],
}
print(bfs(graph, "A"))
