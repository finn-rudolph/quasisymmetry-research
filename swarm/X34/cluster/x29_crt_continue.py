"""Continue h0 W=-2 fixed-order modular lifts, and require exact Q equality.
No solver run on import. Every new output lies in swarm/X34/x29/crt.
"""
import importlib.util,sys
from flint import fmpz
spec=importlib.util.spec_from_file_location('x34_modular_bezout','swarm/X34/x29/modular_bezout.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
primes=[32003,1000000007,1000000009];p=1000000011
while len(primes)<30:
 if fmpz(p).is_prime():primes.append(p)
 p+=2
if '--print-primes' in sys.argv:print(','.join(map(str,primes)))
else:
 result=m.recover('swarm/X29/runs/restart_h0_redundant_reduced.json',
  'restart_h0_reduced_liftstd',primes,180,7000,4,False,'liftstd')
 if result.get('verified_characteristic_zero'):
  m.verify_saved('swarm/X29/runs/restart_h0_redundant_reduced.json',
   'swarm/X34/x29/crt/restart_h0_reduced_liftstd.json')
