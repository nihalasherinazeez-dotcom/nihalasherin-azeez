# Shared helper: load the annual indices and build the valid-cell mask and area weights
import xarray as xr, numpy as np, glob
def load_annual(folder='../data/annual'):
    ds = xr.concat([xr.load_dataset(f) for f in sorted(glob.glob(f'{folder}/*.nc'))], dim='year')
    valid = ds.rx1.notnull().all('year')                     # cells with data in every year
    valid = valid & (ds.rx1 > 0).all('year')                 # drop data-void cells (a whole year of zero rain)
    w = (np.cos(np.deg2rad(ds.lat)) * xr.ones_like(ds.lon)).where(valid)
    return ds, valid, w
def to_matrix(da, valid, w):
    """(years x cells) NumPy matrix of valid cells + normalised area weights + cell coords."""
    s = da.where(valid).stack(cell=('lat', 'lon')).dropna('cell', how='all').transpose('year', 'cell')
    wc = w.stack(cell=('lat', 'lon')).sel(cell=s.cell).values
    return s.values, wc / wc.sum(), s
