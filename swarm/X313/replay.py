"""Verify the serialized last eliminations without a polynomial library.

Run after certificates.py --json, as described in certificates.md.
Checks the payload as integers, not the derivation of the inputs.
"""
from pathlib import Path
import hashlib
import json
import sys
import traceback


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    payload=Path(sys.argv[1]).read_bytes()
    h=hashlib.sha256(payload).hexdigest()
    print('bytes',len(payload),'sha256',h)
    assert h=='736e4158f3aee1a1e3af0d1e01af3bd4f9d200b5833a2840c60352e07a3d5f9d'
    data=json.loads(payload)
    targets={'full-0':{0:1},'full-1':{0:1},
             'half':{8:36,6:-47,4:-14,2:25},
             'third':{11:1,9:-2,7:1}}
    assert data.keys()==targets.keys()
    total=0
    for name in sorted(data):
        d=data[name]
        full=name.startswith('full')
        assert d['variables']==(['R','v','u'] if full else ['A','r'])
        n=len(d['variables'])
        # Map exponents to base-32 integers. Every factor has digits <16,
        # so products never carry and distinct exponents never collide.
        def decode(rows):
            assert rows
            result={}
            for row in rows:
                assert len(row)==n+1 and all(type(z) is int for z in row)
                assert row[-1] and all(0<=z<16 for z in row[:-1])
                pos=sum(z<<(5*i) for i,z in enumerate(row[:-1]))
                assert pos not in result
                result[pos]=row[-1]
            return result
        target=decode(d['target'])
        shape=targets[name]
        den=target[max(shape)]//shape[max(shape)]
        assert den>0 and target=={i:den*c for i,c in shape.items()}
        assert len(d['inputs'])==len(d['multipliers'])==(4 if full else 3)
        count=0
        residual=[0]*(32**n)
        for coeffs,mult in zip(d['inputs'],d['multipliers']):
            left,right=decode(coeffs),decode(mult)
            count+=len(left)*len(right)
            for i,a in left.items():
                for j,b in right.items():
                    residual[i+j]+=a*b
        for i,c in target.items():
            residual[i]-=c
        assert not any(residual)
        total+=count
        print(name,'identity checked, products',count,'positive factor bits',den.bit_length())
    assert total==11615
    print('PASS. Serialized integer identities,',total,'products in total.')


if __name__=='__main__':
    try:
        main()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
