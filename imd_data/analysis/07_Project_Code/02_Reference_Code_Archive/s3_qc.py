# S3: quality control of the annual indices
import numpy as np, matplotlib.pyplot as plt
from load import load_annual, to_matrix
ds, valid, w = load_annual()
print('years:', int(ds.year.min()), '-', int(ds.year.max()), '| n years =', ds.sizes['year'])
print('cells with data in every year:', int(ds.rx1.notnull().all('year').sum()))
zero = ((ds.rx1 == 0).sum('year') > 0) & ds.rx1.notnull().all('year')
print('of which data-void (Rx1day = 0 in at least one year), removed:', int(zero.sum()))
print('valid land cells used in the analysis:', int(valid.sum()))
print('cells with data in some years only:', int((ds.rx1.notnull().any('year') & ~ds.rx1.notnull().all('year')).sum()))
print('any negative Rx1day?', bool((ds.rx1 < 0).any()))
# All-India monsoon rainfall (area-weighted), compared with IMD's long-period average (about 87 cm)
jjas = ds.jjas_tot.weighted(w.fillna(0)).mean(['lat', 'lon'])
print('All-India JJAS mean 1971-2020: %.0f mm' % float(jjas.sel(year=slice(1971, 2020)).mean()))
# Ties: how often does a year exactly equal the running maximum?
X, wc, _ = to_matrix(ds.rx1, valid, w)
prev = np.maximum.accumulate(X, axis=0)
print('share of year-cells tied with the old record: %.5f' % (X[1:] == prev[:-1]).mean())
fig, ax = plt.subplots(2, 1, figsize=(8, 5), sharex=True)
jjas.plot(ax=ax[0]); ax[0].set_ylabel('JJAS total (mm)'); ax[0].set_title('All-India monsoon rainfall')
ds.rx1.weighted(w.fillna(0)).mean(['lat', 'lon']).plot(ax=ax[1]); ax[1].set_ylabel('Mean Rx1day (mm)')
plt.tight_layout(); plt.savefig('../figures/S3_qc_timeseries.png', dpi=300)
