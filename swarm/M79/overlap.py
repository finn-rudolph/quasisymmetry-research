"""M79: pairwise overlaps of known sets of the fibre over h = 1 (npy files of X rows, or the prior's json).
usage: overlap.py SET [SET ...]   (SET: a .npy of rows X, a bfs.py run directory, or prior/mono_run1_known.json)"""
import sys, os, json
import numpy as np


def load(p):
    if os.path.isdir(p):
        return np.load(os.path.join(p, 'known.npy'))
    if p.endswith('.json'):
        d = json.load(open(p))
        return np.array(d['re']) + 1j * np.array(d['im'])
    return np.load(p)


def count(A, B):
    m = 0
    for x in B:
        d = np.max(np.abs(A - x[None, :]) / np.maximum(np.abs(x), 1.0)[None, :], axis=1)
        m += int(d.min() < 1e-6)
    return m


sets = [(p, load(p)) for p in sys.argv[1:]]
for p, S in sets:
    print('%s: %d points' % (p, len(S)))
for a in range(len(sets)):
    for b in range(a + 1, len(sets)):
        A, B = sets[a][1], sets[b][1]
        m = count(A, B)
        print('overlap %s & %s: %d (|A| %d, |B| %d; Lincoln-Petersen without the shared start: %s)' % (
            os.path.basename(sets[a][0].rstrip('/')), os.path.basename(sets[b][0].rstrip('/')), m, len(A), len(B),
            '%.0f' % ((len(A) - 1) * (len(B) - 1) / (m - 1)) if m > 1 else 'inf'))

# pooled Lincoln-Petersen over all pairs (the start, shared by every run, removed: sizes - 1 and overlaps - 1 for
# run sets; point files from probes do not contain the start)
num = 0.0; m_tot = 0
has_start = []
X0 = sets[0][1][0] if len(sets) else None
start = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scratch', 'tmp', 'start_ET1.npy'))
for p, S in sets:
    d = np.max(np.abs(S - start[None, :]) / np.maximum(np.abs(start), 1.0)[None, :], axis=1)
    has_start.append(bool(d.min() < 1e-6))
for a in range(len(sets)):
    for b in range(a + 1, len(sets)):
        A, B = sets[a][1], sets[b][1]
        both = has_start[a] and has_start[b]
        m = count(A, B) - (1 if both else 0)
        num += (len(A) - has_start[a]) * (len(B) - has_start[b])
        m_tot += m
if m_tot:
    from scipy.stats import chi2
    lo = num / (chi2.ppf(0.975, 2 * m_tot + 2) / 2); hi = num / (chi2.ppf(0.025, 2 * m_tot) / 2)
    print('pooled over pairs: sum |A||B| = %.3g, shared points (start excluded) %d: D_h ~ %.3g (exact Poisson 95%%: %.3g .. %.3g)'
          % (num, m_tot, num / m_tot, lo, hi))
else:
    print('pooled over pairs: sum |A||B| = %.3g, no shared point beyond the start: D_h > %.3g (95%%)' % (num, num / 3.689))
