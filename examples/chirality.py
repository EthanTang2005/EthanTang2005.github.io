"""Compare the stereocenters of the free ligand L21 under two transformations.

Run with RDKit and the adjacent l21.sdf. This is a geometry check only.
The input molecule comes from NiAsymCoupling v2.0.0, ACS2024-HTE-R001-L21.
"""

from pathlib import Path

from rdkit import Chem


def centers(mol, original_indices):
    """Read configurations from coordinates and match atoms by their original IDs."""
    copy = Chem.Mol(mol)
    Chem.RemoveStereochemistry(copy)
    Chem.AssignStereochemistryFrom3D(copy)
    labels = Chem.FindMolChiralCenters(
        copy, includeUnassigned=True, useLegacyImplementation=False
    )
    # Atom numbers in an SDF start at 1. RDKit indices start at 0.
    return {original_indices[i] + 1: label for i, label in labels}


def reflect(mol):
    """Reflect the coordinates in the yz plane, preserving atom identities."""
    copy = Chem.Mol(mol)
    conf = copy.GetConformer()
    for i in range(copy.GetNumAtoms()):
        point = conf.GetAtomPosition(i)
        conf.SetAtomPosition(i, (-point.x, point.y, point.z))
    Chem.RemoveStereochemistry(copy)
    Chem.AssignStereochemistryFrom3D(copy)
    return copy


def main():
    path = Path(__file__).with_name("l21.sdf")
    ligand = Chem.SDMolSupplier(str(path), removeHs=False)[0]
    if ligand is None or not ligand.GetNumConformers() or not ligand.GetConformer().Is3D():
        raise ValueError("Expected the supplied 3D ligand in l21.sdf")

    ids = list(range(ligand.GetNumAtoms()))
    reverse = ids[::-1]
    cases = [
        ("Original", ligand, ids, {6: "S", 17: "S"}),
        ("Renumbered", Chem.RenumberAtoms(ligand, reverse), reverse, {6: "S", 17: "S"}),
        ("Reflected", reflect(ligand), ids, {6: "R", 17: "R"}),
    ]
    for name, molecule, mapping, expected in cases:
        labels = centers(molecule, mapping)
        if labels != expected:
            raise ValueError(f"{name} gave {labels}, expected {expected}")
        print(f"{name:10}  atom 6 = {labels[6]}  atom 17 = {labels[17]}")


if __name__ == "__main__":
    main()
