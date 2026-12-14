"""Explore the actual 8x8 rows of X155 check_det.py at one jet: degrees and integer sizes."""
import sys, importlib.util
spec=importlib.util.spec_from_file_location("cd","swarm/X155/check_det.py")
cd=importlib.util.module_from_spec(spec); spec.loader.exec_module(cd)
from flint import fmpq_poly, fmpz
case=tuple(eval(sys.argv[1])) if len(sys.argv)>1 else ("ordinary",0,3,2,-1)
jets=cd.geometry(*case)
rows=cd.full_rows(*jets)
A=[[row.entry(j) for j in range(1,9)] for row in rows]
for i,r in enumerate(A):
    print(i,[p.degree() for p in r])
    import math
    den=1
    for p in r:
        for c in p.coeffs():
            den=math.lcm(den,int(c.q))
    nb=max((abs(int(c*den)).bit_length() for p in r for c in p.coeffs()),default=0)
    print("   lcm den bits",int(den).bit_length(),"max num bits after clearing",nb)
det=cd.determinant(A)
print("det degree",det.degree(),"coeff bits",[ (int(c.p).bit_length(),int(c.q).bit_length()) for c in det.coeffs()])
lead=cd.predicted(*jets)
print("top",det[21],"pred",lead, det[21]==lead)
