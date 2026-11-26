"""M97 prior-art check: tally of the h-line census logs (z0_lines_p101_h*.txt).
usage: swarm/sw run M97 swarm/M97/prior/z0_tally.py LOG [LOG ...]
Last updated 2026-11-26 by M97's prior-art check (Claude Opus 5.5)"""
import re, sys
lines, pts, orbs, rat, zero = 0, 0, 0, 0, {}
fail = []
for f in sys.argv[1:]:
    for ln in open(f):
        m = re.match(r'h0=(\d+): (\d+) points in (\d+) orbits \[(.*)\]', ln)
        if not m:
            if ln.startswith('h0=') and 'TERMINATED' in ln:
                fail.append(ln.split(':')[0])
            continue
        lines += 1; pts += int(m.group(2)); orbs += int(m.group(3))
        for t in m.group(4).split():
            d, z = t.split(':')
            if d == '1':
                rat += 1
            if z != '-':
                key = (m.group(1), d, z)
                zero[key] = zero.get(key, 0) + 1
print('h-lines %d, jets (points over the closure) %d, Galois orbits %d, F_p-rational jets (degree-1 orbits) %d' % (lines, pts, orbs, rat))
print('orbits with a vanishing function (h0, orbit degree, which: F1..F4, ka(ppa), e3(3) = q + 4hs): %s' % sorted(zero))
print('lines not finished: %s' % fail)
