"""M42: msolve RUR (char 0, -P 1) of the stage-9 core at p0; parse it into runs/rur_p0.json
(vars, linear form, w, d, numerators v_i with constants c_i; x_i = -v_i(T)/(c_i d(T)))."""
import sys, os, re, json, subprocess, time
sys.set_int_max_str_digits(0)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m42lib import *
from qslib import msolve
P = load_slice(os.path.join(RUNS, 'core_1_m2_3o2_L10.json'), stage=9)
assert all(c.denominator == 1 for q in P for c in q.values())
path = os.path.join(RUNS, 'p0_core_char0.ms')
info = msolve.write_input(path, [to_str(q, X, None) for q in P], 0, variables=X)
t0 = time.time()
env = dict(os.environ, OMP_NUM_THREADS='4')
r = subprocess.run(['timeout', '1200', 'msolve', '-P', '1', '-t', '4', '-f', path, '-o', path + '.rur'], capture_output=True, text=True, env=env)
print('msolve rc', r.returncode, '%.1fs' % (time.time() - t0), r.stderr[-300:])
txt = open(path + '.rur').read()
head = txt[:txt.index('[1,\n[[')] if '[1,\n[[' in txt else txt[:300]
print(head[:300])
# parse: [0, [0, nvars, deg, [vars], [lin], [1, [[deg, [w]], [deg, [d]], [ [[deg,[v]], c], ... ]]]]
m = re.match(r"\[0, \[0,\s*(\d+),\s*(\d+),\s*\[([^\]]*)\],\s*\[([^\]]*)\],\s*\[1,", txt)
nv, deg = int(m.group(1)), int(m.group(2))
vars_ = [s.strip().strip("'") for s in m.group(3).split(',')]
lin = [int(s) for s in m.group(4).split(',')]
rest = txt[m.end():]
polys = re.findall(r"\[(\d+),\s*\[([^\]]*)\]\]", rest)
consts = re.findall(r"\]\],\s*(-?\d+)\]", rest)
w = [int(c) for c in polys[0][1].split(',')]
d = [int(c) for c in polys[1][1].split(',')]
nums = [[int(c) for c in pp[1].split(',')] for pp in polys[2:2 + nv - 1]]
cs = [int(c) for c in consts[:nv - 1]]
print('nvars', nv, 'deg', deg, 'vars', vars_, 'linear form', lin, '| deg w', len(w) - 1, 'deg d', len(d) - 1,
      'numerators', len(nums), 'consts', cs, '| max digits w %d' % max(len(str(abs(c))) for c in w))
json.dump({'vars': vars_, 'lin': lin, 'w': [str(c) for c in w], 'd': [str(c) for c in d],
           'v': [[str(c) for c in v] for v in nums], 'c': [str(c) for c in cs]}, open(os.path.join(RUNS, 'rur_p0.json'), 'w'))
