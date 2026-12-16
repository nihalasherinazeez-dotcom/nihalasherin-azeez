# S9 Foster-Stuart test, S10 record margins, S11 lower records (Rx1day, series from START)
import numpy as np, json, sys
from load import load_annual, to_matrix
from records import record_flags, expected_records, record_margin, permutation_null
VAR = sys.argv[1] if len(sys.argv) > 1 else 'rx1'
START = int(sys.argv[2]) if len(sys.argv) > 2 else 1901
ds, valid, w = load_annual()
X, wc, s = to_matrix(ds[VAR].sel(year=slice(START, None)), valid, w)
years = s.year.values; e = expected_records(len(years)); i0 = int(np.where(years == 1991)[0][0])
def pval(obs, null): return (1 + (null >= obs).sum()) / (1 + len(null))
# S9: Foster-Stuart d = upper records - lower records (whole series), area-weighted mean over cells
fs = lambda M: ((record_flags(M).sum(0) - record_flags(M, upper=False).sum(0)) @ wc)
fs_obs, fs_null = fs(X), permutation_null(X, fs, 2000, seed=1)
# S10: mean margin (in cell standard deviations) of records set in 1991-2024
sigma = X.std(0, ddof=1)                        # same under shuffling, so the test stays fair
def mean_margin(M):
    m = record_margin(M, sigma)[i0:]
    ok = ~np.isnan(m)
    return np.nansum(m * wc) / (ok * wc).sum() if ok.any() else np.nan
mm_obs, mm_null = mean_margin(X), permutation_null(X, mean_margin, 2000, seed=2)
# S11: lower-record ratio in 1991-2024 (a check on Trap 1)
low = lambda M: (record_flags(M, upper=False)[i0:] @ wc).sum() / e[i0:].sum()
lo_obs, lo_null = low(X), permutation_null(X, low, 2000, seed=3)
out = dict(var=VAR, start=START,
    FS_d=round(float(fs_obs), 3), FS_null95=np.percentile(fs_null, [2.5, 97.5]).round(3).tolist(), FS_p=round(float(pval(fs_obs, fs_null)), 4),
    margin=round(float(mm_obs), 3), margin_null95=np.nanpercentile(mm_null, [2.5, 97.5]).round(3).tolist(), margin_p=round(float(pval(mm_obs, mm_null[~np.isnan(mm_null)])), 4),
    low_ratio=round(float(lo_obs), 3), low_null95=np.percentile(lo_null, [2.5, 97.5]).round(3).tolist(),
    low_p_lower=round(float((1 + (lo_null <= lo_obs).sum()) / (1 + len(lo_null))), 4))
print(out); json.dump(out, open(f'../results/checks_{VAR}_{START}.json', 'w'))
