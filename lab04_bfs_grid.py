"""
Գտնում ենք, թե լաբիրինթոսում քանի քայլով կարելի է S-ից հասնել E-ին։
Կարող ենք շարժվել վերև, ներքև, ձախ կամ աջ։ # նշանով վանդակը պատ է։
Հերթով ստուգում ենք նախ մեկ քայլով հասանելի վանդակները, հետո՝ երկու քայլով և այդպես շարունակ։
Երբ առաջին անգամ հասնում ենք ելքին, արդեն գիտենք քայլերի նվազագույն քանակը։
Եթե ելքին հասնել հնարավոր չէ, վերադարձնում ենք -1։
"""

from collections import deque


def bfs_grid(grid, start):

    row, col = start
    queue = deque([(row, col, 0)])
    visited = {start}
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while queue:
        row, col, steps = queue.popleft()
        if grid[row][col] == "E":
            return steps

        for dr, dc in directions:
            r = row + dr
            c = col + dc
            if 0 <= r < len(grid) and 0 <= c < len(grid[0]):
                if grid[r][c] != "#" and (r, c) not in visited:
                    visited.add((r, c))
                    queue.append((r, c, steps + 1))
    return -1


grid = [
    "S..#...",
    ".#...#.",
    ".#.....",
    "..##...",
    "#.#E.#.",
]
print(bfs_grid(grid, (0, 0)))
