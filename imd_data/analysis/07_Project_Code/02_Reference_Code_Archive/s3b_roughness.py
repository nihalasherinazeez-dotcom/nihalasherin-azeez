# S3b: a data-based proxy for rain-gauge density - how "rough" (spatially detailed) each year's field is.
# Grids made from few gauges are smooth; grids made from many gauges show more cell-to-cell detail.
import numpy as np, xarray as xr, matplotlib.pyplot as plt
from load import load_annual
ds, valid, w = load_annual()
x = ds.rx1.where(valid)
# relative difference between each cell and its east and north neighbours
dx = abs(x - x.shift(lon=1)) / ((x + x.shift(lon=1)) / 2)
dy = abs(x - x.shift(lat=1)) / ((x + x.shift(lat=1)) / 2)
rough = xr.concat([dx, dy], 'd').mean('d')              # per cell and year
R = rough.mean(['lat', 'lon'])                          # all-India roughness per year
print('All-India roughness, decadal means:')
for d in range(1900, 2030, 10):
    print(d, round(float(R.sel(year=slice(d, d + 9)).mean()), 4))
rough.to_netcdf('../results/roughness.nc')
R.plot(figsize=(7, 3)); plt.ylabel('Relative neighbour difference'); plt.title('Spatial roughness of Rx1day (proxy for gauge density)')
plt.tight_layout(); plt.savefig('../figures/S3b_roughness.png', dpi=300)
