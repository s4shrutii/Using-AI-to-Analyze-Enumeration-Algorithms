import networkx as nx
from graph_reader import read_graph


# Check whether S is a Connected Dominating Set
def is_cds(G, S):
    return (
        is_dominating_set(G, S)
        and is_connected_set(G, S)
    )


# Check whether every vertex is dominated
def is_dominating_set(G, S):
    dominated = set(S)

    for vertex in S:
        dominated.update(G.neighbors(vertex))

    return dominated == set(G.nodes())


# Check whether the selected vertices are connected
def is_connected_set(G, S):
    if not S:
        return False

    subgraph = G.subgraph(S)

    return nx.is_connected(subgraph)


# Run examples only when this file is executed directly
if __name__ == "__main__":

    G = read_graph("data/g33.txt")

    S1 = {1, 2, 3, 4}
    S2 = {1, 3, 5}

    print("S1 is a CDS:", is_cds(G, S1))
    print("S2 is a CDS:", is_cds(G, S2))
