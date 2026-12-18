"""
Գտնում ենք ամեն զույգ գագաթների միջև ամենակարճ ճանապարհը։ Ամեն գագաթը
հերթով փորձում ենք որպես միջանկյալ կանգառ։ Եթե նրա միջով ճանապարհն ավելի կարճ է,
թարմացնում ենք հեռավորությունն ու հիշում առաջին քայլը։ Հետո այդ քայլերով վերականգնում
ենք ամբողջ ճանապարհը։ Եթե ճանապարհ չկա, ստանում ենք դատարկ ցուցակ։ Եթե ճանապարհին
կա բացասական ցիկլ, ստանում ենք None, քանի որ ամենափոքր արժեք գոյություն չունի։
"""

INF = float("inf")


def floyd_warshall(matrix):
    n = len(matrix)
    distance = [row[:] for row in matrix]
    next_node = [[None] * n for _ in range(n)]
    for i in range(n):
        distance[i][i] = min(0, distance[i][i])
        for j in range(n):
            if distance[i][j] != INF:
                next_node[i][j] = j


    for k in range(n):
        for i in range(n):
            for j in range(n):
                cost = distance[i][k] + distance[k][j]
                if cost < distance[i][j]:
                    distance[i][j] = cost
                    next_node[i][j] = next_node[i][k]


    for k in range(n):
        if distance[k][k] < 0:
            for i in range(n):
                for j in range(n):
                    if distance[i][k] != INF and distance[k][j] != INF:
                        distance[i][j] = -INF
                        next_node[i][j] = None
    return distance, next_node


def path(next_node, distance, start, end):
    if distance[start][end] == INF:
        return []
    if distance[start][end] == -INF:
        return None

    route = [start]
    while start != end:
        start = next_node[start][end]
        route.append(start)
    return route


matrix = [
    [0,   4,   1,   INF],
    [INF, 0,   INF, 1],
    [INF, 2,   0,   5],
    [INF, INF, INF, 0],
]
distance, next_node = floyd_warshall(matrix)
for row in distance:
    print(row)
print(path(next_node, distance, 0, 3))
print(path(next_node, distance, 3, 0))


matrix[1][2] = -3
distance, next_node = floyd_warshall(matrix)
print(path(next_node, distance, 0, 3))
