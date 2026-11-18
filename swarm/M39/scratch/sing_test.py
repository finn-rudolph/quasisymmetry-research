import subprocess, time, resource, sys
scr = 'ring r = 65521, (x,y,z), dp; short=0; option(redSB); ideal I = x^2+y^2+z^2-3, x*y-z, 2/3*x+y+z-1, (x-1)*(y-2)*18446744073709551625; ideal G = std(I); print(G); print("DIM " + string(dim(G)) + " " + string(vdim(G))); quit;\n'
t0 = time.time()
try:
    r = subprocess.run(['Singular', '-q'], input=scr, capture_output=True, text=True, timeout=30)
    print('rc', r.returncode, 'time %.2f' % (time.time() - t0)); print(r.stdout[-600:]); print(r.stderr[-300:])
except subprocess.TimeoutExpired:
    print('TIMEOUT')
print('rlimit', resource.getrlimit(resource.RLIMIT_AS))
