# S14b: repeat the national test only in cells whose spatial roughness did not change much
import numpy as np, xarray as xr
from load import load_annual, to_matrix
from records import record_flags, expected_records, permutation_null
START = 1951
ds, valid, w = load_annual()
rough = xr.open_dataarray('../results/roughness.nc')
early = rough.sel(year=slice(START, START + 29)).mean('year')      # first 30 years of the series
late = rough.sel(year=slice(1991, 2024)).mean('year')             # test window
change = (late - early) / early                                   # relative change in roughness
for limit in [None, 0.20, 0.10]:
    keep = valid if limit is None else valid & (abs(change) <= limit)
    X, wc, s = to_matrix(ds.rx1.sel(year=slice(START, None)), keep, w.where(keep))
    years = s.year.values; e = expected_records(len(years)); i0 = int(np.where(years == 1991)[0][0])
    up = lambda M: (record_flags(M)[i0:] @ wc).sum() / e[i0:].sum()
    lo = lambda M: (record_flags(M, upper=False)[i0:] @ wc).sum() / e[i0:].sum()
    nu = permutation_null(X, up, 1000, seed=1)
    lab = 'all cells' if limit is None else f'|roughness change| <= {int(limit*100)}%'
    print(f'{lab:28s} cells={X.shape[1]:5d}  upper ratio={up(X):.3f} (95% null {np.percentile(nu,2.5):.2f}-{np.percentile(nu,97.5):.2f})  lower ratio={lo(X):.3f}')
