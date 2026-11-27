# Last updated 2026-11-27 10:01 by X48
"""Check the exact saturation identity needed for the K0 quadratic pencil."""
from i105_exact import FREE, Laurent, integral
from i105_order2 import load_normal, rank_minors, normalized_direction


def main():
    ring=Laurent(FREE)
    _,_,normal,matrix,_,active,cols,*_=load_normal(ring)
    R,n=normalized_direction()
    found=rank_minors(matrix,active,cols,ring)
    for ids,det in found.items():
        coeff,rem=ring.divide(det,R)
        assert not rem and integral(coeff), ids
    mismatches=[i for i in active
                if ring.norm(sum(matrix[i][j]*n[j] for j in cols)-matrix[i][-1]*R)]
    assert not mismatches
    print("exact p-integral rank-minor quotients",len(found),
          "reduced normal syzygy in all rows",len(active),flush=True)


if __name__=="__main__":
    main()
