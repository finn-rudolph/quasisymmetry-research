"""ctypes wrapper of installed FLINT's exact rational reconstruction."""
import ctypes as c,math,random,time
from flint import fmpq
class RationalReconstructor:
 def __init__(self,modulus):
  self.lib=c.CDLL('/usr/lib64/libflint.so.22');L=self.lib;P=c.POINTER(c.c_long)
  for name,restype,argtypes in [('fmpz_init',None,[P]),('fmpz_clear',None,[P]),('fmpz_set_str',c.c_int,[P,c.c_char_p,c.c_int]),('fmpz_get_str',c.c_void_p,[c.c_void_p,c.c_int,P]),('fmpq_init',None,[P]),('fmpq_clear',None,[P]),('fmpq_reconstruct_fmpz',c.c_int,[P,P,P])]:
   f=getattr(L,name);f.restype=restype;f.argtypes=argtypes
  self.M=c.c_long(0);self.v=c.c_long(0);self.q=(c.c_long*2)();L.fmpz_init(c.byref(self.M));L.fmpz_init(c.byref(self.v));L.fmpq_init(self.q);L.fmpz_set_str(c.byref(self.M),str(modulus).encode(),10);self.buf=c.create_string_buffer(len(str(modulus))+20);self.denptr=c.cast(c.byref(self.q,c.sizeof(c.c_long)),P);self.closed=False
 def __call__(self,v):
  L=self.lib;L.fmpz_set_str(c.byref(self.v),str(v).encode(),10)
  if not L.fmpq_reconstruct_fmpz(self.q,c.byref(self.v),c.byref(self.M)):return None
  L.fmpz_get_str(self.buf,10,self.q);num=int(self.buf.value);L.fmpz_get_str(self.buf,10,self.denptr);den=int(self.buf.value);return fmpq(num,den)
 def close(self):
  if not self.closed:self.lib.fmpz_clear(c.byref(self.M));self.lib.fmpz_clear(c.byref(self.v));self.lib.fmpq_clear(self.q);self.closed=True
 def __del__(self):self.close()
if __name__=='__main__':
 from fractions import Fraction
 def slow(v,n):
  b=math.isqrt(n//2);r0,r1=n,v;s0,s1=0,1
  while abs(r1)>b:q=r0//r1;r0,r1=r1,r0-q*r1;s0,s1=s1,s0-q*s1
  if not s1 or abs(s1)>b or math.gcd(r1,s1)!=1:return None
  return fmpq(r1,s1)
 R=random.Random(30);n=10**145+37;f=RationalReconstructor(n);ts=time.time()
 for i in range(1000):
  v=R.randrange(n);assert f(v)==slow(v,n),(v,f(v),slow(v,n))
 print('PASS 1000 independent exact reconstruction comparisons',time.time()-ts)
