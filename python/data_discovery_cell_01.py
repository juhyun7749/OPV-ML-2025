import statistics

import numpy as np
import pandas as pd
import stk
import stko
from rdkit import Chem
from rdkit.Chem import AllChem, Descriptors


def robust_energy(smiles, factories=None, max_tries=50):
    if factories is None:
        factories = []

    mol = Chem.MolFromSmiles(smiles)
    mol = Chem.AddHs(mol)

    for seed in range(max_tries):
        try:
            bb = stk.BuildingBlock(
                smiles=smiles,
                functional_groups=factories,
                position_matrix=None,
            )
            mmff = stko.MMFFEnergy()
            uff = stko.UFFEnergy()
            return mmff.get_results(bb).get_energy(), uff.get_results(bb).get_energy(), "stk"
        except RuntimeError as e:
            if f"seed value of {seed}" in str(e):
                continue
            break
        except AttributeError:
            continue

    for seed in range(max_tries):
        mol_copy = Chem.Mol(mol)
        if AllChem.EmbedMolecule(mol_copy, randomSeed=seed) != 0:
            continue
        try:
            if AllChem.MMFFHasAllMoleculeParams(mol_copy):
                props = AllChem.MMFFGetMoleculeProperties(mol_copy)
                ff = AllChem.MMFFGetMoleculeForceField(mol_copy, props)
                mmff_energy = ff.CalcEnergy()
            else:
                mmff_energy = None

            if AllChem.UFFHasAllMoleculeParams(mol_copy):
                uff = AllChem.UFFGetMoleculeForceField(mol_copy)
                uff_energy = uff.CalcEnergy()
            else:
                uff_energy = None

            return mmff_energy, uff_energy, "rdkit"
        except Exception:
            continue

    return None, None, "failed"


def build_donor_fragment_descriptors(donor_smiles_csv, output_csv):
    smiles_dataframe = pd.read_csv(donor_smiles_csv)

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
