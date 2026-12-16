# S15 (Stage D): Rx1day over India from CMIP6 daily precipitation on the Pangeo cloud (no login),
# then record ratios for historical, natural-only (hist-nat) and unforced control (piControl) runs
import pandas as pd, xarray as xr, geopandas as gpd, regionmask, numpy as np, sys
from records import record_flags, expected_records
cat = pd.read_csv('https://storage.googleapis.com/cmip6/pangeo-cmip6.csv')
india = gpd.read_file('../shapes/States/Admin2.shp').dissolve()          # one India polygon
def rx1_india(source, experiment, member='r1i1p1f1'):
    s = cat.query("table_id=='day' and variable_id=='pr' and source_id==@source and experiment_id==@experiment")
    if (s.member_id == member).any():
        s = s[s.member_id == member]
    ds = xr.open_zarr(s.zstore.iloc[0], consolidated=True, storage_options={'token': 'anon'})
    pr = ds.pr.sel(lat=slice(6, 38.5), lon=slice(66, 100)) * 86400     # kg m-2 s-1 -> mm/day
    land = regionmask.from_geopandas(india).mask(pr.lon, pr.lat).notnull()
    rx1 = pr.where(land).groupby('time.year').max('time').load()
    return rx1.stack(cell=('lat', 'lon')).dropna('cell', how='all').transpose('year', 'cell'), s.member_id.iloc[0]
def ratio_last(X, k=34):             # equal-weight record ratio in the last k years of X
    e = expected_records(X.shape[0])
    return record_flags(X)[-k:].mean(1).sum() / e[-k:].sum()
src = sys.argv[1] if len(sys.argv) > 1 else 'GFDL-ESM4'
h, m1 = rx1_india(src, 'historical'); n, m2 = rx1_india(src, 'hist-nat'); c, m3 = rx1_india(src, 'piControl')
h = h.sel(year=slice(1891, 2014)).values; n = n.sel(year=slice(1891, 2014)).values; c = c.values
ctrl = np.array([ratio_last(c[s:s + 124]) for s in range(0, c.shape[0] - 123, 10)])  # 124-year control segments
print(f'{src}: historical ({m1}) 1981-2014 ratio = {ratio_last(h):.3f}')
print(f'{src}: hist-nat ({m2}) 1981-2014 ratio = {ratio_last(n):.3f}')
print(f'{src}: piControl ({m3}) {len(ctrl)} segments: mean {ctrl.mean():.3f}, 95% range {np.percentile(ctrl, 2.5):.3f}-{np.percentile(ctrl, 97.5):.3f}')
