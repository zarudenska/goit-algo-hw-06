import networkx as nx
import heapq


def create_weighted_graph():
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

    weighted_edges = [
        ("Berlin", "Hamburg", 289),
        ("Berlin", "Leipzig", 190),
        ("Berlin", "Dresden", 193),
        ("Berlin", "Hannover", 286),
        ("Hamburg", "Hannover", 150),
        ("Hannover", "Dortmund", 214),
        ("Dortmund", "Cologne", 95),
        ("Cologne", "Frankfurt", 190),
        ("Frankfurt", "Stuttgart", 204),
        ("Stuttgart", "Munich", 220),
        ("Munich", "Dresden", 463),
        ("Leipzig", "Dresden", 121),
        ("Leipzig", "Frankfurt", 400),
        ("Hannover", "Frankfurt", 350),
        ("Hamburg", "Cologne", 424)
    ]

    for u, v, weight in weighted_edges:
        G.add_edge(u, v, weight=weight)

    return G


def dijkstra(graph, start):
    distances = {node: float("inf") for node in graph.nodes()}
    distances[start] = 0
    previous = {node: None for node in graph.nodes()}

    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        if current_distance > distances[current_node]:
            continue

        for neighbor in graph.neighbors(current_node):
            weight = graph[current_node][neighbor]["weight"]
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_node
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances, previous


def get_path(previous, start, end):
    path = []
    current = end

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    if path[0] == start:
        return path
    return None


if __name__ == "__main__":
    graph = create_weighted_graph()

    start_city = "Berlin"
    distances, previous = dijkstra(graph, start_city)

    print(f"Найкоротші шляхи від міста {start_city}:")
    print("=" * 50)

    for city in graph.nodes():
        if city == start_city:
            continue

        path = get_path(previous, start_city, city)
        print(f"\nДо {city}:")
        print(f"Шлях: {' -> '.join(path)}")
        print(f"Довжина: {distances[city]} км")