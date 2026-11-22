"""M71 item 3 (and item 2, pointwise): SYMBOLIC Cartesian identity for the five polynomials (L13) that Lemma F reads.

Second engine (K57): m71eng.py, written for M71; no code shared with swarm/M25 or swarm/M31. The stored polynomials
are read from swarm/M71/runs/L13_polys.txt (the text dump, in git; dump_L13.py) or, with --pkl, from any copy of
stage6_real.pkl; the sha256 of the file read is printed.

Parametrisation (the base point x = 0 is a general point of the line; gauge c_1(0) = 1):
  lambda = c_1'/c_1 = k + i h with k, h = sum_j k_j x^j / j!, sum_j h_j x^j / j!  (j <= 5, stage j + 2 <= 7),
  c_1 = exp(int_0^x lambda),
  24 gamma_3 = (-5k^2 - 3h^2 + 3k' - 2ga) + i (2g - 6kh + h')   (M25 Lemma 3 (b), used as the DEFINITION of c_3 here),
  c_3 = gamma_3 c_1^2 / conj(c_1),  a, g = sum a_j x^j / j!, sum g_j x^j / j!  (j <= 4, stage j + 3 <= 7),
  c_5 = sum_{i <= 2} (r5i + i s5i) x^i,  c_7 = r70 + i s70   (free).
All 30 real jets of stage <= 7 at the base point are independent variables (k0, g0 included; no 1/k0, 1/g0 needed).

Checks, all as identities in Q[jets] (polynomial, cross-multiplied where a definition divides):
 (L) the geometric line functions of chi equal the input ones (so the parametrisation is a section of the map
     c-jets -> line jets; with its triangular inverse it is onto {c_1(0) = 1, k0 g0 != 0}; see result.md):
     B_y - i B_z = c_1 on l; (B.B') = k |B|^2; B_z B_y' - B_y B_z' = h |B|^2; W = 2 k g |B|^6; a W = B_z N_y - B_y N_z
     (u = N / W, a = B_z u_y - B_y u_z); N_x = 0 on l.
 (a) u_c c_1 = 1 - i a on l (as series); V00 := F_x (G_y + i G_z)(0) = -2 g0 k0 (a0 + i); W(0) = 2 k0 g0.
 (c) r := -d_z u_x(0) and t := -d_x u_z(0) (M26's normal-form r, t in this frame) and the strain s := b S_u(e_x, e_par x e_x):
     2k r = 2kh - 2k^2 a - 2a(2h^2 - k') - (1+a^2) g;  t = a' + h - ka  (at 0);
     4ks = 2(ka)' + 4kh - 4(k^2+h^2)a - (1+a^2)g  (E0), as x-series on l to x^3.
 (P) pivots: T_{1,0}(0) = A c_5(0) + b0 with A = 120 i V00 (= -i aT, aT = -120 V00: M25 Prop. 2 (i), n = 1), no
     conj(c_5); [x] T_{1,0} = A c_5'(0) + A1 c_5(0) + b1; [w^3] T(0) = 840 i V00 c_7(0) + ... (n = 3), no conj(c_7).
 (R1) E1 := D_{1,0} + 2 k0 i T_{1,0}: Re E1 = 0, Im E1 = -g0 R1_stored, E1 free of c_5, c_7.
 (L13) with c_5(0) = N0/A, c_5'(0) = N1/A^2 (the unique solution of T_{1,0} = T_{1,0}' = 0 at 0), fraction-free:
     Psi_T := [A^3 conj(A) (Delta T)_{1,0}(0)]_subst, Psi_D likewise (powers measured from the monomials), and
     Re, Im of aT^3 conj(aT) i (Delta T)_{1,0} = -(240^4/2) k0^2 g0^4 (T11_re, T11_im),
     Re, Im of aT^3 conj(aT) (Delta D)_{1,0}   =  240^4 k0^3 g0^4 (D11_re, D11_im);
     (Delta T)_{1,0}(0), (Delta D)_{1,0}(0) are free of the stage-7 jets (k5, h5, a4, g4, c_5''(0), c_7(0)).
 Negative controls: one coefficient + 1 in each stored polynomial; the gamma_3 dictionary with -5 -> -4.
Usage: python swarm/M71/symb_L13.py [--pkl PATH] [--bad-dict]
"""
import sys, time, pickle, hashlib, argparse
sys.path.insert(0, 'swarm/M71')
from m71eng import Eng, Ser, fq, Fr

ap = argparse.ArgumentParser()
ap.add_argument('--pkl', default='swarm/M71/runs/L13_polys.txt', help='.txt (l13io format) or .pkl')
ap.add_argument('--bad-dict', action='store_true', help='negative control: -5 k^2 -> -4 k^2 in Re 24 gamma_3')
ap.add_argument('--no-l13', action='store_true', help='stop after the pointwise checks')
args = ap.parse_args()
t0 = time.time()
ALL = []


def log(*a):
    print(*a, flush=True)


def report(name, ok, info=''):
    ALL.append(bool(ok))
    log(('PASS ' if ok else 'FAIL ') + name + ((' ' + info) if info else '') + '  [%.1f s]' % (time.time() - t0))


NK, NA = 5, 4
params = (['k%d' % j for j in range(NK + 1)] + ['h%d' % j for j in range(NK + 1)] + ['a%d' % j for j in range(NA + 1)]
          + ['g%d' % j for j in range(NA + 1)] + ['r50', 's50', 'r51', 's51', 'r52', 's52', 'r70', 's70'])
E = Eng(params)
V = E.v
STAGE = {}
for j in range(NK + 1):
    STAGE['k%d' % j] = STAGE['h%d' % j] = j + 2
for j in range(NA + 1):
    STAGE['a%d' % j] = STAGE['g%d' % j] = j + 3
STAGE.update(r50=5, s50=5, r51=6, s51=6, r52=7, s52=7, r70=7, s70=7)
C5 = ['r50', 's50', 'r51', 's51', 'r52', 's52', 'r70', 's70']


def used(f):
    if f.is_zero():
        return set()
    return {n for n, d in zip(E.names, f.degrees()) if d > 0}


def top_stage(*fs):
    u = set().union(*[used(f) for f in fs])
    return max([STAGE[n] for n in u if n in STAGE] + [0])


# ------------------------------------------------------------------ the parametrisation
S1 = Ser(E, 6)
lam = (S1.from_jets([V('k%d' % j) for j in range(NK + 1)]), S1.from_jets([V('h%d' % j) for j in range(NK + 1)]))
Lam = (S1.integ(lam[0]), S1.integ(lam[1]))
c1 = S1.cexp(Lam)
S3 = Ser(E, 4)
k = S3.from_jets([V('k%d' % j) for j in range(5)])
kp = S3.from_jets([V('k%d' % j) for j in range(1, 6)])
h = S3.from_jets([V('h%d' % j) for j in range(5)])
hp = S3.from_jets([V('h%d' % j) for j in range(1, 6)])
a = S3.from_jets([V('a%d' % j) for j in range(5)])
g = S3.from_jets([V('g%d' % j) for j in range(5)])
c5k2 = -4 if args.bad_dict else -5
re24 = S3.add(S3.scal(c5k2, S3.mul(k, k)), S3.scal(-3, S3.mul(h, h)), S3.scal(3, kp), S3.scal(-2, S3.mul(g, a)))
im24 = S3.add(S3.scal(2, g), S3.scal(-6, S3.mul(k, h)), hp)
gam3 = (S3.scal(fq(Fr(1, 24)), re24), S3.scal(fq(Fr(1, 24)), im24))
E3 = S3.cexp((Lam[0][:5], S3.scal(3, Lam[1][:5])))           # exp(2 Lam - conj Lam) = c_1^2 / conj(c_1)
c3 = S3.cmul(gam3, E3)
cs = {1: list(zip(c1[0], c1[1])), 3: list(zip(c3[0], c3[1])),
      5: [(V('r50'), V('s50')), (V('r51'), V('s51')), (V('r52'), V('s52'))], 7: [(V('r70'), V('s70'))]}
log('c_1, c_3 built: terms of [x^6] c_1: %d, [x^4] c_3: %d' % (len(c1[0][6]) + len(c1[1][6]), len(c3[0][4]) + len(c3[1][4])))
chi = E.chi(cs, 7)
lapchi = E.glap(chi)
report('chi exactly harmonic (degree <= 7, %d terms)' % E.nterms(chi), not lapchi)
fl = E.fields(chi, 7, verbose=log)
B, N, W, T, D = fl['B'], fl['N'], fl['W'], fl['T'], fl['D']

# ------------------------------------------------------------------ (L) line functions
L7 = Ser(E, 6)
By, Bz, Bx = E.line(B[1], 7), E.line(B[2], 7), E.line(B[0], 7)
report('B_x = 0 on l (x^0..x^6)', all(p.is_zero() for p in Bx))
report('B_y - i B_z = c_1 on l (x^0..x^6)', all((p - q).is_zero() for p, q in zip(By, c1[0])) and
       all((p + q).is_zero() for p, q in zip(Bz, c1[1])))
L5 = Ser(E, 5)
by5, bz5 = By[:6], Bz[:6]
b2 = L5.add(L5.mul(by5, by5), L5.mul(bz5, bz5))
kk = L5.from_jets([V('k%d' % j) for j in range(6)])
hh = L5.from_jets([V('h%d' % j) for j in range(6)])
lhs_k = L5.add(L5.mul(by5, L5.der(By[:7])[:6]), L5.mul(bz5, L5.der(Bz[:7])[:6]))
# note: der of a length-7 list gives the derivative to x^5 correctly (last entry dropped)
dBy = [By[i + 1] * (i + 1) for i in range(6)]
dBz = [Bz[i + 1] * (i + 1) for i in range(6)]
lhs_k = L5.add(L5.mul(by5, dBy), L5.mul(bz5, dBz))
lhs_h = L5.sub(L5.mul(bz5, dBy), L5.mul(by5, dBz))
report('(B.B\') = k |B|^2 on l (x^0..x^5)', all((p - q).is_zero() for p, q in zip(lhs_k, L5.mul(kk, b2))))
report('B_z B_y\' - B_y B_z\' = h |B|^2 on l (x^0..x^5)', all((p - q).is_zero() for p, q in zip(lhs_h, L5.mul(hh, b2))))
L4 = Ser(E, 4)
Wl = E.line(W, 5)
Nl = [E.line(N[i], 5) for i in range(3)]
by4, bz4 = By[:5], Bz[:5]
b24 = b2[:5]
k4s = kk[:5]
g4s = L4.from_jets([V('g%d' % j) for j in range(5)])
a4s = L4.from_jets([V('a%d' % j) for j in range(5)])
b6 = L4.mul(b24, L4.mul(b24, b24))
report('W = 2 k g |B|^6 on l (x^0..x^4)', all((p - q).is_zero() for p, q in zip(Wl, L4.scal(2, L4.mul(k4s, L4.mul(g4s, b6))))))
report('N_x = 0 on l (x^0..x^4)', all(p.is_zero() for p in Nl[0]))
report('a W = B_z N_y - B_y N_z on l (x^0..x^4)  [a = B_z u_y - B_y u_z, u = N/W]',
       all((p - q).is_zero() for p, q in zip(L4.mul(a4s, Wl), L4.sub(L4.mul(bz4, Nl[1]), L4.mul(by4, Nl[2])))))
report('u.B = 1 on l: B_y N_y + B_z N_z = W (x^0..x^4)',
       all((p - q).is_zero() for p, q in zip(L4.add(L4.mul(by4, Nl[1]), L4.mul(bz4, Nl[2])), Wl)))

# ------------------------------------------------------------------ (a)
c14 = (c1[0][:5], c1[1][:5])
uc_c1 = L4.cmul((Nl[1], Nl[2]), c14)                     # (N_y + i N_z) c_1 = W u_c c_1
rhs = (Wl, L4.scal(-1, L4.mul(Wl, a4s)))                 # W (1 - i a)
report('Lemma 3 (a): u_c c_1 = 1 - i a on l (x^0..x^4)', all((p - q).is_zero() for p, q in zip(uc_c1[0] + uc_c1[1], rhs[0] + rhs[1])))
Fx = E.at(fl['F'], (1, 0, 0))
Gy, Gz = E.at(fl['G'], (0, 1, 0)), E.at(fl['G'], (0, 0, 1))
Gx = E.at(fl['G'], (1, 0, 0))
Fy, Fz = E.at(fl['F'], (0, 1, 0)), E.at(fl['F'], (0, 0, 1))
report('G_x = F_y = F_z = 0 at 0 (so V00 = F_x (G_y + i G_z))', Gx.is_zero() and Fy.is_zero() and Fz.is_zero())
V00 = (Fx * Gy, Fx * Gz)
k0, h0, a0, g0 = V('k0'), V('h0'), V('a0'), V('g0')
report('Lemma 3 (a): V00 = -2 g0 k0 (a0 + i)', (V00[0] + 2 * g0 * k0 * a0).is_zero() and (V00[1] + 2 * g0 * k0).is_zero())
report('Lemma 3 (a): Om00 = i W(0) = 2 i k0 g0', (Wl[0] - 2 * k0 * g0).is_zero())

# ------------------------------------------------------------------ (c) r, t, s
dNx_dy = E.line(E.gder(N[0], 1), 4)
dNx_dz = E.line(E.gder(N[0], 2), 4)
L3 = Ser(E, 3)
W3 = Wl[:4]
rW = -dNx_dz[0]                                          # r W(0) = -d_z N_x(0)
r_rhs = 2 * k0 * h0 - 2 * k0 ** 2 * a0 - 2 * a0 * (2 * h0 ** 2 - V('k1')) - (1 + a0 ** 2) * g0
report('Lemma 3 (c): 2 k r = 2kh - 2k^2 a - 2a(2h^2 - k\') - (1+a^2) g at 0  (r = -d_z u_x)', (2 * k0 * rW - W3[0] * r_rhs).is_zero())
dNz = [Nl[2][i + 1] * (i + 1) for i in range(4)]
dW = [Wl[i + 1] * (i + 1) for i in range(4)]
tW2 = -(dNz[0] * Wl[0] - Nl[2][0] * dW[0])               # t W^2 = -(N_z' W - N_z W') at 0
report('Lemma 3 (c): t = a\' + h - k a at 0  (t = -d_x u_z)', (tW2 - Wl[0] ** 2 * (V('a1') + h0 - k0 * a0)).is_zero())
dNy = [Nl[1][i + 1] * (i + 1) for i in range(4)]
by3, bz3 = By[:4], Bz[:4]
Ny3, Nz3 = Nl[1][:4], Nl[2][:4]
two_s_W2 = L3.add(L3.mul(W3, L3.sub(L3.mul(bz3, dNx_dy[:4]), L3.mul(by3, dNx_dz[:4]))),
                  L3.mul(bz3, L3.sub(L3.mul(dNy, W3), L3.mul(Ny3, dW))),
                  L3.scal(-1, L3.mul(by3, L3.sub(L3.mul(dNz, W3), L3.mul(Nz3, dW)))))
k3s, h3s, a3s, g3s = kk[:4], hh[:4], a4s[:4], g4s[:4]
ka = L4.mul(k4s, a4s)
dka = [ka[i + 1] * (i + 1) for i in range(4)]
E0rhs = L3.add(L3.scal(2, dka), L3.scal(4, L3.mul(k3s, h3s)),
               L3.scal(-4, L3.mul(L3.add(L3.mul(k3s, k3s), L3.mul(h3s, h3s)), a3s)),
               L3.scal(-1, L3.mul(L3.add(L3.const(E.one), L3.mul(a3s, a3s)), g3s)))
report('Lemma 3 (c), (E0): 4 k s = 2(ka)\' + 4kh - 4(k^2+h^2)a - (1+a^2)g on l (x^0..x^3), s = b S_u(e_x, e_par x e_x)',
       all((p - q).is_zero() for p, q in zip(L3.scal(2, L3.mul(k3s, two_s_W2)), L3.mul(L3.mul(W3, W3), E0rhs))))
if args.bad_dict:
    log('(--bad-dict run: the line-function checks above must FAIL)')
    log('ALL OK' if all(ALL) else 'FAILED', round(time.time() - t0, 1), 's')
    sys.exit(0)

# ------------------------------------------------------------------ (P) pivots
T10 = E.comp10(T, 0)
T10p = E.comp10(T, 1)
D10 = E.comp10(D, 0)
r50, s50, r51, s51, r70, s70 = (V(n) for n in ('r50', 's50', 'r51', 's51', 'r70', 's70'))
log('T_{1,0}(0): top stage %d; [x] T_{1,0}: top stage %d; D_{1,0}(0): top stage %d' % (top_stage(*T10), top_stage(*T10p), top_stage(*D10)))
A = (T10[0].derivative(E.idx['r50']), T10[1].derivative(E.idx['r50']))
Ai = (T10[0].derivative(E.idx['s50']), T10[1].derivative(E.idx['s50']))
report('T_{1,0}(0) complex-linear in c_5(0) (d/ds50 = i d/dr50: no conj c_5)', (Ai[0] + A[1]).is_zero() and (Ai[1] - A[0]).is_zero())
report('pivot n = 1: A = 120 i V00  (Th = iT: -120 V00, M25 Prop. 2 (i))', (A[0] + 120 * V00[1]).is_zero() and (A[1] - 120 * V00[0]).is_zero())
b0 = (T10[0] - A[0] * r50 + A[1] * s50, T10[1] - A[1] * r50 - A[0] * s50)
report('T_{1,0}(0) = A c_5(0) + b0 with b0 free of c_5, c_7', all(not (used(p) & set(C5)) for p in b0))
A1 = (T10p[0].derivative(E.idx['r50']), T10p[1].derivative(E.idx['r50']))
A1i = (T10p[0].derivative(E.idx['s50']), T10p[1].derivative(E.idx['s50']))
Ap = (T10p[0].derivative(E.idx['r51']), T10p[1].derivative(E.idx['r51']))
Api = (T10p[0].derivative(E.idx['s51']), T10p[1].derivative(E.idx['s51']))
report('[x] T_{1,0}: coefficient of c_5\'(0) is A, of c_5(0) is A1, complex-linear (no conj)',
       (Ap[0] - A[0]).is_zero() and (Ap[1] - A[1]).is_zero() and (Api[0] + A[1]).is_zero() and (Api[1] - A[0]).is_zero()
       and (A1i[0] + A1[1]).is_zero() and (A1i[1] - A1[0]).is_zero() and not (used(A1[0]) | used(A1[1])) & set(C5))
b1 = (T10p[0] - A[0] * r51 + A[1] * s51 - A1[0] * r50 + A1[1] * s50,
      T10p[1] - A[1] * r51 - A[0] * s51 - A1[1] * r50 - A1[0] * s50)
report('[x] T_{1,0} = A c_5\'(0) + A1 c_5(0) + b1 with b1 free of c_5, c_7', all(not (used(p) & set(C5)) for p in b1))
T30 = E.comp30(T, 0)
P7 = (T30[0].derivative(E.idx['r70']), T30[1].derivative(E.idx['r70']))
P7i = (T30[0].derivative(E.idx['s70']), T30[1].derivative(E.idx['s70']))
report('pivot n = 3: [w^3] T(0) = 840 i V00 c_7(0) + (free of c_7, conj c_7)  (Th: -840 V00)',
       (P7[0] + 840 * V00[1]).is_zero() and (P7[1] - 840 * V00[0]).is_zero() and (P7i[0] + P7[1]).is_zero()
       and (P7i[1] - P7[0]).is_zero() and T30[0].degrees()[E.idx['r70']] <= 1 and T30[1].degrees()[E.idx['s70']] <= 1)

# ------------------------------------------------------------------ stored polynomials
raw = open(args.pkl, 'rb').read()
log('%s sha256 %s' % (args.pkl, hashlib.sha256(raw).hexdigest()))
if args.pkl.endswith('.txt'):
    from l13io import read_txt
    from flint import fmpq
    tn, tp = read_txt(args.pkl)
    st = {'names': tn + ['I'], 'polys': {nm: {e + (0,): fmpq(q.numerator, q.denominator) for e, q in d.items()}
                                         for nm, d in tp.items()}}
    st['polys']['R1_re'] = {}
else:
    st = pickle.loads(raw)
from flint import fmpq_mpoly_ctx, Ordering
RCTX = fmpq_mpoly_ctx.get(st['names'], Ordering.degrevlex)
iI = st['names'].index('I')
imgs = [E.zero if n == 'I' else V(n) for n in st['names']]


def stored(name, bump=False):
    d = dict(st['polys'][name])
    if bump:
        m0 = sorted(d)[len(d) // 2]
        d[m0] = d[m0] + 1
    P = RCTX.from_dict(d)
    assert P.degrees()[iI] == 0
    return P.compose(*imgs, ctx=E.ctx)


for nm in ('R1_im', 'R1_re', 'T11_re', 'T11_im', 'D11_re', 'D11_im'):
    if nm in st['polys']:
        P = RCTX.from_dict(st['polys'][nm])
        log('stored %s: %d terms, variables %s' % (nm, len(P), [n for n, dg in zip(st['names'], P.degrees()) if dg > 0] if not P.is_zero() else '(zero)'))

# ------------------------------------------------------------------ (R1)
ReE1 = D10[0] - 2 * k0 * T10[1]
ImE1 = D10[1] + 2 * k0 * T10[0]
R1 = stored('R1_im')
report('R1: Re E1 = 0 identically', ReE1.is_zero())
report('R1: Im E1 = -g0 R1_stored identically (Im E1: %d terms)' % len(ImE1), (ImE1 + g0 * R1).is_zero())
report('R1: E1 free of c_5, c_7', not (used(ImE1) & set(C5)))
report('R1 negative control (one stored coefficient + 1) detected', not (ImE1 + g0 * stored('R1_im', bump=True)).is_zero())
if args.no_l13:
    log('ALL OK' if all(ALL) else 'FAILED', round(time.time() - t0, 1), 's')
    sys.exit(0)

# ------------------------------------------------------------------ (L13): fraction-free elimination of c_5(0), c_5'(0)
LT = E.glap(T)
LD = E.glap(D)
PT = E.comp10(LT, 0)
PD = E.comp10(LD, 0)
log('(Delta T)_{1,0}(0): %d + %d terms; (Delta D)_{1,0}(0): %d + %d terms' % (len(PT[0]), len(PT[1]), len(PD[0]), len(PD[1])))
S7 = {'k5', 'h5', 'a4', 'g4', 'r52', 's52', 'r70', 's70'}
report('(Delta T)_{1,0}(0) free of stage-7 jets', not ((used(PT[0]) | used(PT[1])) & S7), 'top stage %d' % top_stage(*PT))
report('(Delta D)_{1,0}(0) free of stage-7 jets', not ((used(PD[0]) | used(PD[1])) & S7), 'top stage %d' % top_stage(*PD))

N0 = (-b0[0], -b0[1])


def cm(p, q):
    return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])


def cc(p):
    return (p[0], -p[1])


N1 = (cm(A1, b0)[0] - cm(A, b1)[0], cm(A1, b0)[1] - cm(A, b1)[1])
log('A %d+%d terms, N0 %d+%d, N1 %d+%d' % (len(A[0]), len(A[1]), len(N0[0]), len(N0[1]), len(N1[0]), len(N1[1])))
VAR4 = [E.idx[n] for n in ('r50', 's50', 'r51', 's51')]
from math import comb


def to_complex(P):
    """P = (re, im) polynomial in r50, s50, r51, s51 and the rest -> dict (i0, j0, i1, j1) -> complex poly in the rest,
    for the monomials c50^i0 conj(c50)^j0 c51^i1 conj(c51)^j1 (r = (c + cbar)/2, s = -i (c - cbar)/2)"""
    groups = {}
    for part, f in enumerate(P):
        for m, c in f.to_dict().items():
            e = tuple(int(m[i]) for i in VAR4)
            mm = list(m)
            for i in VAR4:
                mm[i] = 0
            groups.setdefault((e, part), {})[tuple(mm)] = c
    out = {}
    for (e, part), dd in groups.items():
        rest = E.ctx.from_dict(dd)
        # expansion of r^a s^b in (c, cbar) for the two pairs
        exps = [{(0, 0): (Fr(1), Fr(0))}]
        for pair in ((e[0], e[1]), (e[2], e[3])):
            ea, eb = pair
            terms = {}
            for p in range(ea + 1):
                for q in range(eb + 1):
                    # (c + cb)^ea / 2^ea * (-i)^eb (c - cb)^eb / 2^eb
                    coef = Fr(comb(ea, p) * comb(eb, q) * (-1) ** (eb - q), 2 ** (ea + eb))
                    ph = [(1, 0), (0, -1), (-1, 0), (0, 1)][eb % 4]   # (-i)^eb
                    key = (p + q, ea - p + eb - q)
                    old = terms.get(key, (Fr(0), Fr(0)))
                    terms[key] = (old[0] + coef * ph[0], old[1] + coef * ph[1])
            exps.append(terms)
        for (i0, j0), z0 in exps[1].items():
            for (i1, j1), z1 in exps[2].items():
                z = (z0[0] * z1[0] - z0[1] * z1[1], z0[0] * z1[1] + z0[1] * z1[0])
                # rest is real (part 0) or imaginary (part 1): contribution = z * rest * (1 or i)
                if part == 0:
                    contrib = (rest * fq(z[0]), rest * fq(z[1]))
                else:
                    contrib = (rest * fq(-z[1]), rest * fq(z[0]))
                key = (i0, j0, i1, j1)
                o = out.get(key, (E.zero, E.zero))
                out[key] = (o[0] + contrib[0], o[1] + contrib[1])
    return {k_: v for k_, v in out.items() if not (v[0].is_zero() and v[1].is_zero())}


def cpow(p, n):
    r = (E.one, E.zero)
    for _ in range(n):
        r = cm(r, p)
    return r


def eliminate(P, label, force=(3, 1)):
    """A^pa conj(A)^pb * P at c_5(0) = N0/A, c_5'(0) = N1/A^2 (fraction-free). The minimal powers are measured from
    the monomials; M25's elim5 multiplies by aT^(d0 + 2 d1) conj(aT)^(e0 + 2 e1) with the per-variable degrees
    (d0, e0, d1, e1) = (1, 1, 1, 0), i.e. (3, 1); force = (3, 1) reproduces that normalisation."""
    Q = to_complex(P)
    mpa = max(i0 + 2 * i1 for (i0, j0, i1, j1) in Q)
    mpb = max(j0 + 2 * j1 for (i0, j0, i1, j1) in Q)
    dg = [max(key[i] for key in Q) for i in range(4)]
    log('%s: monomials in (c5, conj c5, c5\', conj c5\'): %s; per-variable degrees %s; minimal powers (%d, %d)'
        % (label, sorted(Q), dg, mpa, mpb))
    pa, pb = force
    assert pa >= mpa and pb >= mpb
    Ac, N0c, N1c = cc(A), cc(N0), cc(N1)
    tot = (E.zero, E.zero)
    for (i0, j0, i1, j1), q in Q.items():
        f = cm(cpow(A, pa - i0 - 2 * i1), cpow(Ac, pb - j0 - 2 * j1))
        f = cm(f, cm(cpow(N0, i0), cpow(N0c, j0)))
        f = cm(f, cm(cpow(N1, i1), cpow(N1c, j1)))
        f = cm(f, q)
        tot = (tot[0] + f[0], tot[1] + f[1])
    log('  %s eliminated with powers (%d, %d): %d + %d terms [%.1f s]' % (label, pa, pb, len(tot[0]), len(tot[1]), time.time() - t0))
    return tot, dg, (mpa, mpb)


PsiT, dgT, minT = eliminate(PT, '(Delta T)_{1,0}')
report('(Delta T)_{1,0}: per-variable degrees in (c5, conj c5, c5\', conj c5\') are (1, 1, 1, 0) as in M25 (so aT^3 conj(aT))',
       dgT == [1, 1, 1, 0], 'minimal powers %s' % (minT,))
aT = (-120 * V00[0], -120 * V00[1])
phi = cm(cpow(aT, 3), cc(aT))
A3Ac = cm(cpow(A, 3), cc(A))
report('aT^3 conj(aT) = -A^3 conj(A)', (phi[0] + A3Ac[0]).is_zero() and (phi[1] + A3Ac[1]).is_zero())
# phi * i * (Delta T)_{1,0}|subst = -i * PsiT  ->  (Re, Im) = (Im PsiT, -Re PsiT)
QT = (PsiT[1], -PsiT[0])
cT = -fq(Fr(240 ** 4, 2)) * k0 ** 2 * g0 ** 4
log('Psi_T: %d + %d terms' % (len(PsiT[0]), len(PsiT[1])))
for part, nm in ((0, 'T11_re'), (1, 'T11_im')):
    report('L13 %s: Re/Im of aT^3 conj(aT) i (Delta T)_{1,0} = -(240^4/2) k0^2 g0^4 %s, identically' % (nm, nm),
           (QT[part] - cT * stored(nm)).is_zero())
    report('L13 %s negative control (one stored coefficient + 1) detected' % nm,
           not (QT[part] - cT * stored(nm, bump=True)).is_zero())
report('Psi_T free of c_5, c_7 and of stage-7 jets', not ((used(PsiT[0]) | used(PsiT[1])) & (set(C5) | S7)))
del PsiT, QT
PsiD, dgD, minD = eliminate(PD, '(Delta D)_{1,0}')
report('(Delta D)_{1,0}: per-variable degrees are (1, 1, 1, 0) as in M25 (so aT^3 conj(aT))', dgD == [1, 1, 1, 0],
       'minimal powers %s' % (minD,))
QD = (-PsiD[0], -PsiD[1])                                 # phi * (Delta D)_{1,0}|subst = -PsiD
cD = fq(240 ** 4) * k0 ** 3 * g0 ** 4
log('Psi_D: %d + %d terms' % (len(PsiD[0]), len(PsiD[1])))
for part, nm in ((0, 'D11_re'), (1, 'D11_im')):
    report('L13 %s: Re/Im of aT^3 conj(aT) (Delta D)_{1,0} = 240^4 k0^3 g0^4 %s, identically' % (nm, nm),
           (QD[part] - cD * stored(nm)).is_zero())
    report('L13 %s negative control (one stored coefficient + 1) detected' % nm,
           not (QD[part] - cD * stored(nm, bump=True)).is_zero())
report('Psi_D free of c_5, c_7 and of stage-7 jets', not ((used(PsiD[0]) | used(PsiD[1])) & (set(C5) | S7)))
ORDER = [n for n in params]


def vs(*fs):
    u = set().union(*[used(f) for f in fs])
    return [n for n in ORDER if n in u]


log('variables (all 30 jets of stage <= 7 are independent variables of the engine): %s' % ORDER)
log('  T_{1,0}(0) uses %s' % vs(*T10))
log('  [x] T_{1,0} uses %s' % vs(*T10p))
log('  (Delta T)_{1,0}(0) uses %s' % vs(*PT))
log('  (Delta D)_{1,0}(0) uses %s' % vs(*PD))
log('  dropped out of (Delta T)_{1,0}, (Delta D)_{1,0}: %s' % [n for n in ORDER if n not in set(vs(*PT, *PD))])
log('  after the substitution, Psi_D uses %s' % vs(*PsiD))
log('ALL OK' if all(ALL) else 'FAILED', '(%d checks)' % len(ALL), round(time.time() - t0, 1), 's')
