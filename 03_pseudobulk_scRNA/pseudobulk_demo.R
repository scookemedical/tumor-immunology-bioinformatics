#' Pseudobulk differential expression demo
#'
#' This script uses the public `ifnb` PBMC dataset from SeuratData (Kang et al.,
#' Nat Biotechnol 2018) to show a basic pseudobulk workflow with Seurat,
#' DESeq2, and fgsea.

suppressPackageStartupMessages({
  library(Seurat)
  library(SeuratData)
  library(DESeq2)
  library(fgsea)
  library(msigdbr)
  library(dplyr)
  library(tibble)
  library(ggplot2)
})

set.seed(42)

# 1. Load the public ifnb PBMC dataset
# InstallData("ifnb")  # run once, first time only
ifnb <- LoadData("ifnb")

# Keep the preprocessing light for this example.
ifnb[["percent.mt"]] <- PercentageFeatureSet(ifnb, pattern = "^MT-")
ifnb <- subset(ifnb, subset = nFeature_RNA > 200 & nFeature_RNA < 2500 & percent.mt < 5)
ifnb <- NormalizeData(ifnb, verbose = FALSE)

# 2. Aggregate counts to pseudobulk per (condition, cell type)

target_celltype <- "CD4 Naive T"
bulk <- AggregateExpression(
  ifnb,
  assays = "RNA",
  return.seurat = FALSE,
  group.by = c("stim", "seurat_annotations"),
  slot = "counts"
)$RNA

# Subset to the cell type of interest
keep_cols <- grep(target_celltype, colnames(bulk), fixed = TRUE)
counts <- bulk[, keep_cols, drop = FALSE]

# Parse condition from names like "<stim>_<celltype>".
cond <- sub("_.*", "", colnames(counts))
coldata <- data.frame(condition = factor(cond, levels = c("CTRL", "STIM")),
                      row.names = colnames(counts))

cat("Pseudobulk samples for", target_celltype, ":\n")
print(coldata)

# 3. DESeq2 differential expression
# Filter out genes with very low counts.
keep <- rowSums(counts >= 5) >= 2
counts <- counts[keep, ]

dds <- DESeqDataSetFromMatrix(countData = counts, colData = coldata,
                              design = ~ condition)
dds <- DESeq(dds)
res <- results(dds, name = "condition_STIM_vs_CTRL")
res_df <- as.data.frame(res) %>%
  rownames_to_column("gene") %>%
  arrange(padj)

cat("\nTop 15 DEGs (STIM vs CTRL) in", target_celltype, ":\n")
print(head(res_df, 15))

# 4. fGSEA with Hallmark gene sets
# Rank genes by the Wald statistic for fGSEA.
ranks <- res_df %>%
  filter(!is.na(stat)) %>%
  { setNames(.$stat, .$gene) }

# Hallmark gives a compact set of interpretable pathways.
hallmark <- msigdbr(species = "Homo sapiens", category = "H") %>%
  split(x = .$gene_symbol, f = .$gs_name)

fgsea_res <- fgsea(pathways = hallmark, stats = ranks,
                   minSize = 10, maxSize = 500)
fgsea_res <- fgsea_res %>%
  as.data.frame() %>%
  arrange(padj)

cat("\nTop 10 enriched Hallmark pathways:\n")
print(head(fgsea_res[, c("pathway", "NES", "padj", "size")], 10))

# 5. Save outputs
dir.create("results", showWarnings = FALSE)
write.csv(res_df, "results/deseq2_STIM_vs_CTRL_CD4NaiveT.csv", row.names = FALSE)
write.csv(as.data.frame(fgsea_res)[, c("pathway", "NES", "pval", "padj", "size")],
          "results/fgsea_hallmark_CD4NaiveT.csv", row.names = FALSE)

# Plot top pathways
p <- fgsea_res %>%
  head(10) %>%
  ggplot(aes(x = reorder(pathway, NES), y = NES,
             fill = ifelse(NES > 0, "up", "down"))) +
  geom_col() +
  coord_flip() +
  scale_fill_manual(values = c(up = "#C0392B", down = "#2980B9"), guide = "none") +
  labs(x = NULL, y = "Normalized enrichment score",
       title = paste("Top Hallmark pathways: STIM vs CTRL in", target_celltype)) +
  theme_minimal(base_size = 11)

ggsave("results/fgsea_top_pathways.png", p, width = 7, height = 5, dpi = 150)

cat("\nOutputs written to results/\n")
