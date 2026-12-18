"""
Մի գագաթից հաշվում ենք հեռավորությունները մինչև մյուսները, նույնիսկ եթե որոշ
կողերի քաշերը բացասական են։ Հերթով ստուգում ենք ամեն կող և պահում ավելի կարճ
ճանապարհը։ Եթե մի ամբողջ անցման ընթացքում ոչինչ չի փոխվում, կանգ ենք առնում։
Եթե n գագաթի դեպքում n − 1 անցումից հետո էլ ճանապարհը կարճանում է, հասանելի
բացասական ցիկլ կա։ Այն գագաթների համար, որոնց կարելի է հասնել այդ ցիկլից,
պատասխանը -inf է․ ցիկլը կրկնելով՝ ճանապարհի արժեքը կարող ենք անվերջ փոքրացնել։
"""

def bellman_ford(n, edges, start, show_passes=False):
    distance = [float("inf")] * n
    distance[start] = 0
    passes = 0

    for _ in range(n - 1):
        changed = False
        passes += 1
        for a, b, weight in edges:
            new_cost = distance[a] + weight
            if new_cost < distance[b]:
                distance[b] = new_cost
                changed = True
        if not changed:
            break

    if show_passes:
        print("Հեռավորությունները հաշվելու անցումների քանակը՝", passes)


    for _ in range(n):
        changed = False
        for a, b, weight in edges:
            if distance[a] + weight < distance[b]:
                distance[b] = float("-inf")
                changed = True
        if not changed:
            break
    return distance


if __name__ == "__main__":

    edges = [
        (0, 1, 5), (1, 2, 20), (1, 5, 30), (1, 6, 60),
        (2, 3, 10), (2, 4, 75), (3, 2, -15), (4, 9, 100),
        (5, 4, 25), (5, 6, 5), (5, 8, 50), (6, 7, -50), (7, 8, -10),
    ]
    print(bellman_ford(10, edges, 0, show_passes=True))


    edges = [(0, 1, 4), (0, 2, 1), (1, 3, 1), (2, 1, 2), (2, 3, 5)]
    print(bellman_ford(4, edges, 0, show_passes=True))
