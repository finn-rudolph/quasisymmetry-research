"""Run a script (argv[1]) as __main__ and report which qslib it imported.
Last updated 2026-11-26 21:55 by the referee of M106 (Claude Opus 5.5)
"""
import runpy, sys
sys.argv = sys.argv[1:]
try:
    runpy.run_path(sys.argv[0], run_name='__main__')
finally:
    m = sys.modules.get('qslib')
    print('QSLIB_USED', getattr(m, '__file__', None), flush=True)
