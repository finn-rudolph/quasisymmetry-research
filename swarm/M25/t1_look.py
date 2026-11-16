"""First look: line values and the level-1 components of T and D (Nchi = 5)."""
import sys, time
from linesys import *
t0 = time.time()
S = build(5, verbose=True)
R = S['R']
def show(name, f, maxlen=400):
    s = str(f)
    print(name, ': terms', len(f), 'weights', sorted(R.wdeg(f)), '\n   ', s if len(s) <= maxlen else s[:maxlen] + ' ...')
show('F00', S['F'].get(0, 0))
show('F11', S['F'].get(1, 1))
show('F20', S['F'].get(2, 0))
show('G10', S['G'].get(1, 0))
show('H00', S['H'].get(0, 0))
show('V00', S['V'].get(0, 0))
show('Om00', S['Om'].get(0, 0))
show('J..', S['J'].get(1, 0))
show('Th10', S['Th'].get(1, 0), 200)
show('Dn10', S['Dn'].get(1, 0), 200)
print('Th keys', sorted(S['Th'].c), 'N', S['Th'].N, 'Dn keys', sorted(S['Dn'].c), S['Dn'].N)
print('time', time.time() - t0)
