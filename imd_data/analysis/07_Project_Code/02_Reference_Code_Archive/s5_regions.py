# S5: assign every grid cell to one of four broad regions using state boundaries
import geopandas as gpd, regionmask, xarray as xr, numpy as np
from load import load_annual
from regions import REGION_OF_STATE
ds, valid, w = load_annual()
st = gpd.read_file('../shapes/States/Admin2.shp')
st['region'] = st.ST_NM.map(REGION_OF_STATE)
assert st.region.notna().all(), st[st.region.isna()].ST_NM.tolist()   # every state mapped
reg = st.dissolve('region').reset_index()
num = regionmask.from_geopandas(reg, names='region').mask(ds.lon, ds.lat)
lab = xr.full_like(num, '', dtype=object)
for i, name in enumerate(reg.region):
    lab = lab.where(num != i, name)
lab = lab.where(valid)
# cells whose centre falls just outside a state polygon (coast, border): give them the nearest region
from scipy.spatial import cKDTree
L = lab.stack(cell=('lat', 'lon'))
has = L.notnull() & (L != '')
need = valid.stack(cell=('lat', 'lon')) & ~has
xy = lambda m: np.c_[L.lat.values[m], L.lon.values[m]]
_, idx = cKDTree(xy(has.values)).query(xy(need.values))
vals = L.values.copy(); vals[need.values] = L.values[has.values][idx]
lab = L.copy(data=vals).unstack('cell').reindex_like(valid)
for name in reg.region:
    print(name, int((lab == name).sum()), 'cells')
print('valid cells with no region (coast/border):', int((valid & (lab.isnull() | (lab == ''))).sum()))
lab.astype(str).to_netcdf('../results/region_labels.nc')
