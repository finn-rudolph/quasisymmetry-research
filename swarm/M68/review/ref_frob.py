"""Referee of M68: independent reading of M68's Frobenius cycle types (frob_p*.jsonl, M40 census mod 53), own code
(no import of frob_analyse_lib), plus synthetic controls with known groups.
- usable: vdim = eliminant degree = n = 536, eliminant squarefree; the pattern must sum to n;
- transitive: for every a in 1..n/2 some element has no sub-multiset of cycle lengths summing to a;
- Jordan: an element with a cycle of prime length q, n/2 < q <= n - 3 (its power by the lcm of the other lengths is a
  q-cycle; transitive + q-cycle with q > n/2 => primitive; primitive + prime cycle q <= n - 3 => contains A_n);
- signs: both parities at one prime => the geometric group is not inside A_n (an F_p-rational Frobenius maps to the
  same generator of G_arith / G_geo at every point; if G_geo = A_n all would have one sign).
Controls: random elements of S_n (must decide), A_n (must fail on signs), S_268 wr S_2 (imprimitive: must fail on
Jordan), S_535 x S_1 (intransitive: must fail on transitivity), at the same sample size 200.
usage: python ref_frob.py FILE.jsonl ...  (from a copy of the repository root)"""
import sys, json, random
n = 536
def isprime(q):
    return q > 1 and all(q % d for d in range(2, int(q ** 0.5) + 1))
def sums(lengths):
    reach = {0}
    for l in lengths:
        reach |= {x + l for x in reach if x + l <= n // 2}
    return reach
def decide(pats):
    trans = all(any(a not in S for S in sums_list) for a in range(1, n // 2 + 1)) if (sums_list := [sums(p) for p in pats]) else False
    jord = [q for p in pats for q in p if isprime(q) and n / 2 < q <= n - 3]
    par = [(n - len(p)) % 2 for p in pats]
    return trans, len(jord), par.count(0), par.count(1), trans and bool(jord) and 0 < par.count(0) < len(par)
def cycletype(perm):
    seen, out = [False] * len(perm), []
    for i in range(len(perm)):
        if not seen[i]:
            l, j = 0, i
            while not seen[j]:
                seen[j] = True; j = perm[j]; l += 1
            out.append(l)
    return sorted(out, reverse=True)
def sign(perm):
    return (len(perm) - len(cycletype(perm))) % 2
for fn in sys.argv[1:]:
    R = [json.loads(l) for l in open(fn) if l.startswith('{')]
    if 'pattern' not in R[0] and 'orbits' in str(R[0]):
        pass
    use = [r['pattern'] for r in R if r.get('vdim') == n and r.get('deg') == n and r.get('sqfree')]
    assert all(sum(p) == n for p in use)
    t, j, ev, od, ok = decide(use)
    print('%s: %d records, %d usable; transitive %s; elements with a prime cycle in (268, 533]: %d; even %d, odd %d; '
          'S_536: %s' % (fn.split('/')[-1], len(R), len(use), t, j, ev, od, ok), flush=True)
rnd = random.Random(2026)
def rand_sn(m):
    q = list(range(m)); rnd.shuffle(q); return q
ctrl = {}
ctrl['S_536'] = [cycletype(rand_sn(n)) for _ in range(200)]
A = []
while len(A) < 200:
    q = rand_sn(n)
    if sign(q) == 0:
        A.append(cycletype(q))
ctrl['A_536'] = A
W = []
for _ in range(200):
    a, b, sw = rand_sn(268), rand_sn(268), rnd.random() < 0.5
    perm = [0] * n
    for i in range(268):
        perm[i] = a[i] + (268 if sw else 0)
        perm[268 + i] = b[i] + (0 if sw else 268)
    W.append(cycletype(perm))
ctrl['S_268 wr S_2'] = W
ctrl['S_535 x S_1'] = [sorted(cycletype(rand_sn(535)) + [1], reverse=True) for _ in range(200)]
for name, pats in ctrl.items():
    t, j, ev, od, ok = decide(pats)
    print('control %-13s: transitive %s; prime cycles in (268, 533]: %d; even %d, odd %d; S_536: %s'
          % (name, t, j, ev, od, ok), flush=True)
