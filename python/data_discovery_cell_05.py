import pandas as pd


def build_ml_dataset(
    experimental_csv,
    sym_code_csv,
    donor_result_csv,
    acceptor_result_csv,
    output_csv,
):
    experimental_data_set_dataframe = pd.read_csv(experimental_csv)
    sym_code_dectionary_dataframe = pd.read_csv(sym_code_csv)
    donor_descriptors_dataframe = pd.read_csv(donor_result_csv, dtype={"sym_code": str})
    acceptor_descriptors_dataframe = pd.read_csv(acceptor_result_csv)

    ml_data_set_column_array = (
        experimental_data_set_dataframe.columns[2:]
        .append(pd.Index(["symmetry_code"]))
        .append(donor_descriptors_dataframe.columns[1:-1])
        .append(acceptor_descriptors_dataframe.columns[1:-1])
    )

    ml_data_set_dataframe = pd.DataFrame(columns=pd.Index(ml_data_set_column_array))

    for idx, row in experimental_data_set_dataframe.iterrows():
        new_row = [row["D:A ratio"]]
        new_row += [row["Concentration(wt%)"]]
        new_row += [row["Thickness"]]
        new_row += [row["T.A. Temp"]]
        new_row += [row["PCE"]]
        new_row += [row["Device Structure_encoded"]]
        new_row += [row["Solvent_encoded"]]

        donor_sym = (
            donor_descriptors_dataframe[donor_descriptors_dataframe["Donor"] == row["D1"]]
            .values[0][-1:][0]
        )
        acceptor_sym = str(
            acceptor_descriptors_dataframe[
                acceptor_descriptors_dataframe["Acceptor"] == row["A1"]
            ]
            .values[0][-1:][0]
        )
        sym_sum = donor_sym + acceptor_sym
        new_row += [
            sym_code_dectionary_dataframe.loc[
                sym_code_dectionary_dataframe["sym"] == int(sym_sum), "code"
            ].iloc[0]
        ]

        donor_descriptors = (
            donor_descriptors_dataframe[donor_descriptors_dataframe["Donor"] == row["D1"]]
            .values[0][1:-1]
        )
        new_row += [d for d in donor_descriptors]

        acceptor_descriptors = (
            acceptor_descriptors_dataframe[
                acceptor_descriptors_dataframe["Acceptor"] == row["A1"]
            ]
            .values[0][1:-1]
        )
        new_row += [a for a in acceptor_descriptors]

        ml_data_set_dataframe.loc[len(ml_data_set_dataframe)] = new_row

    ml_data_set_dataframe.to_csv(output_csv, index=False)
    return output_csv
