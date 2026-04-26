# cooke-tumor-immunology-ml

This repository has a few sample projects from my work in computational cancer
immunology. I put these together to show the kinds of questions and data I work
with most often: barcoded tumor clone tracking, TCR repertoire analysis, and
pseudobulk differential expression from single-cell RNA-seq.

Each subdirectory has its own README and can be run with the included files or
small example datasets. All data here is synthetic, public, or manually
curated for demonstration.

## Contents

**`01_barcode_clonal_analysis/`** - Python. Simulates a DNA-barcoded tumor
experiment with immune-competent and T cell-depleted cohorts, then compares
clone behavior across conditions using fold-change, a T cell-dependent filter,
Hill diversity, and fish plots.

**`02_tcr_convergence/`** - Python. Scores TCRs by how close they are to a
reference set of SIINFEKL-reactive sequences using TCRdist3. The example is
small, but the same setup can be expanded to larger public reference sets.

**`03_pseudobulk_scRNA/`** - R. A compact pseudobulk workflow using Seurat,
DESeq2, and fgsea on a public PBMC dataset.

## Environment

Python (analyses 01 and 02):

```bash
conda env create -f environment.yml
conda activate cooke-ml
```

Or with pip:

```bash
pip install -r requirements.txt
```

R (analysis 03): see `03_pseudobulk_scRNA/README.md` for package list.

## Author

Samantha Cooke, MD/PhD candidate, Department of Molecular Microbiology and
Immunology, Saint Louis University School of Medicine. ORCID:
[0009-0009-1301-5491](https://orcid.org/0009-0009-1301-5491).

## License

MIT. See `LICENSE`.
