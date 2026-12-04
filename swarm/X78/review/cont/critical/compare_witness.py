"""Is column 4 of the regenerated scratch/critical_axis_witness_candidates.txt (wtA copy) the committed
critical_axis_vector.txt column 1, up to a constant factor in Q(r)?"""
import sympy as sp
r, U, V, z = sp.symbols('r U V z')
L = {'r': r, 'U': U, 'V': V, 'z': z}


def read(path, col):
    out = {}
    for ln in open(path).read().splitlines()[1:]:
        _, i, j, eq = ln.split(' ', 3)
        if int(j) == col:
            out[int(i)] = sp.sympify(eq.replace('^', '**'), locals=L)
    return [out.get(i, 0) for i in range(1, 7)]


new = read(__import__('os').environ.get('WT', '.') + '/swarm/X78/scratch/critical_axis_witness_candidates.txt', 4)
old = read(__import__('os').environ.get('REPO', '.') + '/swarm/X78/critical_axis_vector.txt', 1)
k = sp.cancel(new[0] / old[0])
print('ratio entry 1:', k)
print('all entries proportional with this ratio:', all(sp.expand(n - k * o) == 0 for n, o in zip(new, old)))
print('identical:', all(sp.expand(n - o) == 0 for n, o in zip(new, old)))
