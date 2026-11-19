"""run Singular on a script with an RSS watchdog (no ulimit: Singular hangs under ulimit -v)."""
import subprocess, time, os
def run_sing(scr, timeout=540, maxmb=1800, tag='sing'):
    t0 = time.time()
    p = subprocess.Popen(['taskset', '-c', '16-19', 'Singular', '-q'], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                         stderr=subprocess.PIPE, text=True)
    p.stdin.write(scr); p.stdin.close()
    peak = 0; why = None
    import threading
    out = []
    th = threading.Thread(target=lambda: out.append(p.stdout.read())); th.start()
    while p.poll() is None:
        try:
            for l in open('/proc/%d/status' % p.pid):
                if l.startswith('VmRSS'):
                    peak = max(peak, int(l.split()[1]) // 1024)
        except Exception:
            pass
        if peak > maxmb: why = 'rss>%d' % maxmb; p.kill(); break
        if time.time() - t0 > timeout: why = 'timeout'; p.kill(); break
        time.sleep(0.3)
    p.wait(); th.join()
    return (out[0] if out else ''), why, time.time() - t0, peak
