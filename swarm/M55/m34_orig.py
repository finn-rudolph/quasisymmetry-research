# Last updated 2026-11-19 11:39 by M55 (Claude Opus 5.5)
"""Run M34's ORIGINAL swarm/M34/ax0_par.py (unchanged, through a symlink) inside a private fake repository root
swarm/M55/work/m34root (symlinks swarm/X29, swarm/X13, swarm/M22 and swarm/M34/{ax0_par,parelim}.py to the real files;
a real, private swarm/M34/runs/), so that its .ms outputs land in swarm/M55/work/m34root/swarm/M34/runs/ and nothing
is written into another lane's directory.  usage: m34_orig.py [--script ax0_adapted.py] <the script's arguments>
(default script: ax0_par.py; others must be symlinked into work/m34root/swarm/M34 first)"""
import os, sys, runpy, hashlib
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, 'work', 'm34root')
name = 'ax0_par.py'
if sys.argv[1:2] == ['--script']:
    name = sys.argv[2]
    del sys.argv[1:3]
script = os.path.join(ROOT, 'swarm', 'M34', name)
real = os.path.realpath(script)
assert real == os.path.join(os.path.dirname(os.path.dirname(HERE)), 'swarm', 'M34', name), real
print('M34 original script:', real, 'sha256', hashlib.sha256(open(real, 'rb').read()).hexdigest(), flush=True)
os.chdir(ROOT)
sys.path.insert(0, os.path.dirname(script))
sys.argv = [script] + sys.argv[1:]
runpy.run_path(script, run_name='__main__')
