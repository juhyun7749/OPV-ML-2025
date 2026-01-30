import statistics

import numpy as np
import pandas as pd
import stk
from rdkit import Chem
from rdkit.Chem import AllChem, Descriptors

from data_discovery_cell_01 import robust_energy


def build_acceptor_fragment_descriptors(acceptor_smiles_csv, output_csv):
    smiles_dataframe = pd.read_csv(acceptor_smiles_csv)

    descriptors_list = []
    for idx in range(len(smiles_dataframe["SMILES"])):
        smiles = smiles_dataframe["SMILES"][idx]
        mol = Chem.MolFromSmiles(smiles)

        if mol is None:
            mol = Chem.MolFromSmiles(smiles, sanitize=False)

        mol = Chem.AddHs(mol, addCoords=True)
        row_dic = {}

        for name, fn in Descriptors._descList:
            row_dic[name] = fn(mol)

        try:
            AllChem.ComputeGasteigerCharges(mol)
            charges = [
                mol.GetAtomWithIdx(i).GetDoubleProp("_GasteigerCharge")
                for i in range(mol.GetNumAtoms())
            ]
            row_dic["GasteigerChargeMax"] = max(charges)
            row_dic["GasteigerChargeMin"] = min(charges)
            row_dic["GasteigerChargeMedian"] = statistics.median(charges)
            row_dic["GasteigerChargeVariance"] = statistics.variance(charges)
            row_dic["GasteigerChargeStd"] = np.std(charges)
        except Exception as e:
            row_dic["GasteigerChargeMax"] = None
            row_dic["GasteigerChargeMin"] = None
            row_dic["GasteigerChargeMedian"] = None
            row_dic["GasteigerChargeVariance"] = None
            row_dic["GasteigerChargeStd"] = None
            print(f"[Gasteiger failed] idx={idx}, SMILES={smiles}\n{e}")

        has_br = any(atom.GetSymbol() == "Br" for atom in mol.GetAtoms())
        has_i = any(atom.GetSymbol() == "I" for atom in mol.GetAtoms())
        factories = []
        if has_br:
            factories.append(stk.BromoFactory())
        if has_i:
            factories.append(stk.IodoFactory())

        mmff_energy, uff_energy, method = robust_energy(smiles, factories)
        row_dic["MMFFenergy"] = mmff_energy
        row_dic["UFFenergy"] = uff_energy

        if method == "failed":
            print(f"[stk energy prediction failed] idx={idx}, SMILES={smiles}")

        descriptors_list.append(row_dic)

    descriptors_dataframe = pd.DataFrame(descriptors_list)
    descriptors_dataframe = descriptors_dataframe.loc[
        :, (descriptors_dataframe != 0).any(axis=0)
    ]
    full_data = pd.concat(
        [smiles_dataframe.reset_index(drop=True), descriptors_dataframe.reset_index(drop=True)],
        axis=1,
    )

    full_data.to_csv(output_csv, index=False)
    return output_csv
