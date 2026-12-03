# Nonzero exponents with two real meridional strain directions

Evidence: **CLAIM, written algebraic derivations**, and exact computations
where separately identified below. All angular statements are local with
unit major radius. Derivatives `a,b,d` here are the signed Hessian entries
of the normalized flux `W=int dpsi/I`. The angular action can be nonperiodic.

## Eigenvectors and first Jordan fields

For angular exponent `lambda` distinct from `0,+i,-i`, let the axis strain
have meridional entries `u,w,-u`. The axis meridional components `A0,Z0`
and radial shear `h=Z_x` are fixed by these two strain entries. In fact
the axis equations `A_x=(1+lambda²)A0`, `A_y=lambda² Z0` give

    A0=u/(1+lambda²),              h=2w-lambda² Z0,
    lambda(1+lambda²)Z0=(lambda+2b)w+(a-d)u.                   (1)

The last equation follows by inserting h in X26 axis_conditions.md (19).
The toroidal value is `-A0/lambda`. Thus, up to overall complex scalar,
the only modal data at the axis are a point `(u:w)` of the projective
line and the spectral parameter. This also treats `lambda=-2b` when the
axis value is nonzero.

For `lambda=i` there are only Euclidean Killing eigenvectors (X25), so a
nonzero class in strain modulo Killing must have a representative with
`(partial_phi-i)v=k` a nonzero Killing eigenfield. The two Killing
eigenfields are spanned by a horizontal translation and rotation. Write

    k=e^(i phi)[(T-Sz)(e_R+i e_phi)+S R e_z].

Subtracting a Killing eigenfield permits `A0=Z0=0` at angle zero. The
axis strain then fixes the source with

    T=u/(2i),      2i S=(1-2i b)w-i(a-d)u,
    Bv0=-T,        A_y=2i S,       Z_x=2w-2i S.                (2)

To check this, `(partial_phi)^2(v)=-v+2i k` at angle zero. The two
derivative equations in `inverse/axis.md` give `A_x=2i T, A_y=2i S`.
The constant term of their crossed derivative is
`Z_x-2i S-2i[u(a-d)+2wb]=0`. This yields (2). A representative with
`u=w=0` would be Killing by the axis one-jet argument in the same note.
The complex-conjugate case is `lambda=-i`.

## The real-independent strain case closes from flux degree five

Suppose `u,w` are independent over the reals and normalize `u=1` by a
nonzero complex scalar. The parent inverse recurrence gives the following
homogeneous equations for an undetermined update in flux degree m:

    Delta U=-p c x^e W2^k,
    2[(U_xx-U_yy)+2w U_xy]+h(m-1)[(lambda+m b)x^(m-2)
                                        +(m-2)d x^(m-3)y]=0.  (3)

Here `U` is real homogeneous, `p` real, `h` complex, with `c=1,e=0` for
even m or `c=2,e=1` for odd m and `k=floor((m-2)/2)`. This holds also
for a Jordan representative; the known source does not affect fresh columns.

For `m>=5`, taking real and imaginary parts in (3) shows that each of
`U_xy,U_xx-U_yy` has y-degree at most one. Hence mixed powers of U with
y-degree three or higher are zero. The `y²` and `y^(m-2)` coefficients in
the second derivative difference next set the y-degree-two and pure-y
terms of U to zero; these two powers are distinct for m>=5. Only
`x^m,x^(m-1)y` remain. But the GS right side for `p!=0` has y-degree at
least two. Thus `p=0`, then harmonicity gives `U=0` and (3) gives `h=0`.

The two lower updates can be counted completely. Write `c_j` for the
coefficient of `x^(m-j)y^j` in U.

* At m=3, GS gives `c3=-c1/3` and determines the profile in terms of
  `c0,c2`. The y slot of the remaining equation fixes
  `h=-4(c1+w c2)/d`. The x slot becomes
  `(3c0-c2)+2w c1-2(lambda+3b)(c1+w c2)/d=0`.
  Usually this is two independent real conditions, leaving one real
  scalar free. It is only one precisely if
  `w=-conjugate(lambda+3b)/d` (use `Im w!=0` when taking the two
  imaginary coefficients). Then there are two free real scalars.
* At m=4, the y² slot in (3) gives `c3=0`, `c4=c2/6`. GS gives
  `p=-8c2/d`, `c1=4bc2/(3d)`, `c0=(2a/d-1)c2/6`. The xy slot fixes
  `h=-(8/3d)(b/d+w)c2`. The x² slot becomes
  `[a-d-b(lambda+4b)/d-(lambda+2b)w]c2=0`. Thus the update is unique
  except when this complex bracket is zero, in which case there is one
  real free parameter.

Existence can still fail in the inhomogeneous rows. In particular the
`lambda=i` Jordan sector with independent strain directions has at most
the three real Hessian entries, two real entries for `w`, and one initial
real scalar on its ordinary chart. The m=3 or m=4 exceptional equations
each add at most one scalar and restrict the Hessian and strain ratio
at the same time. This count includes the meridional null strain `w=+i`
or `-i`.
