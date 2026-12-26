# A mirror test for ligand L21

How can we tell whether a change comes from stereochemistry or just the order of atoms in a file? The [interactive figure](https://ethantang2005.github.io/#ligand) shows the original ligand and a computer-generated reflection. This small RDKit example checks both transformations using the coordinates behind the figure.

## Run the check

Save [chirality.py](chirality.py) and [l21.sdf](l21.sdf) in the same directory. With Python and RDKit installed, run the following command from that directory.

```sh
python3 chirality.py
```

| Input | Original atom 6 | Original atom 17 |
| --- | --- | --- |
| L21 | S | S |
| Atom order reversed | S | S |
| Coordinates reflected across the yz plane | R | R |

The script removes stored stereochemical assignments and derives the configurations again from the 3D coordinates. After reversing the atom list, it maps each center back to its original one-based SDF number. Reflecting the coordinates changes the handedness of both centers while preserving all interatomic distances.

The example checks molecular geometry only. It makes no prediction of product configuration or enantiomeric excess.

## Source

I used the ligand SMILES in record `ACS2024-HTE-R001-L21` from [NiAsymCoupling v2.0.0](https://github.com/EthanTang2005/NiAsymCoupling/releases/tag/v2.0.0), linked to [Gao et al., ACS Catalysis (2024)](https://doi.org/10.1021/acscatal.4c04277). The SDF contains one calculated free-ligand conformer generated with RDKit ETKDGv3 and MMFF94s. The mirror image is a geometric transformation of this conformer.
