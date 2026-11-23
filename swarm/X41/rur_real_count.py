# Last updated 2026-11-22 23:13 by X41 (Codex)
"""Exact FLINT Sturm counts through the repository's bundled C library.

The Python binding lacks real_roots for fmpz_poly. The narrow C ABI adapter
uses fresh C polynomials, never Python object memory. Run the full polynomial
only in the heavy slot; the toy checks are light. Independent audit required.
"""
import argparse,ctypes,hashlib,resource,subprocess,time
from pathlib import Path
import flint
from flint import fmpz_poly
from rur_newton import read_checkpoint,write_checkpoint
HERE=Path(__file__).resolve().parent;ROOT=HERE.parent.parent

class ZPoly(ctypes.Structure):
    _fields_=[('coeffs',ctypes.c_void_p),('alloc',ctypes.c_long),('length',ctypes.c_long)]

def library():
    paths=list((ROOT/'.venv/lib/python3.12/site-packages/python_flint.libs').glob('libflint-*.so.*'));assert len(paths)==1
    lib=ctypes.CDLL(str(paths[0]));ptr=ctypes.POINTER(ZPoly)
    lib.fmpz_poly_init.argtypes=[ptr];lib.fmpz_poly_init.restype=None
    lib.fmpz_poly_clear.argtypes=[ptr];lib.fmpz_poly_clear.restype=None
    lib.fmpz_poly_set_str.argtypes=[ptr,ctypes.c_char_p];lib.fmpz_poly_set_str.restype=ctypes.c_int
    lib.fmpz_poly_num_real_roots_sturm.argtypes=[ptr];lib.fmpz_poly_num_real_roots_sturm.restype=ctypes.c_long
    lib._fmpz_poly_num_real_roots_sturm.argtypes=[ctypes.POINTER(ctypes.c_long),ctypes.POINTER(ctypes.c_long),ctypes.c_void_p,ctypes.c_long]
    lib._fmpz_poly_num_real_roots_sturm.restype=None
    return paths[0],lib

def count(cs,lib):
    assert len(cs)>2 and cs[0] and cs[-1]
    p=ZPoly();lib.fmpz_poly_init(ctypes.byref(p))
    try:
        raw=(str(len(cs))+'  '+' '.join(map(str,cs))).encode()
        assert lib.fmpz_poly_set_str(ctypes.byref(p),raw)==0
        assert p.length==len(cs) and p.alloc>=p.length and p.coeffs
        first=ctypes.c_long(-1);second=ctypes.c_long(-1)
        lib._fmpz_poly_num_real_roots_sturm(ctypes.byref(first),ctypes.byref(second),p.coeffs,p.length)
        return first.value,second.value
    finally:lib.fmpz_poly_clear(ctypes.byref(p))

def selftest(lib):
    x=fmpz_poly([0,1]);tests=[((x+2)*(x-1)*(x-3)*(x*x+1),(1,2)),
      ((x+1)*(x+3)*(x-2),(2,1)),(x*x+1,(0,0)),(x*x-2,(1,1))]
    results=[]
    for f,wanted in tests:
        raw=count(list(map(int,f.coeffs())),lib);results.append((raw,wanted))
    if all(raw==expected for raw,expected in results):order='negative_positive'
    elif all(raw[::-1]==expected for raw,expected in results):order='positive_negative'
    else:raise AssertionError(('STURM_ABI_CONTROL_FAILED',results))
    print('SELFTEST_PASS','four_exact_squarefree_polynomials','output_order',order,flush=True)
    return order

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--self-test',action='store_true');a=ap.parse_args()
    path,lib=library();order=selftest(lib)
    if a.self_test:return
    start=time.monotonic();src=HERE/'runs/rur_candidate_P.json.gz';d=read_checkpoint(src)
    assert d['squarefree_over_Q'];cs=list(map(int,d['primitive_integer_coefficients']))
    print('BEGIN_STURM','degree',len(cs)-1,'height',max(abs(c).bit_length() for c in cs),flush=True)
    raw=count(cs,lib);negative,positive=raw if order=='negative_positive' else raw[::-1]
    assert min(negative,positive)>=0 and (len(cs)-1-negative-positive)%2==0
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
      'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'library_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
      'method':'Exact _fmpz_poly_num_real_roots_sturm with four ABI controls and fresh initialized/set/cleared C polynomial',
      'positive_t_roots':positive,'negative_t_roots':negative,'zero_t_roots':0,
      'real_reconstructed_parameter_pairs':2*positive,'seconds':time.monotonic()-start,
      'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
      'scope':'Exact real-root count of the reconstructed rational P polynomial, pending independent replay. It counts actual reconstructed source pairs only after all four Q source identities pass; not the entire Gamma11 unless completeness is separately proved.'}
    write_checkpoint(HERE/'runs/rur_real_count.json.gz',out)
    print('COMPLETE',out,flush=True)
if __name__=='__main__':main()
