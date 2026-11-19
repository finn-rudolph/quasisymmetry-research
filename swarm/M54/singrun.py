# Last updated 2026-11-19 10:23 by M54 (copy of swarm/M53/singrun.py, unchanged)
"""Run Singular on a script file with a wall-clock limit and an RSS guard (kill by PID above a limit).
usage: python singrun.py script.sing out.txt [seconds=600] [rss_gb=2.8]
Prints rc, elapsed seconds and peak RSS.  Never relies on ulimit (Singular hangs at start-up under ulimit -v 2e6)."""
import sys, os, time, subprocess, signal


def run(script, out, seconds=600, rss_gb=2.8, cores=None):
    with open(out, 'w') as fo:
        cmd = ['Singular', '-q', '--no-warn', script]
        if cores:
            cmd = ['taskset', '-c', cores] + cmd
        p = subprocess.Popen(cmd, stdout=fo, stderr=subprocess.STDOUT, start_new_session=True)
        t0 = time.time(); peak = 0; why = None
        while p.poll() is None:
            try:
                with open('/proc/%d/status' % p.pid) as f:
                    for l in f:
                        if l.startswith('VmRSS'):
                            r = int(l.split()[1]) / 1048576.0
                            peak = max(peak, r)
                            if r > rss_gb:
                                why = 'RSS %.2f GB' % r
            except FileNotFoundError:
                pass
            if time.time() - t0 > seconds:
                why = 'time %d s' % seconds
            if why:
                os.killpg(p.pid, signal.SIGKILL)
                p.wait()
                break
            time.sleep(0.2)
        rc = p.returncode
    el = time.time() - t0
    return rc, el, peak, why


if __name__ == '__main__':
    a = sys.argv
    rc, el, peak, why = run(a[1], a[2], float(a[3]) if len(a) > 3 else 600, float(a[4]) if len(a) > 4 else 2.8)
    print('singrun rc=%s elapsed=%.1fs peakRSS=%.2fGB%s' % (rc, el, peak, ' KILLED (%s)' % why if why else ''))
