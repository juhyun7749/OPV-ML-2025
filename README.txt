Overview
This repository contains a Jupyter-based workflow for building donor/acceptor descriptors and a Python script version generated from the notebook.

jupyter/
- data_discovery.ipynb: Source notebook with the full workflow (6 code cells).
- CSV datasets and dictionaries used/produced by the notebook, including:
  - 1.cell_method1_donor_fragment_smiles.csv, 1.cell_method2_donor_fragment_smiles.csv
  - 2.cell_acceptor_fragment_smiles.csv
  - 1.cell_donor_fragments_descriptor_dictionary.csv
  - 2.cell_acceptor_fragments_descriptor_dictionary.csv
  - 3.cell_method1_donor.csv, 3.cell_method2_donor.csv
  - 3.cell_donor_result.csv, 4.cell_acceptor_result.csv, 4.cell_acceptor.csv
  - experimental_data_set.csv, ml_data_set.csv
  - operation_dictionary.csv, sym_code_dictionary.csv, sym_code_dictionary copy.csv

python/
- data_discovery.py: Orchestrates the pipeline with explicit inputs/outputs per module.
- data_discovery_cell_01.py: Build donor fragment descriptors.
- data_discovery_cell_02.py: Build acceptor fragment descriptors.
- data_discovery_cell_03.py: Build donor result descriptors by method.
- data_discovery_cell_04.py: Build acceptor result descriptors.
- data_discovery_cell_05.py: Build ML dataset by joining experimental data and descriptors.
- data_discovery_cell_06.py: Train/evaluate the XGBoost model.
- CSV copies: All .csv files from jupyter/ were copied here so the scripts can run from this folder.

CLI example
- From the python/ directory:
  - python data_discovery.py

Notes
- Run scripts from the python/ folder so relative CSV paths resolve correctly.
