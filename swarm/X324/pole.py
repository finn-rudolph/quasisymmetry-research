"""Exact fourth-pole response, including the case H does not vanish.
swarm/sw run X324 -u swarm/X324/pole.py

The additive perturbation in the first-column frame is b u^4/K.
No fifth shape and no leading-pole assumption needed for this response.
"""
from collections import defaultdict
import sys
import traceback
import adjoint as ad
from brief.lean_rows import A, b, k, ki, om, g, ZERO, ONE, normal, P, u, v
from chain_check import lower, pivot, subst, EARLY, LATE, m279, quotient
from factors import strip, replace_input, replace_shape, UPPER
from emit_values import raw_lean


def force(p,X):
    return ad.split_forcing(ad.forcing(p,X))


def sub(a,b):
    return {key:a.get(key,ZERO)-b.get(key,ZERO) for key in a.keys()|b.keys()
            if a.get(key,ZERO)!=b.get(key,ZERO)}


def contract(slots,verbose=False):
    ans = {}
    for test in 'HL':
        w = ad.weights(test)
        ans[test] = ad.contract(w,slots)
        hits = w.keys()&slots.keys()
        if verbose:
            print(test,'live slots',len(hits),[sum(t[0]==h for t in hits) for h in 'EGJC'])
            for h,i,j,e in sorted(hits):
                print(f'  {h}[{i},{j},{e}]',slots[h,i,j,e])
    return ans


def main():
    if not __debug__: raise RuntimeError('Assertions required')
    p,sh,rows,sol,F = lower(1)
    # First two degrees suffice. Degree 4 enters at most once in each sum.
    N,L,t = sh[2]
    dl = P.of(b*ki*u**4)
    d = sub(force(p,(N,L+dl,t)),force(p,sh[2]))
    early = {}
    pivot(rows,EARLY[1],early,False)
    print('raw second normal in first-column coordinates', normal(k*N.p[2]))
    print('after first ten pivots',subst(normal(k*N.p[2]),early))
    raw = contract(d)
    print('full response before pivots',raw)
    d0 = {key:subst(z,early) for key,z in d.items() if subst(z,early)}
    resp = contract(d0,True)
    print('response after first ten pivots',resp)
    assert resp['H']==-8*om**2*g['I2']**2/3
    assert normal(14400*resp['L']+m279('FullPole','qJ'))==ZERO
    # Compare *every* changed coefficient, including slots missing the weights,
    # between the third-pole regular representative and its twice-stripped copy.
    replace_input(p,early|{n:ZERO for n in UPPER})
    X,f = strip(replace_shape(sh[3],early),3)
    assert f==F
    X = p.advance(4,X)
    term = p.terminal(X,4)
    tmp = {'Q4':normal(3*om*term.coeff(3,0)), 'C42':term.coeff(1,2), 'C43':term.coeff(0,3)}
    late = {}
    pivot(tmp,LATE,late,False)
    replace_input(p,late)
    Y = replace_shape(X,late)
    Z,J = strip(Y,4)
    assert normal(12*J)==m279('FullConvert','rawJ')
    before,after = force(p,Y),force(p,Z)
    assert sub(before,after)=={key:normal(z*J) for key,z in d0.items() if normal(z*J)}
    assert not (ad.weights('H').keys() & after.keys())
    actual,reg = contract(before),contract(after)
    stmt=raw_lean()
    for test in 'HL':
        assert normal(actual[test]-reg[test]-J*resp[test])==ZERO
        quotient(normal(actual[test]-subst(stmt[test],sol)),F)
        print(test,'regular / restored / response terms',len(reg[test]),len(actual[test]),len(resp[test]))
    assert normal(9*actual['H'])==m279('FullPole','Hreg')
    assert normal(360*actual['L'])==m279('FullPole','L83')
    assert normal(172800*reg['L'])==m279('FullEval','Lreg')
    print('PASS. All changed coefficients, including the restored H and L83 for arbitrary V.')


if __name__ == '__main__':
    try: main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
