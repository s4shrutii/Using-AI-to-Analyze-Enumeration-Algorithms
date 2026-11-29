import networkx as nx

def is_cds(G, S):
    return (
        is_dominating_set(G, S)
        and is_connected_set(G, S)
    )


#This function checks whether every vertex is dominated.
def is_dominating_set(G, S):
    dominated = set(S)

    for vertex in S:
        dominated.update(G.neighbors(vertex))

    return dominated == set(G.nodes())
#This function checks whether the selected vertices cover the entire graph.
#This function checks whether the selected vertices are connected.
def is_connected_set(G, S):
    if not S:
        return False

    subgraph = G.subgraph(S)

    return nx.is_connected(subgraph)

from graph_reader import read_graph

G = read_graph("data/cycle6.txt")

S1 = {1, 2, 3, 4}
S2 = {1, 3, 5}

print("S1 is a CDS:", is_cds(G, S1))
print("S2 is a CDS:", is_cds(G, S2))