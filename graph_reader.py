import networkx as nx

def read_graph(filename):
    G = nx.Graph()

    with open(filename, "r") as file:
        number_of_vertices = int(file.readline())

        G.add_nodes_from(range(1, number_of_vertices + 1))

        for line in file:
            u, v = map(int, line.split())
            G.add_edge(u, v)

    return G


# Read our first graph
G = read_graph("data/cycle6.txt")

print("Vertices:", list(G.nodes()))
print("Edges:", list(G.edges()))
print("Number of vertices:", G.number_of_nodes())
print("Number of edges:", G.number_of_edges())