#!/usr/bin/env python3
"""Summarize a directory of measure.py results: status counts, totals, slowest and largest modules, olean
faithfulness; writes DIR/summary.tsv (one row per module). Usage: summarize.py DIR [--top N]"""
import glob, json, os, sys

d = sys.argv[1]
top = int(sys.argv[sys.argv.index('--top') + 1]) if '--top' in sys.argv else 30
rows = []
for p in sorted(glob.glob(os.path.join(d, '*.json'))):
    try:
        r = json.load(open(p))
    except Exception as e:
        print('unreadable', p, e)
        continue
    if 'module' in r:
        rows.append(r)


def g(r, stage, k, default=0):
    return (r.get(stage) or {}).get(k, default)


cols = ['module', 'status', 'wall', 'cpu', 'maxrss_gb', 'anon_gb', 'hdr_wall', 'hdr_cpu', 'hdr_maxrss_gb',
        'import_s', 'elab_s', 'kernel_s', 'compile_s', 'tactic_s', 'olean_mb', 'c_mb', 'olean_match', 'threads',
        'running_at_start', 'host', 'job', 'source_mb']
with open(os.path.join(d, 'summary.tsv'), 'w') as f:
    f.write('\t'.join(cols) + '\n')
    for r in rows:
        pr = g(r, 'main', 'profile', {}) or {}
        out = r.get('outputs') or {}
        v = [r['module'], r.get('status'), g(r, 'main', 'wall'),
             round(g(r, 'main', 'user') + g(r, 'main', 'sys'), 3), round(g(r, 'main', 'maxrss_kb') / 2 ** 20, 3),
             round(g(r, 'main', 'anon_peak_kb') / 2 ** 20, 3), g(r, 'header', 'wall'),
             round(g(r, 'header', 'user') + g(r, 'header', 'sys'), 3),
             round(g(r, 'header', 'maxrss_kb') / 2 ** 20, 3), pr.get('import', ''), pr.get('elaboration', ''),
             pr.get('type checking', ''), pr.get('compilation', ''), pr.get('tactic execution', ''),
             round(out.get('m.olean', 0) / 1e6, 3), round(out.get('m.c', 0) / 1e6, 3),
             r.get('olean_matches_cache', ''), r.get('threads'), r.get('running_at_start'), r.get('host'),
             r.get('job'), round(r.get('source_bytes', 0) / 1e6, 3)]
        f.write('\t'.join(str(x) for x in v) + '\n')
st = {}
for r in rows:
    st[r.get('status')] = st.get(r.get('status'), 0) + 1
print('results', len(rows), 'status', st)
ok = [r for r in rows if r.get('status') in ('ok', 'timeout')]
W = sum(g(r, 'main', 'wall') for r in ok)
C = sum(g(r, 'main', 'user') + g(r, 'main', 'sys') for r in ok)
H = sum(g(r, 'header', 'wall') for r in ok)
print('sum of main wall %.0f s (%.1f h), CPU %.0f s (%.1f h); import-only wall %.0f s' % (W, W / 3600, C, C / 3600, H))
m = [r.get('olean_matches_cache') for r in rows if r.get('status') == 'ok']
print('olean identical to the cache: %d of %d' % (sum(1 for x in m if x is True), len(m)))
print('\nslowest (main wall s, CPU s, maxRSS GB, anon GB, import-only wall s, kernel s, status):')
for r in sorted(ok, key=lambda r: -g(r, 'main', 'wall'))[:top]:
    pr = g(r, 'main', 'profile', {}) or {}
    print('  %9.1f %9.1f %7.2f %7.2f %6.1f %9s  %-7s %s' % (
        g(r, 'main', 'wall'), g(r, 'main', 'user') + g(r, 'main', 'sys'), g(r, 'main', 'maxrss_kb') / 2 ** 20,
        g(r, 'main', 'anon_peak_kb') / 2 ** 20, g(r, 'header', 'wall'), pr.get('type checking', '-'),
        r.get('status'), r['module']))
print('\nlargest peak RSS (GB):')
for r in sorted(ok, key=lambda r: -g(r, 'main', 'maxrss_kb'))[:15]:
    print('  %7.2f  %s' % (g(r, 'main', 'maxrss_kb') / 2 ** 20, r['module']))
bad = [r for r in rows if r.get('status') not in ('ok', 'timeout')]
for r in bad[:10]:
    print('\n', r['module'], r.get('status'), r.get('error', ''), (g(r, 'main', 'output_tail', '') or '')[-800:])
