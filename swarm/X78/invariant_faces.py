"""Toric faces of the sampled four-velocity G,Psi system, including the affine guard check."""
from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations
from math import gcd,lcm
from pathlib import Path
import subprocess
import sys
import numpy as np
from scipy.spatial import ConvexHull
from sympy import Matrix
from qslib import msolve

def hull(points):
    pts=np.unique(points,axis=0)
    return pts[ConvexHull(pts).vertices]

def normals(pts):
    faces={}
    cv=ConvexHull(pts)
    for simplex in cv.simplices:
        vertices=pts[simplex]
        matrix=Matrix((vertices[1:]-vertices[0]).tolist())
        if matrix.rank()!=len(pts[0])-1: continue
        vec=matrix.nullspace()[0]
        factor=lcm(*(int(e.q) for e in vec))
        w=np.array([int(e*factor) for e in vec], dtype=np.int64)
        w//=gcd(*map(int,w))
        dot=pts@w
        if dot[simplex[0]]!=min(dot): 
            assert dot[simplex[0]]==max(dot)
            w=-w
            dot=-dot
        face=frozenset(i for i,z in enumerate(dot) if z==min(dot))
        if face in faces: assert faces[face]==tuple(w)
        faces[face]=tuple(w)
    return faces

def all_faces(pts):
    facets=normals(pts)
    seen={frozenset(range(len(pts))):()}
    todo=list(seen)
    while todo:
        current=todo.pop()
        for face,w in facets.items():
            cut=current&face
            if cut and cut not in seen:
                seen[cut]=seen[current]+(w,)
                todo.append(cut)
    del seen[frozenset(range(len(pts)))]
    return {k:tuple(map(int,np.sum(vals,axis=0))) for k,vals in seen.items()}

def textpoly(poly,names):
    def mono(e):
        return ''.join('*'+v+(('^'+str(d)) if d>1 else '') for v,d in zip(names,e) if d)
    return '+'.join(str(c)+mono(e) for e,c in poly.items())

def restrict(face_rows,columns):
    out=[]
    for raw in face_rows:
        pts=[tuple(int(m[j]) for j in columns) for m in raw]
        lo=[min(k) for k in zip(*pts)]
        res={tuple(e-b for e,b in zip(m,lo)):c for m,c in zip(pts,raw.values())}
        assert len(res)==len(raw)
        out.append(res)
    return out

def singular(p,polys,names,torus,seconds):
    names=tuple(names)
    eqs=[textpoly(f,names) for f in polys]
    if torus: eqs.append('zz*'+'*'.join(names)+'-1')
    rn=names+(('zz',) if torus else ())
    script='ring R=%d,(%s),dp;option(redSB);ideal I=%s;ideal B=std(I);print("OUTPUT "+string(dim(B))+" "+string(vdim(B)));quit;'%(p,','.join(rn),','.join(eqs))
    proc=subprocess.run(['Singular','-q'],input=script,text=True,capture_output=True,timeout=seconds)
    assert proc.returncode==0 and '?' not in proc.stdout and not proc.stderr,proc.stdout[-350:]+proc.stderr[-350:]
    line=next(x for x in proc.stdout.splitlines() if x.startswith('OUTPUT '))
    return tuple(map(int,line.split()[1:]))

def stable_volume(pts):
    obj=ConvexHull(pts)
    determinants=np.linalg.det(pts[obj.simplices])
    assert np.max(np.abs(determinants-np.round(determinants)))<1.e-4
    volume=int(np.abs(np.round(determinants)).sum())
    assert abs(obj.volume*24-volume)<1.e-4
    return volume

def main():
    ap=ArgumentParser()
    ap.add_argument('input',type=Path)
    ap.add_argument('--seconds',type=int,default=20)
    ap.add_argument('--affine',action='store_true')
    args=ap.parse_args()
    lines=args.input.read_text().splitlines()
    names=lines[0].split(',')
    p=int(lines[1]); polys=[]
    for line in lines[2:-1]:
        raw=msolve.parse_polynomial(line.rstrip(','),names)
        assert all(e[0]==0 for e in raw)
        polys.append({e[1:]:c for e,c in raw.items()})
    assert len(polys)==5
    if args.affine:
        for k in (4,5):
            try: print('affine',k,singular(p,polys[:k],names[1:],False,args.seconds),flush=True)
            except subprocess.TimeoutExpired: print('affine timeout',k,flush=True)
    sets=[hull(np.array(list(row),dtype=np.int32)) for row in polys]
    sums={}
    acc=0
    for k in range(1,5):
        for key in combinations(range(4),k):
            if k==1: h=sets[key[0]]
            else: h=hull((sums[key[:-1]][:,None,:]+sets[key[-1]][None,:,:]).reshape((-1,4)))
            sums[key]=h
            acc+=(-1)**(4-k)*stable_volume(h)
    assert acc%24==0
    print('sampled G mixed volume',acc//24,flush=True)
    pts=hull((sums[(0,1,2,3)][:,None,:]+sets[4][None,:,:]).reshape((-1,4)))
    faces=all_faces(pts)
    print('Minkowski sum vertices and proper faces',len(pts),len(faces),flush=True)
    eligible=0; tested={}
    for face,w in sorted(faces.items(),key=lambda x:(-len(x[0]),x[1])):
        rows=[]
        for row in polys:
            dots={e:sum(a*b for a,b in zip(e,w)) for e in row}
            lo=min(dots.values()); rows.append({e:c for e,c in row.items() if dots[e]==lo})
        if any(len(row)==1 for row in rows): continue
        w=np.array(w,dtype=np.int64); w//=gcd(*map(int,w))
        diffs=[]
        for row in rows:
            rr=np.array(list(row),dtype=np.int64)
            diffs.extend(x.tolist() for x in rr[1:]-rr[0])
        piv=tuple(Matrix(diffs).rref()[1])
        eligible+=1
        red=restrict(rows,piv)
        key=tuple(tuple(q.items()) for q in red)
        if key not in tested:
            try: tested[key]=singular(p,red,[names[1+i] for i in piv],True,args.seconds)
            except subprocess.TimeoutExpired: tested[key]='TIMEOUT'
        print('face',tuple(map(int,w)),len(face),tuple(map(len,rows)),piv,tested[key],flush=True)
    print('eligible, unique',eligible,len(tested),flush=True)

if __name__=='__main__':
    main()
