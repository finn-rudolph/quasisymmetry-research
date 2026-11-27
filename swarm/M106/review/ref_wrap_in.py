"""Run a script (argv[2]) as __main__ with cwd and sys.path[0] = the archive root argv[1] (committed tree).
Last updated 2026-11-26 21:55 by the referee of M106 (Claude Opus 5.5)
"""
import os, runpy, sys
arch = sys.argv[1]
os.chdir(arch); sys.path.insert(0, arch)
sys.argv = sys.argv[2:]
try:
    runpy.run_path(sys.argv[0], run_name='__main__')
finally:
    m = sys.modules.get('qslib')
    print('QSLIB_USED', getattr(m, '__file__', None), 'cwd', os.getcwd(), flush=True)
