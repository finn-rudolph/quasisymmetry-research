"""Access X153's polynomial chart without its unused exploratory solver."""
import sys,types
sys.dont_write_bytecode=True
sys.path[:0]=['swarm/X153','swarm/X151']
def unused(*a,**kw):
    raise RuntimeError('exploratory solver not used')
sys.modules['testhor']=types.SimpleNamespace(run=unused)
from end2 import Lift,expr,sp
