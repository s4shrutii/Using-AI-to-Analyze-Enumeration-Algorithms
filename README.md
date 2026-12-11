# Checking and Enumerating Minimal Connected Dominating Sets

## 1. Project Description
This project focuses on checking and enumerating Minimal Connected Dominating Sets (MCDS) in graphs. It uses Python to determine whether a given vertex set is a Minimal Connected Dominating Set and to enumerate all minimal connected dominating sets of a graph.

## 2. Technologies Used
- Python
- NetworkX
- itertools
- CSV
- GitHub

## 3. Project Structure
- `src/` – Contains all Python implementation files.
- `graph_reader.py` – Reads graphs from input files.
- `cds_checker.py` – Checks domination and connectivity.
- `minimality.py` – Checks whether a CDS is minimal.
- `cds_enumerator.py` – Enumerates all minimal CDSs.
- `experiment_runner.py` – Runs experiments and records results.
- `validation_test.py` – Compares the minimality-checking approaches.
- `data/` – Contains graph input files.
- `results/` – Contains experimental results in CSV format.

## 4. Installation
Install the required library using:

```bash
pip install -r requirements.txt
```

## 5. How to Run
Run the following command from the project directory:

```bash
python src/experiment_runner.py
```

The experimental results are saved in `results/minimal_cds_results.csv`.

Other modules can be executed individually for graph reading, CDS checking, enumeration and validation.

## 6. Current Progress
The implementation supports CDS checking, minimality checking and enumeration. Experiments are performed on different graph structures, and their enumeration counts and execution times are recorded.
