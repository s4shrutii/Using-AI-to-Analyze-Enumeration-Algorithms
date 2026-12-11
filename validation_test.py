from itertools import combinations

from graph_reader import read_graph
from cds_checker import is_cds
from cds_enumerator import enumerate_minimal_cds


# Original minimality-checking method
def original_is_minimal_cds(G, S):

    S = set(S)

    if not is_cds(G, S):
        return False

    for vertex in S:

        smaller_set = S - {vertex}

        if is_cds(G, smaller_set):
            return False

    return True


# Original brute-force enumerator
def original_enumerator(G):

    vertices = list(G.nodes())
    results = []

    for size in range(1, len(vertices) + 1):

        for subset in combinations(vertices, size):

            S = set(subset)

            if original_is_minimal_cds(G, S):
                results.append(frozenset(S))

    return set(results)


# Compare original and optimized implementations
def validate(filename):

    G = read_graph(filename)

    original = original_enumerator(G)
    optimized = {
        frozenset(S)
        for S in enumerate_minimal_cds(G, progress_interval=0)
    }

    print("\nTesting:", filename)
    print("Original count:", len(original))
    print("Optimized count:", len(optimized))
    print("Exact match:", original == optimized)


if __name__ == "__main__":

    validate("data/g33.txt")
