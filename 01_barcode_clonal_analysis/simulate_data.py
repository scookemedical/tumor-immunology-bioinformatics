"""
Generate synthetic barcode counts for a simple tumor clonal tracking example.

The simulation includes immune-competent (IC) and T cell-depleted (TCD)
cohorts, with clone-specific fitness effects applied only in the IC group.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

# Default experimental layout
DEFAULT_N_BARCODES = 20
DEFAULT_N_MICE_PER_COHORT = 6
DEFAULT_TOTAL_READS_PER_TUMOR = 50_000
DEFAULT_SEED = 42


def _build_default_fitness(n_barcodes: int, rng: np.random.Generator) -> np.ndarray:
    """Assign a default range of clone-specific fitness values."""
    fitness = np.ones(n_barcodes)
    fitness[0:3]   = rng.uniform(0.10, 0.30, 3)
    fitness[3:8]   = rng.uniform(0.40, 0.70, 5)
    fitness[8:15]  = rng.uniform(0.85, 1.00, 7)
    fitness[15:20] = rng.uniform(1.00, 1.05, 5)
    return fitness


def _sample_tumor_counts(
    parental_freqs: np.ndarray,
    fitness: np.ndarray,
    total_reads: int,
    dispersion: float,
    rng: np.random.Generator,
) -> np.ndarray:
    """Sample one tumor's barcode counts from parental frequencies."""
    post_selection = parental_freqs * fitness
    post_selection = post_selection / post_selection.sum()
    # Higher alpha means less mouse-to-mouse variability.
    alpha = post_selection * dispersion
    # Keep alpha away from zero so the Dirichlet draw is stable.
    alpha = np.clip(alpha, 1e-3, None)
    tumor_freqs = rng.dirichlet(alpha)
    counts = rng.multinomial(total_reads, tumor_freqs)
    return counts


def simulate_experiment(
    n_barcodes: int = DEFAULT_N_BARCODES,
    n_mice_per_cohort: int = DEFAULT_N_MICE_PER_COHORT,
    total_reads_per_tumor: int = DEFAULT_TOTAL_READS_PER_TUMOR,
    ic_dispersion: float = 40.0,
    tcd_dispersion: float = 80.0,
    fitness: np.ndarray | None = None,
    seed: int = DEFAULT_SEED,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Simulate a barcoded tumor clonal tracking experiment.

    Returns barcode-level counts and the underlying parental frequency and
    fitness values used to generate them.
    """
    rng = np.random.default_rng(seed)
    barcodes = [f"BC{i+1:02d}" for i in range(n_barcodes)]

    # Start with a near-uniform parental pool plus a little jitter.
    parental_freqs = rng.dirichlet(alpha=np.full(n_barcodes, 50.0))

    if fitness is None:
        fitness = _build_default_fitness(n_barcodes, rng)

    rows = []
    # Immune-competent cohort
    for m in range(n_mice_per_cohort):
        counts = _sample_tumor_counts(
            parental_freqs, fitness, total_reads_per_tumor, ic_dispersion, rng
        )
        for bc, c in zip(barcodes, counts):
            rows.append((bc, f"IC_m{m+1}", "IC", c))

    # T cell-depleted cohort
    neutral = np.ones(n_barcodes)
    for m in range(n_mice_per_cohort):
        counts = _sample_tumor_counts(
            parental_freqs, neutral, total_reads_per_tumor, tcd_dispersion, rng
        )
        for bc, c in zip(barcodes, counts):
            rows.append((bc, f"TCD_m{m+1}", "TCD", c))

    counts_df = pd.DataFrame(rows, columns=["barcode", "mouse_id", "cohort", "reads"])

    meta_df = pd.DataFrame({
        "barcode": barcodes,
        "parental_freq": parental_freqs,
        "fitness": fitness,
    })

    return counts_df, meta_df


if __name__ == "__main__":
    counts_df, meta_df = simulate_experiment()
    print("Counts (head):")
    print(counts_df.head())
    print("\nGround truth:")
    print(meta_df)
