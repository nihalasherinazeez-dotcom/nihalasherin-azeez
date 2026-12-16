# S7-S8: national record ratio for 1991-2024 and its permutation test
import numpy as np, json, sys, matplotlib.pyplot as plt
from load import load_annual, to_matrix
from records import record_flags, expected_records, permutation_null
VAR = sys.argv[1] if len(sys.argv) > 1 else 'rx1'
START = int(sys.argv[2]) if len(sys.argv) > 2 else 1901
ds, valid, w = load_annual()
X, wc, s = to_matrix(ds[VAR].sel(year=slice(START, None)), valid, w)
years = s.year.values; n = len(years)
e = expected_records(n)
i0 = int(np.where(years == 1991)[0][0])                 # first year of the test window
def ratio(M):                                           # area-weighted record ratio in 1991-2024
    return (record_flags(M)[i0:] @ wc).sum() / e[i0:].sum()
obs = ratio(X)
null = permutation_null(X, ratio, n_perm=2000)
p = (1 + (null >= obs).sum()) / (1 + len(null))         # one-sided p-value
out = dict(var=VAR, start=START, n_years=n, n_cells=X.shape[1], ratio=round(float(obs), 3),
           null_2p5=round(float(np.percentile(null, 2.5)), 3), null_97p5=round(float(np.percentile(null, 97.5)), 3), p=round(float(p), 4))
print(out); json.dump(out, open(f'../results/national_{VAR}_{START}.json', 'w'))
# Figure: observed share of cells setting a record each year vs 1/n (decadal means)
share = record_flags(X) @ wc
dec = (years // 10) * 10
ud = np.unique(dec)
plt.figure(figsize=(7, 4))
plt.bar(ud, [share[dec == d].mean() for d in ud], width=8, label='observed (area share)')
plt.plot(ud, [e[dec == d].mean() for d in ud], 'k-o', label='expected, stationary (1/n)')
plt.yscale('log'); plt.xlabel('Decade'); plt.ylabel('Share of India setting a record per year')
plt.legend(); plt.title(f'{VAR}, series from {START}'); plt.tight_layout()
plt.savefig(f'../figures/S7_records_by_decade_{VAR}_{START}.png', dpi=300)
