# S13: map of record ratios on 1-degree blocks, with FDR-controlled significance
import numpy as np, xarray as xr, geopandas as gpd, matplotlib.pyplot as plt, sys
from load import load_annual
from records import record_flags, expected_records
from statsmodels.stats.multitest import multipletests
VAR = sys.argv[1] if len(sys.argv) > 1 else 'rx1'
START = int(sys.argv[2]) if len(sys.argv) > 2 else 1901
ds, valid, w = load_annual()
da = ds[VAR].sel(year=slice(START, None)).where(valid)
years = da.year.values; e = expected_records(len(years)); i0 = int(np.where(years == 1991)[0][0])
# group 0.25-degree cells into 1-degree blocks (4 x 4 cells)
blat = np.floor(da.lat.values).astype(int); blon = np.floor(da.lon.values).astype(int)
st = da.stack(cell=('lat', 'lon')).dropna('cell', how='all').transpose('year', 'cell')
X = st.values
bid = np.array([f'{int(np.floor(a))}_{int(np.floor(b))}' for a, b in zip(st.lat.values, st.lon.values)])
ub, inv = np.unique(bid, return_inverse=True)
def block_counts(M):      # records in the window per block, and cells per block
    r = record_flags(M)[i0:].sum(0)
    return np.bincount(inv, weights=r, minlength=len(ub))
ncell = np.bincount(inv, minlength=len(ub))
obs = block_counts(X)
rng = np.random.default_rng(5)
null = np.array([block_counts(X[rng.permutation(len(years))]) for _ in range(2000)])
p = (1 + (null >= obs).sum(0)) / (1 + len(null))
keep = ncell >= 8                                         # blocks with at least half their cells on land
sig = np.zeros(len(ub), bool)
sig[keep] = multipletests(p[keep], alpha=0.10, method='fdr_bh')[0]
ratio = obs / (ncell * e[i0:].sum())
print('blocks tested:', keep.sum(), '| FDR-significant (excess):', sig.sum(),
      '| blocks with ratio > 1: %.2f' % (ratio[keep] > 1).mean())
lat0 = np.array([int(b.split('_')[0]) for b in ub]); lon0 = np.array([int(b.split('_')[1]) for b in ub])
grid = np.full((33, 35), np.nan)
for la, lo, r, k in zip(lat0, lon0, ratio, keep):
    if k: grid[la - 6, lo - 66] = r
fig, ax = plt.subplots(figsize=(7, 7))
m = ax.pcolormesh(np.arange(66, 102), np.arange(6, 40), grid, cmap='BrBG', vmin=0, vmax=2)
ax.plot(lon0[sig] + 0.5, lat0[sig] + 0.5, 'k.', ms=4, label='FDR significant (α=0.10)')
gpd.read_file('../shapes/States/Admin2.shp').boundary.plot(ax=ax, color='grey', lw=0.3)
plt.colorbar(m, ax=ax, shrink=0.7, label='Record ratio 1991–2024 (1 = stationary)')
ax.set_xlim(67, 98); ax.set_ylim(6, 37.5); ax.legend(loc='lower left'); ax.set_title(f'{VAR}, series from {START}')
plt.savefig(f'../figures/S13_map_{VAR}_{START}.png', dpi=300, bbox_inches='tight')
