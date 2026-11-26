import glob, os, re, numpy as np
rows = []
for f in sorted([f for f in glob.glob('swarm/M94/jetF_*_*.txt') if 'pts' not in f and 'fit' not in f]):
    n = os.path.basename(f)[5:-4]
    pts = {}
    for l in open('swarm/M94/jetF_pts_%s.txt' % n):
        _, g, h, s = l.split(); pts['%+.3e' % float(g)] = (float(g), float(h), float(s))
    for l in open(f):
        if l.startswith('   g '):
            parts = l.split('|')
            g = parts[0].split()[1]
            ratio = [float(x) for x in parts[3].split()]
            if any(r != r for r in ratio) or g not in pts:
                continue
            rows.append((n,) + pts[g] + tuple(ratio))
print('# %d points from %d arcs' % (len(rows), len(set(r[0] for r in rows))))
A = np.array([[1.0, np.log10(abs(r[2])), np.log10(abs(r[1])), np.log10(abs(r[3]))] for r in rows])
for j, name in enumerate(['core[8]/F1', 'core[5]/F2', 'core[9]/F3', 'core[6]/F4', 'core[17]/F5']):
    y = np.array([r[4 + j] for r in rows])
    c, res, *_ = np.linalg.lstsq(A, y, rcond=None)
    err = np.max(np.abs(A @ c - y))
    print('%-12s log10|ratio| = %.4f + %.3f log10 h + %.3f log10|g| + %.3f log10|s|   (max deviation %.3f; 10^const = %.6g)' % (name, c[0], c[1], c[2], c[3], err, 10 ** c[0]))
