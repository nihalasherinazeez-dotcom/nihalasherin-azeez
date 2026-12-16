# S12: record ratio (1991-2024) for each of the four broad regions
import numpy as np, xarray as xr, json, sys
from load import load_annual, to_matrix
from records import record_flags, expected_records
from statsmodels.stats.multitest import multipletests
VAR = sys.argv[1] if len(sys.argv) > 1 else 'rx1'
START = int(sys.argv[2]) if len(sys.argv) > 2 else 1901
ds, valid, w = load_annual()
lab = xr.open_dataarray('../results/region_labels.nc')
X, wc, s = to_matrix(ds[VAR].sel(year=slice(START, None)), valid, w)
cell_lab = lab.stack(cell=('lat', 'lon')).sel(cell=s.cell).values
years = s.year.values; e = expected_records(len(years)); i0 = int(np.where(years == 1991)[0][0])
names = ['NW', 'CI', 'SP', 'NE']
def ratios(M):
    r = record_flags(M)[i0:].sum(0)                         # records per cell in the window
    return np.array([(r[cell_lab == g] @ wc[cell_lab == g]) / wc[cell_lab == g].sum() / e[i0:].sum() for g in names])
obs = ratios(X)
rng = np.random.default_rng(11)
null = np.array([ratios(X[rng.permutation(len(years))]) for _ in range(2000)])
p = (1 + (null >= obs).sum(0)) / (1 + len(null))
p_fdr = multipletests(p, alpha=0.10, method='fdr_bh')[1]
rows = [dict(region=g, n_cells=int((cell_lab == g).sum()), ratio=round(float(o), 3),
             null95=np.percentile(null[:, j], [2.5, 97.5]).round(3).tolist(), p=round(float(pp), 4), p_fdr=round(float(pf), 4))
        for j, (g, o, pp, pf) in enumerate(zip(names, obs, p, p_fdr))]
for r in rows: print(r)
json.dump(rows, open(f'../results/regional_{VAR}_{START}.json', 'w'))
