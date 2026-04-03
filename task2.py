import networkx as nx
from collections import deque


def create_graph():
    G = nx.Graph()

    cities = [
        "Berlin",
        "Hamburg",
        "Munich",
        "Cologne",
        "Frankfurt",
        "Stuttgart",
        "Leipzig",
        "Dresden",
        "Dortmund",
        "Hannover"
    ]

    G.add_nodes_from(cities)

    edges = [
        ("Berlin", "Hamburg"),
        ("Berlin", "Leipzig"),
        ("Berlin", "Dresden"),
        ("Berlin", "Hannover"),
        ("Hamburg", "Hannover"),
        ("Hannover", "Dortmund"),
        ("Dortmund", "Cologne"),
        ("Cologne", "Frankfurt"),
        ("Frankfurt", "Stuttgart"),
        ("Stuttgart", "Munich"),
        ("Munich", "Dresden"),
        ("Leipzig", "Dresden"),
        ("Leipzig", "Frankfurt"),
        ("Hannover", "Frankfurt"),
        ("Hamburg", "Cologne")
    ]

    G.add_edges_from(edges)
    return G


def bfs_path(graph, start, goal):
    queue = deque([(start, [start])])
    visited = set()

    while queue:
        current, path = queue.popleft()

        if current == goal:
            return path

        if current not in visited:
            visited.add(current)

            for neighbor in graph.neighbors(current):
                if neighbor not in visited:
                    queue.append((neighbor, path + [neighbor]))

    return None


def dfs_path(graph, start, goal):
    stack = [(start, [start])]
    visited = set()

    while stack:
        current, path = stack.pop()

        if current == goal:
            return path

        if current not in visited:
            visited.add(current)

            for neighbor in reversed(list(graph.neighbors(current))):
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))

    return None


if __name__ == "__main__":
    graph = create_graph()

    start_city = "Berlin"
    end_city = "Munich"

    bfs_result = bfs_path(graph, start_city, end_city)
    dfs_result = dfs_path(graph, start_city, end_city)

    print("ПОШУК ШЛЯХІВ У ГРАФІ")
    print("=" * 40)

    print(f"BFS шлях від {start_city} до {end_city}:")
    print(" -> ".join(bfs_result) if bfs_result else "Шлях не знайдено")

    print(f"\nDFS шлях від {start_city} до {end_city}:")
    print(" -> ".join(dfs_result) if dfs_result else "Шлях не знайдено")