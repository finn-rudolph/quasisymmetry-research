"""write a Singular script: ideal of the big irreducible factors Q_j(h, g) (generic chart of (ii-b)); std over Q."""
import pickle
d = pickle.load(open('swarm/M31/runs/iib_generic2.pkl', 'rb'))
guards = {'g0', 'h0', '12*h0^2 - 5*h0*g0 - 2'}
Q = []
for fa in d['fac']:
    for q, e in fa:
        if q not in guards and q not in Q:
            Q.append(q)
print('distinct non-guard factors:', len(Q), [len(q) for q in Q])
with open('swarm/M31/runs/iib_generic3.sing', 'w') as fh:
    fh.write('ring r = 0, (h0, g0), dp;\n')
    for i, q in enumerate(Q):
        fh.write('poly Q%d = %s;\n' % (i + 1, q))
    fh.write('ideal I = %s;\n' % ', '.join('Q%d' % (i + 1) for i in range(len(Q))))
    fh.write('option(redSB);\nideal G = std(I);\nprint("STD:"); G;\nprint("dim, vdim:"); dim(G); vdim(G);\n')
    for i in range(len(Q)):
        for j in range(i + 1, len(Q)):
            fh.write('print("gcd Q%d Q%d:"); gcd(Q%d, Q%d);\n' % (i + 1, j + 1, i + 1, j + 1))
    fh.write('quit;\n')
pickle.dump(Q, open('swarm/M31/runs/iib_Q.pkl', 'wb'))
