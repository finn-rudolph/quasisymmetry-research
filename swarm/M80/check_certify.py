# Last updated 2026-11-23 11:39 by M80 (Claude Opus 5.5)
"""Reads a certify.sh log and checks that the fixed lists of local tests in certify.sh cover what the global steps
found: per target, the global directions with a common edge root are only (-1, -2) (roots T in {1/2, 3/8}) and
(0, -1) (roots r in {2, 6/5}), no non-linear factor; every local test holds (no common ray with a common edge root,
no axis flag), except the first-order test at (0, -1), which may leave only w = (1, 1) with root -501/160, the
direction of the blow-up test (which must hold); the low-rank orbits of floc are among the five tested points; no
other floc flag.  usage: check_certify.py log"""
import sys, re, ast
txt = open(sys.argv[1]).read()
blocks = re.split(r'^=== (U\d): step 1.*$', txt, flags=re.M)
COVER = {(-1, -2): {'1/2', '3/8'}, (0, -1): {'2', '6/5'}}
LOW = {('-8', '40'), ('0', '-1'), ('0', '16'), ('0', '24'), ('2', '0')}
ok_all = True
for i in range(1, len(blocks), 2):
    T, b = blocks[i], blocks[i + 1]
    problems = []
    tests = re.split(r'^(?=U\d mod )', b, flags=re.M)
    nloc = 0
    for t in tests:
        head = t.split('\n')[0]
        if not head.startswith(T + ' mod'): continue
        bad = [((int(m.group(1)), int(m.group(2))), {r for r, e in ast.literal_eval(m.group(3))}, int(m.group(4)))
               for m in re.finditer(r'w = \((-?\d+), (-?\d+)\): common edge roots.*\n\s+roots t .*?: (\[.*?\]); non-linear factors: (\d+)', t)]
        holds = 'certificate holds' in t and 'AXIS' not in t
        if 'integrality (directions' in head:
            for w, roots, nl in bad:
                if w not in COVER or not roots <= COVER[w] or nl: problems.append(('global', w, roots, nl))
        elif 'local test' in head or 'blow-up test' in head:
            nloc += 1
            if 'local test at (r, z) = (0, -1) ' in head and not holds:
                if not ('AXIS' not in t and len(bad) == 1 and bad[0][0] == (1, 1) and bad[0][1] == {'-501/160'} and not bad[0][2]):
                    problems.append(('(0,-1) first order', bad))
                elif not re.search(r'blow-up test at \(r, z\) = \(0, -1\), tangent \(z - z0\)/\(r - r0\) = -501/160.*?\n(.*\n)*?.*certificate holds', b):
                    problems.append('blow-up at (0,-1) missing or failing')
            elif not holds: problems.append(('local test fails', head[:80]))
    low = set(re.findall(r'low-rank orbit \(r, z\) = \(([^,]+), ([^)]+)\)', b))
    if not low <= LOW: problems.append(('untested low-rank orbits', low - LOW))
    of = re.search(r'other flags: (.*)', b)
    if not of or of.group(1).strip() != '[]': problems.append(('floc flags', of.group(1) if of else None))
    po = re.search(r'(\d+) point orbits of F', b)
    print('%s: %s orbits; %d local tests; low-rank orbits %s; %s' % (T, po.group(1) if po else '?', nloc, sorted(low),
          'OK' if not problems else 'PROBLEMS %s' % problems))
    ok_all &= not problems
print('certificate complete for all three targets: %s' % (ok_all and len(blocks) == 7))
