"""
Գագաթները դասավորում ենք այնպես, որ եթե կա A-ից B ուղղված կող, ապա A-ն
գա B-ից առաջ։ Սկզբում հաշվում ենք, թե ամեն գագաթ քանի մուտքային կող ունի։
Հերթից վերցնում ենք մուտքային կող չունեցող գագաթը և այն գրում պատասխանում։
Նրա հարևանների հաշվիչները մեկով պակասեցնում ենք։ Երբ հաշվիչը դառնում է զրո,
հարևանը նույնպես կարող է հերթ մտնել։ Եթե վերջում գագաթ է մնում, գրաֆում ցիկլ կա։
"""

from collections import deque


def topological_sort(graph):

    incoming = {node: 0 for node in graph}
    for node in graph:
        for neighbor in graph[node]:
            incoming[neighbor] += 1

    queue = deque(node for node in graph if incoming[node] == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            incoming[neighbor] -= 1
            if incoming[neighbor] == 0:
                queue.append(neighbor)

    if len(order) != len(graph):
        return None
    return order


graph = {"A": ["C"], "B": ["C"], "C": ["D"], "D": []}
print(topological_sort(graph))
