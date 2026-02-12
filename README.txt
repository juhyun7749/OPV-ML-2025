Overview
This repository contains code for predicting the power conversion efficiency (PCE) of organic photovoltaics (OPVs).

It generates molecular descriptors from the SMILES strings of donor and acceptor materials in the active layer, combines these descriptors with experimental performance data, and constructs a machine-learning-ready dataset.

Using this dataset, an XGBoost model is developed and trained to predict device efficiency.

jupyter/
- data_discovery.ipynb: Source notebook with the full workflow (6 code cells).
- CSV datasets and dictionaries used/produced by the notebook, including:
  - 1.cell_method1_donor_fragment_smiles.csv, 1.cell_method2_donor_fragment_smiles.csv: Donor fragment SMILES strings for method 1 or 2.
  - 2.cell_acceptor_fragment_smiles.csv: Acceptor fragment SMILES strings.
  - 1.cell_donor_fragments_descriptor_dictionary.csv: Donor fragment descriptor table generated from SMILES.
  - 2.cell_acceptor_fragments_descriptor_dictionary.csv: Acceptor fragment descriptor table generated from SMILES.
  - 3.cell_method1_donor.csv, 3.cell_method2_donor.csv: Donor composition and ratios for method 1 or 2.
  - 3.cell_donor_result.csv, 4.cell_acceptor_result.csv, 4.cell_acceptor.csv: Aggregated donor descriptors per donor entry and acceptor descriptors per acceptor entry.
  - experimental_data_set.csv, ml_data_set.csv: Experimental device conditions, target PCE and final machine-learning-ready dataset.
  - operation_dictionary.csv, sym_code_dictionary.csv: Per-descriptor aggregation rule (max/min/avg/sum) and symmetry code mapping.

python/
- data_discovery.py: Orchestrates the pipeline with explicit inputs/outputs per module.
- data_discovery_cell_01.py: Build donor fragment descriptors.
- data_discovery_cell_02.py: Build acceptor fragment descriptors.
- data_discovery_cell_03.py: Build donor result descriptors by method.
- data_discovery_cell_04.py: Build acceptor result descriptors.
- data_discovery_cell_05.py: Build ML dataset by joining experimental data and descriptors.
- data_discovery_cell_06.py: Train/evaluate the XGBoost model.

Input/Output CSVs (For both python and jupyter notebooks)
Inputs (required to start the pipeline)
- 1.cell_method1_donor_fragment_smiles.csv / 1.cell_method2_donor_fragment_smiles.csv: Donor fragment SMILES strings for method 1 or 2.
- 2.cell_acceptor_fragment_smiles.csv: Acceptor fragment SMILES strings.
- operation_dictionary.csv: Per-descriptor aggregation rule (max/min/avg/sum).
- 3.cell_method1_donor.csv / 3.cell_method2_donor.csv: Donor composition and ratios for method 1 or 2.
- 4.cell_acceptor.csv: Acceptor composition and ratios.
- experimental_data_set.csv: Experimental device conditions and target PCE.
- sym_code_dictionary.csv: Mapping from symmetry sum to encoded symmetry code.

Intermediate outputs (generated and re-used by later steps)
- 1.cell_donor_fragments_descriptor_dictionary.csv: Donor fragment descriptor table generated from SMILES.
- 2.cell_acceptor_fragments_descriptor_dictionary.csv: Acceptor fragment descriptor table generated from SMILES.
- 3.cell_donor_result.csv: Aggregated donor descriptors per donor entry.
- 4.cell_acceptor_result.csv: Aggregated acceptor descriptors per acceptor entry.

Final output
- ml_data_set.csv: Machine-learning dataset combining experimental data and descriptors.

Installation
- Using pip (recommended):
  - python -m pip install -r requirements.txt
- Note about pywin32:
  - pywin32 is Windows-only. On non-Windows systems (e.g., Ubuntu/macOS), you can ignore or remove it if installation fails.
  - The project works without pywin32 on Ubuntu/macOS.
- If you use another package manager (e.g., conda/uv/poetry), install equivalent packages from requirements.txt.
- If you run into environment issues, feel free to seek installation help using tools like ChatGPT or other language models.

CLI example
- From the python/ directory:
  - python data_discovery.py

Notes
- Run scripts from the python/ folder so relative CSV paths resolve correctly.
