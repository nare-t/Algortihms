"""
Գտնում ենք, թե մեկնարկային գագաթից որ գագաթներին կարող ենք հասնել։
Ընտրում ենք չայցելած հարևան և շարունակում այդ ճյուղով։ Երբ այլևս գնալու տեղ չկա,
վերադառնում ենք ու փորձում հաջորդ ճյուղը։ Նույնը անում ենք երկու ձևով՝ ռեկուրսիայով
և ստեկով։ Վերջում երկու տարբերակն էլ փորձում ենք 5000 գագաթից կազմված շղթայի վրա։
Երևանի ճանապարհներն էլ կարելի է պահել հարևանների ցուցակով․ յուրաքանչյուր
խաչմերուկի համար բավական է գրել, թե որ խաչմերուկներին է այն անմիջապես միացած։
"""

def dfs_recursive(graph, start):
    visited = set()
    order = []

    def visit(node):
        visited.add(node)
        order.append(node)
        for neighbor, _ in graph[node]:
            if neighbor not in visited:
                visit(neighbor)

    visit(start)
    return order


def dfs_iterative(graph, start):
    visited = set()
    order = []
    stack = [start]

    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        for neighbor, _ in graph[node]:
            if neighbor not in visited:
                stack.append(neighbor)
    return order


if __name__ == "__main__":

    graph = {
        "A": [("B", 4), ("C", 1)],
        "B": [("C", 6)],
        "C": [("A", 4), ("B", 1), ("D", 2)],
        "D": [],
    }
    print("Ռեկուրսիայով՝", dfs_recursive(graph, "A"))
    print("Ստեկով՝", dfs_iterative(graph, "A"))


    chain = {i: [(i + 1, 1)] for i in range(4999)}
    chain[4999] = []
    try:
        print("Ռեկուրսիայով այցելած գագաթներ՝", len(dfs_recursive(chain, 0)))
    except RecursionError:
        print("Շղթայի վրա հասանք Python-ի ռեկուրսիայի սահմանին։")
    print("Ստեկով այցելած գագաթներ՝", len(dfs_iterative(chain, 0)))
