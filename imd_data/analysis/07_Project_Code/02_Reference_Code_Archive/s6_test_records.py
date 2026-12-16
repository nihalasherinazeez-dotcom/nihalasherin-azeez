# S6: prove that records.py works on synthetic data before touching real data
import numpy as np
from records import record_flags, expected_records, permutation_null
rng = np.random.default_rng(0)
X = rng.gumbel(size=(124, 20000))           # 124 "years" x 20,000 independent "cells", no trend
f = record_flags(X)
for n in [2, 10, 50, 124]:
    print(f'year {n:3d}: observed record share {f[n-1].mean():.4f}   expected 1/n = {1/n:.4f}')
print('records per cell: %.3f  expected (harmonic number) %.3f' % (f.sum(0).mean(), expected_records(124).sum()))
Xt = X + np.linspace(0, 1, 124)[:, None]    # add a trend of one unit over 124 years
e = expected_records(124)[90:].sum()
print('record ratio 1991-2024: no trend %.2f | with trend %.2f' % (f[90:].sum(0).mean() / e,
      record_flags(Xt)[90:].sum(0).mean() / e))
# Why we shuffle whole years: compare independent and correlated fields
stat = lambda A: record_flags(A)[90:].mean(1).sum() / e
indep = rng.gumbel(size=(124, 500))
corr = rng.gumbel(size=(124, 1)) + 0.5 * rng.gumbel(size=(124, 500))   # shared "storm" signal
for name, A in [('independent', indep), ('correlated', corr)]:
    null = permutation_null(A, stat, n_perm=1000)
    print(f'{name:12s} field: 95% chance range of the ratio {np.percentile(null, 2.5):.2f} to {np.percentile(null, 97.5):.2f}')
