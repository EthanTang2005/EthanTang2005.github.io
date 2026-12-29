# Yichen Tang

[Research website](https://ethantang2005.github.io/) · [GitHub profile](https://github.com/EthanTang2005)

This is a static site about my work in chemistry, machine learning and AI agent development. Open `index.html` directly to preview it. GitHub Pages publishes the root of `main`. The interactive examples, project notes and navigation work without JavaScript.

## AI agents for research

The [agent development section](https://ethantang2005.github.io/#agents) describes AgentFlow and a research supervisor for ORCA calculations. The [review example](https://ethantang2005.github.io/#agent-example) uses three simulated states to show when a calculation can support a claim. It runs entirely in the page and has no connection to a live calculation or an agent.

## KINETIQ LAB

The [tennis project](https://ethantang2005.github.io/#tennis) includes a [two-shot example](https://ethantang2005.github.io/#rally) based on a rally I simulated. The diagram projects the ball onto the court plane. Numbers mark the two strokes and rings show where the ball bounces. The simulation supplies the coordinates and timing. The separate tracking check uses one real rally and measures positions in the video frame.

The illustration uses inline SVG and radio buttons. It works without signing in to the private analysis app or loading any footage.

## The ligand on the homepage

The original 2D and 3D views show ligand L21 from [NiAsymCoupling v2.0.0](https://github.com/EthanTang2005/NiAsymCoupling/releases/tag/v2.0.0), record `ACS2024-HTE-R001-L21`. The reported reaction comes from [Gao et al., ACS Catalysis (2024)](https://doi.org/10.1021/acscatal.4c04277).

The 2D drawing uses the record’s ligand SMILES. I generated the 3D illustration from one free-ligand conformer using RDKit 2025.03.3, ETKDGv3 and MMFF94s. Both views retain the two S stereocenters. The modeled geometry illustrates one possible conformation of the unbound molecule.

The additional mirror view reflects the conformer across the yz plane. The [RDKit example](examples/) includes the coordinates and checks the configurations after renumbering and reflection. This example illustrates stereochemistry separately from the thesis models.

The [TLC Pool repository](https://github.com/EthanTang2005/TLC_POOL) documents the chromatography calculations, scope and retrospective benchmark.
