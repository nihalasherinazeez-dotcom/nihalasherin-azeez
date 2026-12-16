# S4: year-to-year memory of Rx1day (lag-1 autocorrelation in every cell)
import numpy as np
from load import load_annual, to_matrix
ds, valid, w = load_annual()
X, wc, _ = to_matrix(ds.rx1, valid, w)
Xa = X - X.mean(0)                                   # anomalies per cell
r1 = (Xa[1:] * Xa[:-1]).sum(0) / (Xa ** 2).sum(0)    # lag-1 autocorrelation per cell
print('lag-1 autocorrelation: median %.3f | 5th-95th percentile %.3f to %.3f'
      % (np.median(r1), *np.percentile(r1, [5, 95])))
print('share of cells with r1 > 0.2: %.3f' % (r1 > 0.2).mean())
