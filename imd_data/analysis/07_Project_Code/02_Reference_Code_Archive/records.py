"""records.py - record-breaking statistics for gridded annual series.
All functions take a NumPy array X with shape (n_years, n_cells):
one column per grid cell, one row per year, no missing values."""
import numpy as np

def record_flags(X, upper=True):
    """True where a year sets a new record (strictly larger than all earlier years).
    Year 1 is always a record by definition."""
    Y = X if upper else -X
    prev_max = np.maximum.accumulate(Y, axis=0)            # running maximum up to each year
    flags = np.zeros_like(Y, dtype=bool)
    flags[0] = True
    flags[1:] = Y[1:] > prev_max[:-1]                       # beats every earlier value
    return flags

def expected_records(n_years):
    """Expected probability of a record in year n under i.i.d. = 1/n (n = 1, 2, ...)."""
    return 1.0 / np.arange(1, n_years + 1)

def record_margin(X, sigma):
    """Margin by which each record beats the previous record, in units of sigma (per cell).
    NaN where no record (and in year 1, which has no previous record)."""
    prev_max = np.maximum.accumulate(X, axis=0)
    m = np.full(X.shape, np.nan)
    new = X[1:] > prev_max[:-1]
    m[1:][new] = ((X[1:] - prev_max[:-1]) / sigma)[new]
    return m

def count_in_window(flags, i0, i1):
    """Number of records per cell in rows i0..i1-1 (Python slicing)."""
    return flags[i0:i1].sum(axis=0)

def permutation_null(X, stat_fn, n_perm=2000, seed=42):
    """Shuffle WHOLE YEARS (rows) together across all cells, which keeps the spatial
    correlation between cells, and recompute stat_fn(X_perm) each time."""
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n_perm):
        idx = rng.permutation(X.shape[0])
        out.append(stat_fn(X[idx]))
    return np.array(out)
