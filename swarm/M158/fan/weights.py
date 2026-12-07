"""M158: weights of the dilation (R2) on the exact rows: every monomial of every row has the same weight.  h = h_F has
weight 2 (w_T = -1), so h = 1 is a valid normalization (presolve in curve_fan.py)."""
import pickle, sympy as sp
B = pickle.load(open("scratch/M158/rows_exact.pkl","rb"))
names = B["names"]
wT, wD, wx, wb, wh, wZ = sp.symbols("wT wD wx wb wh wZ")
prof = names[21:]
wp = {p: sp.Symbol("w_"+p) for p in prof}
def weight(k, ex):
    s = k*wT
    for i,n in enumerate(names):
        e = ex[i]
        if not e: continue
        if n=="x": s += e*wx
        elif n=="b": s += e*wb
        elif n=="h": s += e*wh
        elif n[0]=="l" and n[1:].isdigit(): s += e*(int(n[1:])+1)*wD
        elif n[0]=="Z": s += e*(wZ + int(n[1:])*wD)
        else: s += e*wp[n]
    return s
eqs=set()
for r,d in B["rows"].items():
    ks=list(d)
    w0=weight(*ks[0])
    for k in ks[1:]:
        e=sp.expand(weight(*k)-w0)
        if e!=0: eqs.add(e)
sol=sp.solve(list(eqs), [wD,wx,wb,wh,wZ]+list(wp.values()), dict=True)
print(sol)
