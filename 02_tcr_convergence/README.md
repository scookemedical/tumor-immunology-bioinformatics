# 02 - TCR repertoire convergence

This notebook looks at whether a query TCR set falls near a known
antigen-reactive reference set.

## Biological context

T cells recognizing the same peptide-MHC often share receptor features such as
biased V/J usage or similar CDR3 motifs. TCRdist3 (Dash et al., *Nature* 2017;
Mayer-Blackwell et al., *eLife* 2021) gives a useful distance measure for
capturing that similarity.

In practice, you usually have a small set of **known reactive TCRs** and a much
larger **unlabeled query pool** from an experiment. Most of the query pool is
probably bystander, but some sequences may sit close to the reactive reference
set. It is also a useful example of a positive/unlabeled learning setup
(Bekker & Davis, 2020).

## What this notebook shows

`demo.ipynb` includes:

1. Loading a curated mouse TCRβ reference set for SIINFEKL/H-2Kb (20 sequences)
   and a background set of unrelated mouse TCRs (20 sequences).
2. Computing TCRdist3 pairwise distances for the combined pool.
3. Visualizing the distance structure (MDS embedding, sorted heatmap).
4. A kNN baseline: mean distance to the 3 nearest reference TCRs.
5. An RBF kernel density score based on distance to the reference set.
6. Evaluation by precision-recall AUC.

Both scoring methods separate reference from background cleanly on this curated
example set (AP = 1.00).

## Data

Curated 40-sequence reference and background set in `data/reference_tcrs.py`.

Not included: a full VDJdb dump. In a real analysis, download from
https://vdjdb.cdr3.net/ and filter on `mhc.a = "H-2Kb"` and
`antigen.epitope = "SIINFEKL"`. The same notebook structure works on the larger
filtered set as well.

## Running it

```bash
cd 02_tcr_convergence
pip install tcrdist3
jupyter notebook demo.ipynb
```

Or run the notebook from the command line:

```bash
jupyter nbconvert --to notebook --execute demo.ipynb --output demo.ipynb
```

## Possible next steps

- Estimate the positive class fraction in a larger unlabeled repertoire.
- Swap in TCR language-model embeddings instead of TCRdist features.
- Compare male and female repertoires against the same reference set.
