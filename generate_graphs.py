from pathlib import Path

# Project data folder
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"

DATA_DIR.mkdir(exist_ok=True)

# Generate cycle graphs from 3 to 10 vertices
for n in range(3, 11):

    filename = DATA_DIR / f"cycle{n}.txt"

    with open(filename, "w") as file:

        # First line: number of vertices
        file.write(f"{n}\n")

        # Add cycle edges
        for vertex in range(1, n):
            file.write(f"{vertex} {vertex + 1}\n")

        # Connect last vertex to first vertex
        file.write(f"{n} 1\n")

    print(f"Created: cycle{n}.txt")

print("\nAll cycle graphs generated successfully!")
