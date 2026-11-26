"""M94 prior-art check: tally gedge_classify_cl.txt: the escape exponent a of the stage-9 jet against the slope of
core[17] (and of the other four rows) on the E_T(R) half-arcs that reach g = 0. usage: gedge_tally.py FILE"""
import sys
P = {'a >= 1.6 (pole of order ~2)': [], '0.75 <= a <= 1.3 (pole of order ~1)': [], 'other / unresolved': []}
for l in open(sys.argv[1]):
    if l.startswith('#') or '|' not in l:
        continue
    f = l.split('|')
    a = f[1].split()[1]
    sl = f[4].split()   # f[2], f[3]: the '|y|' label splits the line
    tag = ' '.join(f[0].split()[:2])
    try:
        a = float(a); s17 = float(sl[4]); s0 = [float(x) for x in sl[:4] if x != '-']
    except (ValueError, IndexError):
        P['other / unresolved'].append(tag); continue
    k = 'a >= 1.6 (pole of order ~2)' if a >= 1.6 else ('0.75 <= a <= 1.3 (pole of order ~1)' if 0.75 <= a <= 1.3 else 'other / unresolved')
    P[k].append((tag, a, s17, s0) if k != 'other / unresolved' else tag + ' (a %.2f, core[17] slope %.2f)' % (a, s17))
for k, L in P.items():
    print('## %s: %d half-arcs' % (k, len(L)))
    if k == 'other / unresolved':
        print('  ' + '; '.join(L)); continue
    s17 = sorted(r[2] for r in L)
    s0 = sorted(x for r in L for x in r[3])
    print('  core[17] slope: ' + ' '.join('%.2f' % x for x in s17))
    print('  other four rows, all slopes: median %.2f, range %.2f .. %.2f (%d values)' % (s0[len(s0) // 2], s0[0], s0[-1], len(s0)))
