"""M46 (copy of swarm/M43/singrun.py): run Singular on a script text, pinned to the lane's cores, with an RSS watchdog and a timeout
(no ulimit: Singular hangs under ulimit -v, KNOWLEDGE K31).  Returns (stdout, killed_reason_or_None, seconds, peak_MB)."""
import subprocess, time, threading

CORES = '8-11'


def run_sing(scr, timeout=600, maxmb=2800, cores=CORES):
    t0 = time.time()
    p = subprocess.Popen(['taskset', '-c', cores, 'Singular', '-q', '--no-warn'], stdin=subprocess.PIPE,
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    out = []
    th = threading.Thread(target=lambda: out.append(p.stdout.read()))
    th.start()
    p.stdin.write(scr)
    p.stdin.close()
    peak = 0
    why = None
    while p.poll() is None:
        try:
            for l in open('/proc/%d/status' % p.pid):
                if l.startswith('VmRSS'):
                    peak = max(peak, int(l.split()[1]) // 1024)
        except Exception:
            pass
        if peak > maxmb:
            why = 'rss>%d' % maxmb
            p.kill()
            break
        if time.time() - t0 > timeout:
            why = 'timeout'
            p.kill()
            break
        time.sleep(0.2)
    p.wait()
    th.join()
    return (out[0] if out else ''), why, time.time() - t0, peak
