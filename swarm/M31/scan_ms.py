"""Scan msolve input files (*.ms) below swarm/ for the leading-coefficient defect (msolve 0.11.0, prime characteristic):
report files with characteristic p > 0 that contain an integer coefficient >= 2^31.  usage: scan_ms.py [root]"""
import sys, os, re
root = sys.argv[1] if len(sys.argv) > 1 else 'swarm'
bad = {}; n = 0
for dp, dn, fn in os.walk(root):
    for f in fn:
        if not f.endswith('.ms'):
            continue
        path = os.path.join(dp, f)
        try:
            with open(path) as fh:
                head = [fh.readline(), fh.readline()]
                try:
                    p = int(head[1].strip())
                except ValueError:
                    continue
                n += 1
                if p == 0:
                    continue
                body = fh.read()
        except Exception:
            continue
        big = [int(m) for m in re.findall(r'(?<![\^\w])\d{10,}', body) if int(m) >= 2**31]
        if big:
            lane = path.split(os.sep)[1]
            bad.setdefault(lane, []).append((path, len(big), max(big).bit_length()))
print('%d msolve inputs scanned below %s; inputs in prime characteristic with a coefficient >= 2^31:' % (n, root))
for lane in sorted(bad):
    fs = bad[lane]
    print('  %s: %d files (max bits %d), e.g. %s' % (lane, len(fs), max(b for _, _, b in fs), ', '.join(os.path.relpath(p, root) for p, _, _ in fs[:3])))
if not bad:
    print('  none')
