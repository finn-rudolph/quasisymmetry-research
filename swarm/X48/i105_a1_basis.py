# Last updated 2026-11-27 10:59 by X48
"""Dimension and unweighted finite length of a Z2A1SQ g16 answer."""
import argparse
from hashlib import sha256
from itertools import combinations
from pathlib import Path

from qslib import msolve


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("answer",type=Path)
    parser.add_argument("--provisional",action="store_true")
    args=parser.parse_args()
    answer=msolve.read_answer(args.answer,mode="g1")
    assert answer.ok
    label="PROVISIONAL probabilistic answer" if args.provisional else "answer"
    print(label,sha256(args.answer.read_bytes()).hexdigest())
    if answer.is_unit:
        print("unit")
        return
    leading=[]
    supports=[]
    for monomial in answer.leading_monomials():
        exponents={}
        for term in monomial.replace(" ","").split("*"):
            name,_,power=term.partition("^")
            exponents[name]=int(power or 1)
        for name in ("zg0","zg1"):
            if name in exponents:
                exponents[name],remainder=divmod(exponents[name],16)
                assert not remainder
        leading.append("*".join(f"{n}^{e}" for n,e in exponents.items()))
        supports.append(set(exponents))
    variables=answer.variables
    assert {"zg0","zg1"}<=set(variables)
    codim=next(k for k in range(len(variables)+1)
               if any(all(set(inds)&s for s in supports) for inds in combinations(variables,k)))
    print("leading monomial count",len(leading),"codimension",codim,"dimension",len(variables)-codim)
    length=msolve.vdim(leading,variables)
    print("unweighted length",length)
    if length is not None:
        print("weighted length",16**2*length)


if __name__=="__main__":
    main()
