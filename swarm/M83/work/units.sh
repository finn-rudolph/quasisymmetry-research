# Last updated 2026-11-24 09:50 by M83 (Claude Fable 5.2)
# M83 (extension): the toric chart specs used on the line g0 = 6 (source this file). Names as in NOTES.md / theorem.md Sec. 8.
# w = (2,3,1,1,1) charts (one boundary variable tau; mu-covers for a2v, a3v)
U_nr2w="vars=tau,y2,y3,ys,yn3;bd=tau;a2v=y2*tau^-2;a3v=y3*tau^-3;s1v=ys*tau^-1;nr2=tau^-1;nr3=yn3*tau^-1"
U_a2vw="vars=tau,y3,ys,yn2,yn3;bd=tau;a2v=tau^-2;a3v=y3*tau^-3;s1v=ys*tau^-1;nr2=yn2*tau^-1;nr3=yn3*tau^-1"
U_a3vw="vars=tau,y2,ys,yn2,yn3;bd=tau;a2v=y2*tau^-2;a3v=tau^-3;s1v=ys*tau^-1;nr2=yn2*tau^-1;nr3=yn3*tau^-1"
# blow-up charts of L (weights (0,0,1,-1,1)): B_s (s1v_raw = sig finite, n = 1/s1v_ratio), B_n (nr3_raw = sig finite)
U_Bs="vars=a2,a3,sig,n,m;bd=n;a2v=a2;a3v=a3;s1v=n^-1;nr2=sig*n;nr3=m*n^-1"
U_Bn="vars=a2,a3,sig,n,mp;bd=n;a2v=a2;a3v=a3;nr3=n^-1;nr2=sig*n;s1v=mp*n^-1"
# two-variable charts of the weighted blow-up of l_0 (s1v side) and of l_0' (nr3 side), with theta = T
U_uT="vars=T,U,V,R,m;bd=T,U;th=T;a2v=T^-2;a3v=V*T^-3;s1v=T^-1*U^-1;nr2=R*U*T^-1;nr3=m*T^-1*U^-1"
U_vT="vars=T,W,Up,R,m;bd=T,W;th=T;a2v=Up*T^-2;a3v=T^-3;s1v=T^-1*W^-1;nr2=R*W*T^-1;nr3=m*T^-1*W^-1"
U_rT="vars=T,Z,Up,Vp,m;bd=T,Z;th=T;a2v=Up*T^-2;a3v=Vp*T^-3;s1v=T^-1*Z^-1;nr2=Z*T^-1;nr3=m*T^-1*Z^-1"
U_upT="vars=T,U,V,R,mp;bd=T,U;th=T;a2v=T^-2;a3v=V*T^-3;nr3=T^-1*U^-1;nr2=R*U*T^-1;s1v=mp*T^-1*U^-1"
U_vpT="vars=T,W,Up,R,mp;bd=T,W;th=T;a2v=Up*T^-2;a3v=T^-3;nr3=T^-1*W^-1;nr2=R*W*T^-1;s1v=mp*T^-1*W^-1"
U_rpT="vars=T,Z,Up,Vp,mp;bd=T,Z;th=T;a2v=Up*T^-2;a3v=Vp*T^-3;nr3=T^-1*Z^-1;nr2=Z*T^-1;s1v=mp*T^-1*Z^-1"
# the same without th=T (theta = product of the two boundary variables)
U_u="${U_uT/th=T;/}"; U_v="${U_vT/th=T;/}"; U_r="${U_rT/th=T;/}"; U_up="${U_upT/th=T;/}"; U_vp="${U_vpT/th=T;/}"; U_rp="${U_rpT/th=T;/}"
CRT28="2147483629,2147483587,2147483579,2147483563,2147483549,2147483543,2147483497,2147483489,2147483477,2147483423,2147483399,2147483353,2147483323,2147483269,2147483249,2147483237,2147483179,2147483171,2147483137,2147483123,2147483077,2147483069,2147483059,2147483053,2147483033,2147483029,2147482951,2147482949"
# M72's weights wt = (2,4,1,1,2): the four charts needed (s1v is replaced by the blow-up of its vertex)
U_nr2wt="vars=tau,y2,y3,ys,yn3;bd=tau;a2v=y2*tau^-2;a3v=y3*tau^-4;s1v=ys*tau^-1;nr2=tau^-1;nr3=yn3*tau^-2"
U_a2vwt="vars=tau,y3,ys,yn2,yn3;bd=tau;a2v=tau^-2;a3v=y3*tau^-4;s1v=ys*tau^-1;nr2=yn2*tau^-1;nr3=yn3*tau^-2"
U_a3vwt="vars=tau,y2,ys,yn2,yn3;bd=tau;a2v=y2*tau^-2;a3v=tau^-4;s1v=ys*tau^-1;nr2=yn2*tau^-1;nr3=yn3*tau^-2"
U_nr3wt="vars=tau,y2,y3,ys,yn2;bd=tau;a2v=y2*tau^-2;a3v=y3*tau^-4;s1v=ys*tau^-1;nr2=yn2*tau^-1;nr3=tau^-2"
# blow-up of the vertex [0:0:1:0:0] of the wt-closure, weights (tau, y2, y3, yn2, yn3) = (1,2,4,2,1): chart tau = B_s; the other four, theta = T
U_utT="vars=T,U,V,R,Q;bd=T,U;th=T;a2v=T^-2;a3v=V*T^-4;s1v=T^-1*U^-1;nr2=R*U*T^-1;nr3=Q*T^-2*U^-1"
U_vtT="vars=T,W,Up,R,Q;bd=T,W;th=T;a2v=Up*T^-2;a3v=T^-4;s1v=T^-1*W^-1;nr2=R*W*T^-1;nr3=Q*T^-2*W^-1"
U_rtT="vars=T,Z,Up,Vp,Q;bd=T,Z;th=T;a2v=Up*T^-2;a3v=Vp*T^-4;s1v=T^-1*Z^-1;nr2=Z*T^-1;nr3=Q*T^-2*Z^-1"
U_qtT="vars=T,Y,Up,Vp,R;bd=T,Y;th=T;a2v=Up*T^-2;a3v=Vp*T^-4;s1v=T^-1*Y^-1;nr2=R*Y*T^-1;nr3=T^-2*Y^-1"
# ---- added 2026-11-24 09:50: the order-1 cover (theorem.md Sec. 9)
# cone (wt, w), nr2 leading (blow-up of {tau = y3 = yn3 = 0} of the wt-chart nr2, weights (1,1,1); its tau-chart is the w-chart nr2): theta = T*U
U_P3="vars=T,U,y2,ys,Q;bd=T,U;a2v=y2*T^-2*U^-2;a3v=T^-4*U^-3;s1v=ys*T^-1*U^-1;nr2=T^-1*U^-1;nr3=Q*T^-2*U^-1"
U_PN="vars=T,U,y2,ys,V;bd=T,U;a2v=y2*T^-2*U^-2;a3v=V*T^-4*U^-3;s1v=ys*T^-1*U^-1;nr2=T^-1*U^-1;nr3=T^-2*U^-1"
# cone (wt, e''), e'' = (0,0,1,-2,2) (blow-up of the axis {tau = y2 = y3 = yn2 = 0} of the wt-chart nr3, weights (1;2,4,3)): theta = T
U_X2="vars=T,U,V,R,ys;bd=T,U;th=T;a2v=T^-2;a3v=V*T^-4;s1v=ys*T^-1*U^-1;nr2=R*U^2*T^-1;nr3=T^-2*U^-2"
U_X3="vars=T,U,W,R,ys;bd=T,U;th=T;a2v=W*T^-2;a3v=T^-4;s1v=ys*T^-1*U^-1;nr2=R*U^2*T^-1;nr3=T^-2*U^-2"
U_XN="vars=T,U,W,V,ys;bd=T,U;th=T;a2v=W*T^-2;a3v=V*T^-4;s1v=ys*T^-1*U^-1;nr2=U^2*T^-1;nr3=T^-2*U^-2"
# cone (wt, e'', e) (the same blow-up over the origin of the chart q~ of the vertex blow-up; ys = 1/Y): theta = T
U_Z2="vars=T,U,Y,V,R;bd=T,U,Y;th=T;a2v=T^-2;a3v=V*T^-4;s1v=T^-1*U^-1*Y^-1;nr2=R*U^2*Y*T^-1;nr3=T^-2*U^-2*Y^-1"
U_Z3="vars=T,U,Y,W,R;bd=T,U,Y;th=T;a2v=W*T^-2;a3v=T^-4;s1v=T^-1*U^-1*Y^-1;nr2=R*U^2*Y*T^-1;nr3=T^-2*U^-2*Y^-1"
U_ZN="vars=T,U,Y,W,V;bd=T,U,Y;th=T;a2v=W*T^-2;a3v=V*T^-4;s1v=T^-1*U^-1*Y^-1;nr2=U^2*Y*T^-1;nr3=T^-2*U^-2*Y^-1"
# 44 further 31-bit primes (the next ones below 2147482949), for reconstructions that need more than 28 primes
CRT_MORE="2147482943,2147482937,2147482921,2147482877,2147482873,2147482867,2147482859,2147482819,2147482817,2147482811,2147482801,2147482763,2147482739,2147482697,2147482693,2147482681,2147482663,2147482661,2147482621,2147482591,2147482583,2147482577,2147482507,2147482501,2147482481,2147482417,2147482409,2147482367,2147482361,2147482349,2147482343,2147482327,2147482291,2147482273,2147482237,2147482231,2147482223,2147482121,2147482093,2147482091,2147482081,2147482063,2147482021,2147481997"
# variable orders (M83_ORDER) per unit: free coordinates first, the guard inverse zg just before theta, theta last
declare -A ORD=( [nr2wt]="y2,y3,ys,yn3,zg,tau" [a2vwt]="y3,ys,yn2,yn3,zg,tau" [a3vwt]="y2,ys,yn2,yn3,zg,tau" [nr3wt]="y2,y3,ys,yn2,zg,tau"
  [Bs]="a2,a3,sig,m,zg,n" [Bn]="a2,a3,sig,mp,zg,n" [utT]="Q,V,R,U,zg,T" [vtT]="Q,Up,R,W,zg,T" [rtT]="Q,Up,Vp,Z,zg,T" [qtT]="Up,Vp,R,Y,zg,T"
  [X2]="ys,V,R,U,zg,T" [X3]="ys,W,R,U,zg,T" [XN]="ys,W,V,U,zg,T" [Z2]="V,R,Y,U,zg,T" [Z3]="W,R,Y,U,zg,T" [ZN]="W,V,Y,U,zg,T"
  [P3]="Q,y2,ys,zg,T,U" [PN]="V,y2,ys,zg,T,U" )
