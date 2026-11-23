"""Reversed-loop check (path jumping): for moved endpoints of a monodromy run, track the reversed loop from the end
point; it must return to the start point.  usage: reverse.py TMP RUN.jsonl [n]"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import monodromy as M
tmp, run = sys.argv[1], sys.argv[2]
n = int(sys.argv[3]) if len(sys.argv) > 3 else 3
M.init(tmp)
known = np.load(run.replace('.jsonl', '_known.npy'))
recs = [json.loads(l) for l in open(run)]
moved = [r for r in recs if r['cls'] in ('new', 'hit')][:n]
for r in moved:
    verts = [complex(*v) for v in r['verts']][::-1]
    res = M.loop((known[r['end']], verts, r['tag']))
    back = res['ok'] and M.wnorm(res['X'] - known[r['start']], known[r['start']]) < 1e-6
    print('loop %d: %d -> %d; reversed loop from %d: ok %s, residual %.1e, steps %d, %.1fs, returns to %d: %s' % (
        r['tag'], r['start'], r['end'], r['end'], res['ok'], res.get('res', -1), res['steps'], res['time'],
        r['start'], back), flush=True)
