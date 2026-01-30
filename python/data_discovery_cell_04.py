import numpy as np
import pandas as pd


def build_acceptor_result(
    method_type,
    acceptor_fragment_descriptor_csv,
    operation_dictionary_csv,
    acceptor_csv,
    output_csv,
):
    descriptors_dataframe = pd.read_csv(
        acceptor_fragment_descriptor_csv, index_col=[0, 1]
    )
    operation_dataframe = pd.read_csv(operation_dictionary_csv)
    operation_dictionary = dict(
        zip(operation_dataframe["descriptor"], operation_dataframe["operation"])
    )
    acceptor_dataframe = pd.read_csv(acceptor_csv)

    descriptor_column_array = descriptors_dataframe.columns[1:]

    group_rc = pd.DataFrame(columns=descriptor_column_array)
    group_rl = pd.DataFrame(columns=descriptor_column_array)
    group_rp = pd.DataFrame(columns=descriptor_column_array)
    group_pb = pd.DataFrame(columns=descriptor_column_array)
    group_eg = pd.DataFrame(columns=descriptor_column_array)

    result_sheet_column_names_list = ["Acceptor"]
    result_sheet_column_names_list += [
        "RC_" + descriptor for descriptor in descriptor_column_array.to_list()
    ]
    result_sheet_column_names_list += [
        "PB_" + descriptor for descriptor in descriptor_column_array.to_list()
    ]
    result_sheet_column_names_list += [
        "EG_" + descriptor for descriptor in descriptor_column_array.to_list()
    ]

    if method_type == "1":
        result_sheet_column_names_list.append("sym")

    generated_dataframe = pd.DataFrame(columns=pd.Index(result_sheet_column_names_list))

    group_rc.loc[0] = [0] * len(descriptor_column_array)
    group_rl.loc[0] = [0] * len(descriptor_column_array)
    group_rp.loc[0] = [0] * len(descriptor_column_array)
    group_pb.loc[0] = [0] * len(descriptor_column_array)
    group_eg.loc[0] = [0] * len(descriptor_column_array)

    for idx, row in descriptors_dataframe.iterrows():
        if row.name[0] == "RC":
            group_rc.loc[len(group_rc)] = row[1:].values
        elif row.name[0] == "RL":
            group_rl.loc[len(group_rl)] = row[1:].values
        elif row.name[0] == "RP":
            group_rp.loc[len(group_rp)] = row[1:].values
        elif row.name[0] == "PB":
            group_pb.loc[len(group_pb)] = row[1:].values
        elif row.name[0] == "EG":
            group_eg.loc[len(group_eg)] = row[1:].values

    for idx, row in acceptor_dataframe.iterrows():
        if pd.isna(row["acceptor"]):
            break

        new_row = [row["acceptor"]]

        rc_descript_value = group_rc.loc[row["RC"]].copy()
        if not pd.isna(row["RL"]):
            rl_descript_value = group_rl.loc[row["RL"]].copy()
            rp_descript_value = group_rp.loc[row["RP"]].copy()

        pb_descript_value = group_pb.loc[row["PB"]].copy()
        eg_descript_value = group_eg.loc[row["EG"]].copy()

        if not pd.isna(row["RL"]):
            for column_key in descriptor_column_array:
                op = operation_dictionary[column_key]
                if op == "max":
                    rc_descript_value[column_key] = max(
                        rc_descript_value[column_key],
                        rl_descript_value[column_key],
                        rp_descript_value[column_key],
                    )
                elif op == "min":
                    rc_descript_value[column_key] = min(
                        rc_descript_value[column_key],
                        rl_descript_value[column_key],
                        rp_descript_value[column_key],
                    )
                elif op == "avg":
                    rc_descript_value[column_key] = (
                        rc_descript_value[column_key]
                        + rl_descript_value[column_key]
                        + rp_descript_value[column_key]
                    ) / 3
                elif op == "sum":
                    rc_descript_value[column_key] = (
                        rc_descript_value[column_key]
                        + rl_descript_value[column_key]
                        + rp_descript_value[column_key]
                    )

        new_row += rc_descript_value.to_list()
        new_row += pb_descript_value.to_list()
        new_row += eg_descript_value.to_list()

        if method_type == "1":
            new_row += [str(0 if np.isnan(row["sym"]) else int(row["sym"]))]

        generated_dataframe.loc[len(generated_dataframe)] = new_row

    generated_dataframe.to_csv(output_csv, index=False)
    return output_csv
