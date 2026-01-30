from pathlib import Path

from data_discovery_cell_01 import build_donor_fragment_descriptors
from data_discovery_cell_02 import build_acceptor_fragment_descriptors
from data_discovery_cell_03 import build_donor_result
from data_discovery_cell_04 import build_acceptor_result
from data_discovery_cell_05 import build_ml_dataset
from data_discovery_cell_06 import train_model


def main(method_type="1", base_dir=None, train=True):
    if base_dir is None:
        base_dir = Path(".")
    else:
        base_dir = Path(base_dir)

    donor_smiles_csv = base_dir / f"1.cell_method{method_type}_donor_fragment_smiles.csv"
    donor_fragment_csv = base_dir / "1.cell_donor_fragments_descriptor_dictionary.csv"
    acceptor_smiles_csv = base_dir / "2.cell_acceptor_fragment_smiles.csv"
    acceptor_fragment_csv = base_dir / "2.cell_acceptor_fragments_descriptor_dictionary.csv"
    operation_csv = base_dir / "operation_dictionary.csv"
    donor_csv = base_dir / f"3.cell_method{method_type}_donor.csv"
    donor_result_csv = base_dir / "3.cell_donor_result.csv"
    acceptor_csv = base_dir / "4.cell_acceptor.csv"
    acceptor_result_csv = base_dir / "4.cell_acceptor_result.csv"
    experimental_csv = base_dir / "experimental_data_set.csv"
    sym_code_csv = base_dir / "sym_code_dictionary.csv"
    ml_dataset_csv = base_dir / "ml_data_set.csv"

    build_donor_fragment_descriptors(donor_smiles_csv, donor_fragment_csv)
    build_acceptor_fragment_descriptors(acceptor_smiles_csv, acceptor_fragment_csv)
    build_donor_result(
        method_type,
        donor_fragment_csv,
        operation_csv,
        donor_csv,
        donor_result_csv,
    )
    build_acceptor_result(
        method_type,
        acceptor_fragment_csv,
        operation_csv,
        acceptor_csv,
        acceptor_result_csv,
    )
    build_ml_dataset(
        experimental_csv,
        sym_code_csv,
        donor_result_csv,
        acceptor_result_csv,
        ml_dataset_csv,
    )
    if train:
        train_model(ml_dataset_csv)


if __name__ == "__main__":
    main()
