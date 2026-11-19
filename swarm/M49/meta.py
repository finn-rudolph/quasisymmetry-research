"""M49: per-entry data of the 5-variable kernel basis K5 (lex order) from the line measurements:
for every non-zero entry (m, s) (m = index in m49lib.monos(5,7), s = column 0..37): n = total degree of the numerator
(lines through p0), a, b = multiplicities of g0 and 16h0+g0 in the denominator (axis-parallel lines through (3,5,7)),
dh, dg, ds = partial degrees of the numerator N = g0^a (16h0+g0)^b * entry.  Writes runs/k5lex_meta.json."""
import json, os
import m49lib
R = m49lib.RUNS
L1 = json.load(open(os.path.join(R, 'recon_L1_K5lex.json')))
ax = {n: json.load(open(os.path.join(R, 'recon_ax_%s_K5lex.json' % n))) for n in 'hgs'}
ent = {}
bad = 0
for k, v in L1['entry_degrees'].items():
    h, g, s = ax['h']['entry_degrees'][k], ax['g']['entry_degrees'][k], ax['s']['entry_degrees'][k]
    b = h[1]; a = g[1] - b
    if a < 0 or v[1] != a + b or s[1] != 0:
        bad += 1
    ent[k] = {'n': v[0], 'a': a, 'b': b, 'dh': h[0], 'dg': g[0], 'ds': s[0]}
assert set(L1['entry_degrees']) == set(ax['h']['entry_degrees']) == set(ax['g']['entry_degrees']) == set(ax['s']['entry_degrees'])
out = {'order': 'lex', 'free': L1['free'], 'entries': ent}
json.dump(out, open(os.path.join(R, 'k5lex_meta.json'), 'w'))
print('entries', len(ent), 'inconsistent', bad, 'max n', max(e['n'] for e in ent.values()), 'max a', max(e['a'] for e in ent.values()),
      'max b', max(e['b'] for e in ent.values()), 'max dh, dg, ds', max(e['dh'] for e in ent.values()), max(e['dg'] for e in ent.values()), max(e['ds'] for e in ent.values()))
print('n > dh + dg + ds for', sum(1 for e in ent.values() if e['n'] > e['dh'] + e['dg'] + e['ds']), 'entries;  parity classes of n:', sum(1 for e in ent.values() if e['n'] % 2 == 0), sum(1 for e in ent.values() if e['n'] % 2))
