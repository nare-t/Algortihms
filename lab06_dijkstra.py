"""
Մի գագաթից գտնում ենք մյուս բոլոր գագաթներին հասնելու ամենակարճ
ճանապարհների երկարությունները։ Կողերի քաշերը պետք է լինեն զրո կամ դրական։
Ամեն քայլում հերթից վերցնում ենք ամենափոքր հեռավորությամբ գագաթը և նայում
նրա հարևաններին։ Եթե այդ գագաթով անցնելիս ավելի կարճ ճանապարհ ենք գտնում,
պահում ենք նոր հեռավորությունը։
"""

from heapq import heappop, heappush


def dijkstra(graph, start):

    distance = [float("inf")] * len(graph)
    distance[start] = 0
    queue = [(0, start)]

    while queue:
        cost, node = heappop(queue)
        if cost > distance[node]:
            continue
        for neighbor, weight in graph[node]:
            new_cost = cost + weight
            if new_cost < distance[neighbor]:
                distance[neighbor] = new_cost
                heappush(queue, (new_cost, neighbor))
    return distance


graph = [
    [(1, 4), (2, 1)],
    [(3, 1)],
    [(1, 2), (3, 5)],
    [],
]
print(dijkstra(graph, 0))
