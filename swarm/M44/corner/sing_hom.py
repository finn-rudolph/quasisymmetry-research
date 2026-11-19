"""M44 corner: EXACT emptiness of the extremum ideals over Q by homogenisation.

For I = <E_i> (parity-split extremum systems of sing_split.py) let J = <E_i^h> (generators homogenised with h).
1 in I  <=>  h^N in J for some N.  J has homogeneous generators, so Singular's modStd(J) is a standard basis of J
"for sure" (modstd.lib: result verified to be a standard basis containing J; for homogeneous generators it IS the
standard basis of J).  We then test reduce(h^N, G) == 0.
usage: sing_hom.py min|max A|B K [timeout] [std]      (std: plain std over Q instead of modStd)
Singular runs with setcores(3) (resources.lib). modStd forks one process per prime; their RSS values add up to
several GB in ps but the pages are shared (measured: 0.3 GB of real memory for 23 processes).
Reads runs/split_<mode>_<case>_K<K>_c0.sing or builds it with sing_split.py."""
import sys, re, subprocess, time, os
mode, case, K = sys.argv[1], sys.argv[2], int(sys.argv[3])
timeout = int(sys.argv[4]) if len(sys.argv) > 4 else 1800
plain = len(sys.argv) > 5 and sys.argv[5] == 'std'
base = f'swarm/M44/corner/runs/split_{mode}_{case}_K{K}_c0'
if not os.path.exists(base + '.sing'):
    subprocess.run([sys.executable, 'swarm/M44/corner/sing_split.py', '0', mode, case, str(K), '1'], capture_output=True)
s = open(base + '.sing').read()
m = re.match(r'ring r = (\d+),\(([^)]*)\),dp;\n(ideal I =.*?;\n)', s, re.S)
vars_, ideal = m.group(2), m.group(3)
out = 'LIB "modstd.lib";\nLIB "resources.lib";\nsetcores(3);\n' + f'ring r = 0,(h,{vars_}),dp;\n{ideal}'
out += 'ideal J = homog(I, h);\nint i; int ok = 1;\nfor (i = 1; i <= ncols(J); i++) { if (homog(J[i]) == 0) { ok = 0; } }\n'
out += 'print("generators homogeneous:"); ok;\n'
out += ('ideal G = std(J);\n' if plain else 'ideal G = modStd(J);\n')
out += '''print("standard basis size:"); size(G);
int N; int found = 0;
for (N = 1; N <= 80; N++) { if (reduce(h^N, G) == 0) { found = N; break; } }
print("smallest N with h^N in J (0 = none up to 80):"); found;
quit;
'''
path = base + ('_homstd.sing' if plain else '_hommod.sing')
open(path, 'w').write(out)
t0 = time.time()
try:
    r = subprocess.run(['Singular', '-q', '--cpus=3', path], capture_output=True, text=True, timeout=timeout)   # 3 workers: memory
    lines = [l.strip() for l in r.stdout.strip().split('\n') if l.strip()]
    print(f'{mode} {case} K={K} over Q ({"std" if plain else "modStd"}, homogenised): {time.time() - t0:.1f}s rc={r.returncode} | ' + ' '.join(lines[-6:])[:400])
    if r.stderr.strip():
        print('  stderr:', r.stderr.strip()[-300:])
except subprocess.TimeoutExpired:
    print(f'{mode} {case} K={K} over Q: TIMEOUT after {timeout}s (no answer)')
