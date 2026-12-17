"""Endpoint test, after the first weight A vanishes."""
s=open('swarm/X293/edge.py').read()
s=s.replace('i in range(1,1+int(sys.argv[1]))','i in range(1,1+int(sys.argv[1]))')
s=s.replace("vals=[","A=0\nvals=[")
s=s.replace("print('J',J)","").replace("for e,m,W in M.eigenvects():","for e,m,W in []:")
exec(s)
