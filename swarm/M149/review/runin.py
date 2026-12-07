"""chdir wrapper used to rerun the lane's check_identities.py on a copy: python runin.py <dir> <script> [args]"""
import os, sys, runpy
d = sys.argv[1]; script = sys.argv[2]
os.chdir(d); sys.path.insert(0, d)
sys.argv = [script] + sys.argv[3:]
runpy.run_path(script, run_name="__main__")
