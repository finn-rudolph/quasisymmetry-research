"""wrapper: cert_line commands with Singular capped at 1.9 GB on core 16"""
import sys
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M53')
import singrun
_orig = singrun.run
singrun.run = lambda s, o, sec=600, gb=2.8, cores=None: _orig(s, o, sec, 1.9, '16')
import cert_line as cl
sys.argv = ['cert_line.py'] + sys.argv[1:]
cl.main()
