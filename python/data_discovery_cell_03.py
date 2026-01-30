import pandas as pd


def build_donor_result(
    method_type,
    fragment_descriptor_csv,
    operation_dictionary_csv,
    donor_csv,
    output_csv,
):
    fragment_dictionary_dataframe = pd.read_csv(
        fragment_descriptor_csv, index_col=[0, 1]
    )
    operation_dictionary_dataframe = pd.read_csv(operation_dictionary_csv)
    operation_dictionary = dict(
        zip(
            operation_dictionary_dataframe["descriptor"],
            operation_dictionary_dataframe["operation"],
        )
    )
    donor_dataframe = pd.read_csv(donor_csv)

    descriptor_column_array = fragment_dictionary_dataframe.columns[1:]

    if method_type == "1":
        group_bb = pd.DataFrame(columns=descriptor_column_array)
        group_sc = pd.DataFrame(columns=descriptor_column_array)

        result_sheet_column_names_list = ["Donor"]
        result_sheet_column_names_list += [
            "1_" + name for name in descriptor_column_array.to_list()
        ]
        result_sheet_column_names_list += [
            "2_" + name for name in descriptor_column_array.to_list()
        ]
        result_sheet_column_names_list += [
            "3_" + name for name in descriptor_column_array.to_list()
        ]
        result_sheet_column_names_list += [
            "4_" + name for name in descriptor_column_array.to_list()
        ]
        result_sheet_column_names_list += ["sym_code"]

        generated_df = pd.DataFrame(columns=pd.Index(result_sheet_column_names_list))

        group_bb.loc[0] = [0] * len(descriptor_column_array)
        group_sc.loc[0] = [0] * len(descriptor_column_array)

        for idx, row in fragment_dictionary_dataframe.iterrows():
            if row.name[0] == "BB":
                group_bb.loc[len(group_bb)] = row[1:].values
            else:
                group_sc.loc[len(group_sc)] = row[1:].values

        donor_column_index = [
            ["BB1", "SC1"],
            ["BB2", "SC2"],
            ["BB3", "SC3"],
            ["BB4", "SC4"],
        ]

        for idx, row in donor_dataframe.iterrows():
            if pd.isna(row["Donor"]):
                break

            a_descriptors = []
            b_descriptors = []
            sym_sum = ""

            new_row = [row["Donor"]]
            ratioa = row["ratio"]

            for col_idx, col in enumerate(donor_column_index):
                descriptor_dict = {}

                bb_descript_value = group_bb.loc[row[donor_column_index[col_idx][0]]].copy()
                sc_descript_value = group_sc.loc[row[donor_column_index[col_idx][1]]].copy()

                if col_idx == 0:
                    num_value = row["num"]
                    sym_value = row["sym"]
                else:
                    num_value = row["num." + str(col_idx)]
                    sym_value = row["sym." + str(col_idx)]

                if num_value > 0:
                    for column_key in descriptor_column_array:
                        op = operation_dictionary[column_key]
                        if op == "max":
                            descriptor_dict[column_key] = max(
                                bb_descript_value[column_key],
                                sc_descript_value[column_key],
                            )
                        elif op == "min":
                            descriptor_dict[column_key] = min(
                                bb_descript_value[column_key],
                                sc_descript_value[column_key],
                            )
                        elif op == "avg":
                            descriptor_dict[column_key] = (
                                bb_descript_value[column_key]
                                + sc_descript_value[column_key] * num_value
                            ) / (1 + num_value)
                        elif op == "sum":
                            descriptor_dict[column_key] = (
                                bb_descript_value[column_key]
                                + sc_descript_value[column_key] * num_value
                            )
                else:
                    for column_key in descriptor_column_array:
                        descriptor_dict[column_key] = bb_descript_value[column_key]

                a_descriptors += list(descriptor_dict.values())
                sym_sum += str(sym_value)

            ratiob = row["ratio.1"]

            for col_idx, col in enumerate(donor_column_index):
                descriptor_dict = {}

                bb_descript_value = group_bb.loc[
                    row[donor_column_index[col_idx][0] + ".1"]
                ].copy()
                sc_descript_value = group_sc.loc[
                    row[donor_column_index[col_idx][1] + ".1"]
                ].copy()

                num_value = row["num." + str(col_idx + 4)]
                sym_value = row["sym." + str(col_idx + 4)]

                if num_value > 0:
                    for column_key in descriptor_column_array:
                        op = operation_dictionary[column_key]
                        if op == "max":
                            descriptor_dict[column_key] = max(
                                bb_descript_value[column_key],
                                sc_descript_value[column_key],
                            )
                        elif op == "min":
                            descriptor_dict[column_key] = min(
                                bb_descript_value[column_key],
                                sc_descript_value[column_key],
                            )
                        elif op == "avg":
                            descriptor_dict[column_key] = (
                                bb_descript_value[column_key]
                                + sc_descript_value[column_key] * num_value
                            ) / (1 + num_value)
                        elif op == "sum":
                            descriptor_dict[column_key] = (
                                bb_descript_value[column_key]
                                + sc_descript_value[column_key] * num_value
                            )
                else:
                    for column_key in descriptor_column_array:
                        descriptor_dict[column_key] = bb_descript_value[column_key]

                b_descriptors += list(descriptor_dict.values())
                sym_sum += str(sym_value)

            new_row += [a * ratioa + b * ratiob for a, b in zip(a_descriptors, b_descriptors)]
            new_row += [sym_sum]
            generated_df.loc[len(generated_df)] = new_row
    else:
        part_1 = pd.DataFrame(columns=descriptor_column_array)
        part_2 = pd.DataFrame(columns=descriptor_column_array)
        part_3 = pd.DataFrame(columns=descriptor_column_array)
        part_4 = pd.DataFrame(columns=descriptor_column_array)

        result_sheet_column_names_list = ["Donor"]
        result_sheet_column_names_list += [
            "1_" + name for name in descriptor_column_array.to_list()
        ]
        result_sheet_column_names_list += [
            "2_" + name for name in descriptor_column_array.to_list()
        ]
        result_sheet_column_names_list += [
            "3_" + name for name in descriptor_column_array.to_list()
        ]
        result_sheet_column_names_list += [
            "4_" + name for name in descriptor_column_array.to_list()
        ]

        generated_df = pd.DataFrame(columns=pd.Index(result_sheet_column_names_list))

        part_1.loc[0] = [0] * len(descriptor_column_array)
        part_2.loc[0] = [0] * len(descriptor_column_array)
        part_3.loc[0] = [0] * len(descriptor_column_array)
        part_4.loc[0] = [0] * len(descriptor_column_array)

        for idx, row in fragment_dictionary_dataframe.iterrows():
            if row.name[0] == "Part 1":
                part_1.loc[len(part_1)] = row[1:].values
            elif row.name[0] == "Part 2":
                part_2.loc[len(part_2)] = row[1:].values
            elif row.name[0] == "Part 3":
                part_3.loc[len(part_3)] = row[1:].values
            else:
                part_4.loc[len(part_4)] = row[1:].values

        for idx, row in donor_dataframe.iterrows():
            new_row = [row["Donor"]]

            ratioa = row["ratio"]
            ratiob = row["ratio.1"]

            new_row += [
                a * ratioa + b * ratiob
                for a, b in zip(
                    part_1.loc[row["Scaffold1"]].to_list(),
                    part_1.loc[row["Scaffold1.1"]].to_list(),
                )
            ]
            new_row += [
                a * ratioa + b * ratiob
                for a, b in zip(
                    part_2.loc[row["Scaffold2"]].to_list(),
                    part_2.loc[row["Scaffold2.1"]].to_list(),
                )
            ]
            new_row += [
                a * ratioa + b * ratiob
                for a, b in zip(
                    part_3.loc[row["Scaffold3"]].to_list(),
                    part_3.loc[row["Scaffold3.1"]].to_list(),
                )
            ]
            new_row += [
                a * ratioa + b * ratiob
                for a, b in zip(
                    part_4.loc[row["Scaffold4"]].to_list(),
                    part_4.loc[row["Scaffold4.1"]].to_list(),
                )
            ]

            generated_df.loc[len(generated_df)] = new_row

    generated_df.to_csv(output_csv, index=False)
    return output_csv
