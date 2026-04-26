# 03 - Pseudobulk differential expression

This script shows a pseudobulk differential expression workflow using the
public `ifnb` PBMC dataset from SeuratData (Kang et al.,
*Nat Biotechnol* 2018).

## Why pseudobulk

Single-cell differential expression with per-cell models systematically
underestimates biological variance and inflates the false positive rate
because cells from the same sample are not independent replicates
(Squair et al., *Nat Commun* 2021; Murphy & Skene, *Bioinformatics* 2022).
Aggregating UMI counts to one pseudobulk per (sample, cell type) and fitting
the resulting matrix with a bulk method (DESeq2, edgeR, limma-voom) gives a
better estimate of between-sample variability for group-level contrasts.

## What this script does

`pseudobulk_demo.R`:

1. Loads the ifnb dataset and applies minimal QC.
2. Aggregates raw counts to pseudobulk per (sample, cell type) using
   Seurat v5 `AggregateExpression`.
3. Subsets to CD4 Naive T cells and fits DESeq2 with a condition
   (CTRL vs STIM) design.
4. Ranks genes by Wald statistic and runs fGSEA against the MSigDB Hallmark
   collection.
5. Writes DE and GSEA tables and a bar plot of top pathways to `results/`.

The expected top-ranked pathways are IFN-alpha and IFN-gamma response, which
fits the biology of this dataset.

## Environment

Tested with R 4.3.3, Seurat 5.4.0, DESeq2 1.42.0, fgsea 1.28.0, msigdbr 7.5.1.

Install requirements:

```r
install.packages(c("Seurat", "SeuratData", "BiocManager", "dplyr", "tibble", "ggplot2"))
BiocManager::install(c("DESeq2", "fgsea"))
install.packages("msigdbr")

# First-time only:
SeuratData::InstallData("ifnb")
```

## Running it

```bash
cd 03_pseudobulk_scRNA
Rscript pseudobulk_demo.R
```

Outputs: `results/deseq2_STIM_vs_CTRL_CD4NaiveT.csv`,
`results/fgsea_hallmark_CD4NaiveT.csv`,
`results/fgsea_top_pathways.png`.

## Possible next steps

In a larger analysis, this could be extended to integrated multi-sample
datasets, interaction terms, or repeated runs across multiple T-cell subsets.
