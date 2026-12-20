"""run the system msolve (0.11.0) on a written unit-test input; usage: msrun.py <file.ms> <timeout>"""
import sys, time
from qslib import msolve
t0 = time.time()
try:
    run = msolve.run_msolve(sys.argv[1], timeout=int(sys.argv[2]), mode='g2', threads=1, linalg=44, max_rss_gb=2.5,
                            executable='/usr/bin/msolve')
except Exception as e:
    print('first try failed:', repr(e)[:300]); 
    run = msolve.run_msolve(sys.argv[1], timeout=int(sys.argv[2]), mode='g2', threads=1, linalg=44, max_rss_gb=2.5,
                            executable='/usr/bin/msolve', require_pass=False)
print(run.summary(), flush=True)
ans = run.answer
print('RESULT:', 'NO ANSWER (%s)' % ans.reason if not ans.ok else 'UNIT [1]' if ans.is_unit else 'NOT UNIT', '| %.0f s' % (time.time() - t0))
