"""Singular script for a Rabinowitsch certificate from RAW conditions (qexp dump):
   1 = sum_i c_i F_i + c_t (1 - tt * GUARD * TARGET)   via liftstd; cofactors written to <out>.cof (one poly per line).
usage: sing_raw.py <dump.json> <out prefix> <target expr> <guard expr> [extra equations ';'-separated] [--std-only]"""
import sys, json
import qexp
path, pref, tgt, guard = sys.argv[1:5]
extra = [e for e in (sys.argv[5].split(';') if len(sys.argv) > 5 and not sys.argv[5].startswith('--') else []) if e]
std_only = '--std-only' in sys.argv
ctx, names, conds, meta = qexp.load(path)
def key(n):
    # elimination-friendly order: strain / n variables of high order first, then the a's, then nr3, parameters last
    if n in ('h0', 'g0', 's0'):
        return (9, n)
    num = int(''.join(ch for ch in n if ch.isdigit()))
    if n[0] == 'a':
        return (5, -num, n)
    return (1, -num - (2 if n[0] == 's' else 0), n)
order = ['tt'] + sorted(names, key=key)
polys = [str(f) for st, lab, f in conds] + extra
with open(pref + '.sing', 'w') as fh:
    fh.write('ring r = 0, (%s), dp;\noption(redSB);\n' % ','.join(order))
    fh.write('ideal J = %s,\n1 - tt*(%s)*(%s);\n' % (',\n'.join(polys), guard, tgt))
    if std_only:
        fh.write('ideal G = std(J);\nprint("STD:"); size(G); G[1];\nquit;\n')
    else:
        fh.write('matrix T;\nideal G = liftstd(J, T);\nprint("STD:"); size(G); G[1];\n')
        fh.write('int i; int k = 0;\nfor (i = 1; i <= ncols(G); i++) { if (deg(G[i]) == 0) { k = i; } }\n')
        fh.write('link l = "w:%s.cof";\n' % pref.split('/')[-1])
        fh.write('number c = leadcoef(G[k]);\nfor (i = 1; i <= nrows(T); i++) { write(l, string(T[i, k] / c)); }\nclose(l);\nprint("COFACTORS WRITTEN");\nquit;\n')
with open(pref + '.meta.json', 'w') as fh:
    json.dump(dict(order=order, n_raw=len(conds), extra=extra, target=tgt, guard=guard, source=path), fh)
print('written', pref + '.sing', '(%d generators, %d variables)' % (len(polys) + 1, len(order)))
