# a long term: product of 40 variables with long names and exponents; check msolve reads it right:
# f = 7*prod(v_i^e_i) - 7, with v_i - 1 for i>=1 -> v_0^e0 - 1
import subprocess, os
for nv, namelen in ((40, 12), (120, 30)):
    names = ['v%0*d' % (namelen, i) for i in range(nv)]
    exps = [(i % 3) + 1 for i in range(nv)]
    term = '7*' + '*'.join('%s^%d' % (n, e) for n, e in zip(names, exps))
    polys = [term + '+65514'] + ['%s+65520' % n for n in names[1:]]
    open('long.ms', 'w').write(','.join(names) + '\n65521\n' + ',\n'.join(polys) + '\n')
    if os.path.exists('long.ms.out'): os.remove('long.ms.out')
    r = subprocess.run(['timeout', '20', 'msolve', '-g', '2', '-f', 'long.ms', '-o', 'long.ms.out'], env=dict(os.environ, OMP_NUM_THREADS='1'), capture_output=True)
    out = open('long.ms.out').read() if os.path.exists('long.ms.out') else ''
    body = out.split('#---')[-1]
    print('term length', len(term), 'rc', r.returncode, 'basis elements', body.count(',') + 1, '| element with v0:', [b.strip() for b in body.split(',') if names[0] in b][:2])
