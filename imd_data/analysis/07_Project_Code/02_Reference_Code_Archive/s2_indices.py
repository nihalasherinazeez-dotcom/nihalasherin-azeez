# S2: annual rainfall indices for every year, saved as one small NetCDF per year
import imdlib as imd, xarray as xr, os
RAW, OUT = '../data/raw', '../data/annual'
os.makedirs(OUT, exist_ok=True)
for year in range(1901, 2025):
    r = imd.open_data('rain', year, year, fn_format='yearwise', file_dir=RAW).get_xarray()['rain']
    r = r.where(r >= 0)                                   # -999 (outside India) -> NaN
    rx1 = r.max('time')                                   # Rx1day
    rx3 = r.rolling(time=3).sum().max('time')             # Rx3day (within the calendar year)
    jj = r.sel(time=r.time.dt.month.isin([6, 7, 8, 9]))   # June-September
    ds = xr.Dataset({
        'rx1': rx1, 'rx3': rx3,
        'jjas_rx1': jj.max('time'),
        'jjas_tot': jj.sum('time', min_count=1),
        'ann_tot': r.sum('time', min_count=1),
        'wetdays': (r >= 2.5).sum('time').where(rx1.notnull()),
        'doy_rx1': (r.fillna(-1).argmax('time') + 1).where(rx1.notnull())})
    ds.expand_dims(year=[year]).astype('float32').to_netcdf(f'{OUT}/{year}.nc')
    print(year, 'done')
