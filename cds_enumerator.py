from itertools import combinations

from cds_checker import is_cds
from minimality import is_minimal_cds


def enumerate_minimal_cds(G, progress_interval=100000):

    vertices = list(G.nodes())
    minimal_cds_list = []

    total_subsets = (2 ** len(vertices)) - 1
    checked = 0

    for size in range(1, len(vertices) + 1):

        for subset in combinations(vertices, size):

            checked += 1
            S = set(subset)

            # First check whether S is a CDS
            if is_cds(G, S):

                # CDS already verified, so skip duplicate check
                if is_minimal_cds(G, S, assume_cds=True):
                    minimal_cds_list.append(S)

            # Display progress
            if progress_interval and checked % progress_interval == 0:
                print(
                    f"\rChecked {checked:,} / "
                    f"{total_subsets:,} subsets",
                    end="",
                    flush=True
                )

    print(
        f"\rChecked {checked:,} / "
        f"{total_subsets:,} subsets - Completed!"
    )

    return minimal_cds_list


if __name__ == "__main__":

    from graph_reader import read_graph

    G = read_graph("data/g33.txt")

    results = enumerate_minimal_cds(G)

    print("\nTotal number of minimal CDSs:", len(results))
