import networkx as nx
import matplotlib.pyplot as plt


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


def analyze_graph(G):
    print("АНАЛІЗ ГРАФА")
    print("=" * 40)
    print(f"Кількість вершин: {G.number_of_nodes()}")
    print(f"Кількість ребер: {G.number_of_edges()}")

    print("\nСтупені вершин:")
    for node, degree in G.degree():
        print(f"{node}: {degree}")

    print("\nСписок ребер:")
    for edge in G.edges():
        print(edge)


def draw_graph(G):
    plt.figure(figsize=(12, 8))
    pos = nx.spring_layout(G, seed=42)

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_size=2500,
        font_size=10,
        font_weight="bold"
    )

    plt.title("Транспортна мережа великих міст Німеччини")
    plt.show()


if __name__ == "__main__":
    graph = create_graph()
    analyze_graph(graph)
    draw_graph(graph)