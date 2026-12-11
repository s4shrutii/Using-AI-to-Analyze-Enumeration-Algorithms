import csv
import time
from pathlib import Path

from graph_reader import read_graph
from cds_enumerator import enumerate_minimal_cds


# Locate the project folders
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"
RESULTS_DIR = PROJECT_DIR / "results"


def run_experiments():

    RESULTS_DIR.mkdir(exist_ok=True)

    results = []

    # Find all graph files in the data folder
    graph_files = sorted(DATA_DIR.glob("*.txt"))

    for graph_file in graph_files:

        print("\nTesting:", graph_file.name)

        # Read the graph
        G = read_graph(graph_file)

        # Measure enumeration time
        start_time = time.perf_counter()

        minimal_cds = enumerate_minimal_cds(G)

        end_time = time.perf_counter()

        runtime = end_time - start_time

        # Store experimental results
        result = {
            "Graph": graph_file.stem,
            "Vertices": G.number_of_nodes(),
            "Edges": G.number_of_edges(),
            "Minimal CDS Count": len(minimal_cds),
            "Runtime (seconds)": round(runtime, 6)
        }

        results.append(result)

        print("Vertices:", result["Vertices"])
        print("Edges:", result["Edges"])
        print("Minimal CDS count:", result["Minimal CDS Count"])
        print("Runtime:", result["Runtime (seconds)"], "seconds")

    # Save results as a CSV file
    output_file = RESULTS_DIR / "minimal_cds_results.csv"

    with open(output_file, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "Graph",
                "Vertices",
                "Edges",
                "Minimal CDS Count",
                "Runtime (seconds)"
            ]
        )

        writer.writeheader()
        writer.writerows(results)

    print("\nAll experiments completed!")
    print("Results saved to:", output_file)


if __name__ == "__main__":
    run_experiments()
