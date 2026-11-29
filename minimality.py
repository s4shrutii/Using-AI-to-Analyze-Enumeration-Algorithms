from graph_reader import read_graph
from cds_checker import is_cds
from itertools import combinations

def is_minimal_cds(G, S):

    # First, check whether S is a CDS
    S = set(S)

    if not is_cds(G, S):
        return False

    vertices = list(S)

    # Generate all proper subsets of S
    for size in range(len(vertices)):

        for subset in combinations(vertices, size):

            smaller_set = set(subset)

            # Check whether the smaller subset is also a CDS
            if is_cds(G, smaller_set):
                return False

    # No proper subset is a CDS
    return True


# Read the graph
G = read_graph("data/cycle6.txt")


# Test example 1
S1 = {1, 2, 3, 4}

print("S1:", S1)
print("Is minimal CDS:", is_minimal_cds(G, S1))


print()


# Test example 2
S2 = {1, 2, 3, 4, 5}

print("S2:", S2)
print("Is minimal CDS:", is_minimal_cds(G, S2))



# # Check whether S is a minimal connected dominating set(This checks only single-vertex removals.)
# def is_minimal_cds(G, S):

#     # First, S must be a CDS
#     if not is_cds(G, S):
#         return False

#     # Try removing each selected vertex
#     for vertex in S:

#         smaller_set = set(S) - {vertex}

#         # If the smaller set is still a CDS,
#         # then S is not minimal
#         if is_cds(G, smaller_set):
#             return False

#     # No vertex can be removed while keeping a CDS
#     return True
