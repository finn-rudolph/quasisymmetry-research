"""Referee of M100: in every pcounts log (lane runs/ and review/), does r_P = min(R, r_c + d) hold at every stage?"""
import glob, re, os
bad = []; n = 0
for f in sorted(glob.glob('swarm/M100/runs/pr_*.txt') + glob.glob('swarm/M100/review/pr_*.txt')):
    txt = open(f).read()
    m = re.search(r'tangent dim (\d+)', txt)
    if not m: continue
    d = int(m.group(1))
    for line in txt.splitlines():
        m = re.match(r'\s*(\d+) \|\s*(\d+) \|\s*(\d+) \|.*?\|\s*(\d+) \|\s*(\d+) \|\s*(\d+) \(\+\d+\) \|\s*(\d+) \(\+\d+\) \|\s*(\d+) \(\+(\d+)\)', line)
        if m:
            L, R, S, rc, rP = int(m.group(1)), int(m.group(3)), int(m.group(4)), int(m.group(5)), int(m.group(8))
            n += 1
            if rP != min(R, rc + d): bad.append((os.path.basename(f), L, R, rc, rP, d))
print('stage rows checked:', n, ' r_P != min(R, r_c + d):', bad or 'none')
