"""Smallest p-2i for the Laurent monomial k^p b^e u^(m-i) v^i."""
import traceback
import sys
import adjoint as ad
from brief import lean_rows as r
from raw_contract import data


def order(z):
    return min((int(m[r.IX['k']]-m[r.IX['ki']]-2*m[r.IX['v']]) for m in z.to_dict()),default=100)


def main():
    if not __debug__: raise RuntimeError('Assertions required')
    for a in (1,2):
        p,X = data(a)
        for tag,Y in [('V',X),('F',p.Xl(X)),('W',p.W(X))]:
            print('type',a,tag,'min p-2i over N,L,T')
            for m in range(6):
                print(m,*(order(z.p.get(m,r.ZERO)) for z in Y))
        print('W1 leading coefficients',ad.leading(a))
        for tag,z in [('S',p.density),('SB',p.density*p.radial),('SG',p.density*p.longitudinal),('SJ',p.density*p.angular)]:
            print(tag,*(order(z.p.get(m,r.ZERO)) for m in range(6)))
    print('PASS. Lower coefficient orders (100 means zero).')


if __name__ == '__main__':
    try: main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
