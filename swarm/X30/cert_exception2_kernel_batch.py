"""Bounded sequential kernel jobs in one authorized X30 process."""
import sys,runpy
for pair in ['012_013','012_014','012_023','012_pair012_013']:
 print('PAIR_BEGIN',pair,flush=True);sys.argv=['cert_exception2_toeplitz.py',pair,'--order','2'];runpy.run_path('swarm/X30/cert_exception2_toeplitz.py',run_name='__main__')
