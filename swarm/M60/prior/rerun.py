import sys
from qslib import msolve
path, mp, thr, tmo = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
r = msolve.run_msolve(path, path + '.m%d.out' % mp, timeout=tmo, mode='g2', threads=thr, linalg=44, max_pairs=mp, verbose=2, log_path=path + '.m%d.log' % mp)
print('RESULT', path.split('/')[-1], 'm', mp, 'status=%s' % r.answer.status, r.answer.reason[:120], 'secs=%.1f' % r.seconds, 'maxrss_kb=%s' % r.max_rss_kb, flush=True)
