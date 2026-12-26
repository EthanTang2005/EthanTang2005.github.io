# Yichen Tang

[Research website](https://ethantang2005.github.io/) · [GitHub profile](https://github.com/EthanTang2005)

This is a static site about my work in chemistry and machine learning. Open `index.html` directly to preview it. GitHub Pages publishes the root of `main`. The structure switch, project notes and navigation work without JavaScript.

## The ligand on the homepage

The original 2D and 3D views show ligand L21 from [NiAsymCoupling v2.0.0](https://github.com/EthanTang2005/NiAsymCoupling/releases/tag/v2.0.0), record `ACS2024-HTE-R001-L21`. The reported reaction comes from [Gao et al., ACS Catalysis (2024)](https://doi.org/10.1021/acscatal.4c04277).

The 2D drawing uses the record’s ligand SMILES. I generated the 3D illustration from one free-ligand conformer using RDKit 2025.03.3, ETKDGv3 and MMFF94s. Both views retain the two S stereocenters. The modeled geometry illustrates one possible conformation of the unbound molecule.

The additional mirror view reflects the conformer across the yz plane. The [RDKit example](examples/) includes the coordinates and checks the configurations after renumbering and reflection. This example illustrates stereochemistry separately from the thesis models.

The [TLC Pool repository](https://github.com/EthanTang2005/TLC_POOL) documents the chromatography calculations, scope and retrospective benchmark.
