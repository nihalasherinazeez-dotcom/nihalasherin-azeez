# S14: sensitivity - burn-in and block permutation (keeps 3-year memory)
import numpy as np, sys
from load import load_annual, to_matrix
from records import record_flags, expected_records
ds, valid, w = load_annual()
X, wc, s = to_matrix(ds['rx1'], valid, w)
years = s.year.values; n = len(years); i0 = int(np.where(years == 1991)[0][0])
# (a) burn-in: ignore records in the first B years; the window 1991-2024 is unaffected,
#     so instead we test the whole post-burn-in period against 1/n
for B in [10, 20, 30]:
    e = expected_records(n)
    r = (record_flags(X)[B:] @ wc).sum() / e[B:].sum()
    print(f'burn-in {B}: ratio over {years[B]}-{years[-1]} = {r:.3f}')
# (b) block permutation: shuffle blocks of 3 consecutive years instead of single years
e = expected_records(n)
ratio = lambda M: (record_flags(M)[i0:] @ wc).sum() / e[i0:].sum()
obs = ratio(X)
blocks = [np.arange(i, min(i + 3, n)) for i in range(0, n, 3)]
rng = np.random.default_rng(3)
null = []
for _ in range(2000):
    order = np.concatenate([blocks[j] for j in rng.permutation(len(blocks))])
    null.append(ratio(X[order]))
null = np.array(null)
print('block-permutation: ratio %.3f, 95%% range %.3f-%.3f, p = %.4f'
      % (obs, *np.percentile(null, [2.5, 97.5]), (1 + (null >= obs).sum()) / (1 + len(null))))
