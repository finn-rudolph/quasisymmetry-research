import sys
sys.path.insert(0, "swarm/M293")
from place import *
loc = LocG(2, real=False)
a = loc.a
print('VARS', a.names)
