import networkx as nx
from graph_reader import read_graph
from cds_checker import is_cds


def is_minimal_cds(G, S, assume_cds=False):

    S = set(S)

    # Check CDS only when it has not already been verified
    if not assume_cds and not is_cds(G, S):
        return False

    # Find articulation points in the selected subgraph
    subgraph = G.subgraph(S)
    articulation = set(nx.articulation_points(subgraph))

    # Find selected vertices with at least one private neighbour
    private_owners = set()

    for vertex in G.nodes():

        # Selected vertices that dominate this vertex
        dominators = set(G.neighbors(vertex)) & S

        if vertex in S:
            dominators.add(vertex)

        # Exactly one selected vertex dominates this vertex
        if len(dominators) == 1:
            private_owners.update(dominators)

    # Every selected vertex must be essential
    for vertex in S:

        if vertex not in articulation and vertex not in private_owners:
            return False

    return True


if __name__ == "__main__":

    G = read_graph("data/g33.txt")

    S1 = {1, 2, 3, 4}
    S2 = {1, 2, 3, 4, 5}

    print("S1:", S1)
    print("Is minimal CDS:", is_minimal_cds(G, S1))

    print()

    print("S2:", S2)
    print("Is minimal CDS:", is_minimal_cds(G, S2))
