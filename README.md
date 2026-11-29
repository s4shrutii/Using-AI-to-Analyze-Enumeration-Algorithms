# Checking and Enumerating Minimal Connected Dominating Sets

## 1. Project Description
This project focuses on checking and analysing Minimal Connected Dominating Sets (MCDS) in graphs. The goal is to develop a Python program that determines whether a given vertex set is a Minimal Connected Dominating Set.

## 2. Technologies Used
- Python
- NetworkX
- itertools
- GitHub

## 3. Project Structure
- `graph_reader.py` – Reads graphs from input files.
- `cds_checker.py` – Checks domination and connectivity.
- `minimality.py` – Checks whether a CDS is minimal.
- `data/` – Contains graph input files.

## 4. Installation
Install the required library using:

```bash
pip install networkx
```

## 5. How to Run
Run the Python files from the project directory:

```bash
python graph_reader.py
python cds_checker.py
python minimality.py
```

## 6. Current Progress and Future Work
Currently, the program can check whether a given vertex set is a Minimal Connected Dominating Set. Future work includes finding and enumerating all Minimal Connected Dominating Sets for small graphs.