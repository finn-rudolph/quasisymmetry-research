# An orthogonal system with a rotational coordinate sum

**CLAIM. Lemma 10.** This is a local flat-space calculation used in [stationary.md](stationary.md). Let $\mathcal X$ be a smooth Euclidean parametrization with coordinates $(\sigma,x,y)$, put $u=x-y$ and take
$$
     d\tau=d\sigma-a(u)\,dx-b(u)\,dy,\qquad
                   a+b=1,\quad ab\ne0 .
$$
Suppose $\partial_\sigma+\partial_x+\partial_y$ induces a Euclidean rotation $R$ of angular speed one. Suppose
$$
   \mathcal X_\sigma=h e_0,\qquad \mathcal X_x=X e_1,\qquad
   \mathcal X_y=Y e_2 ,
$$
for a smooth positively oriented orthonormal frame. Let $h=h(\tau)>0$ be analytic and nonconstant, and $X,Y$ signed functions of $(\tau,u)$. With primes in $\tau$, assume
$$
                   (X Y/h)'=A(u) X^2+B(u) Y^2 .                    \tag{1}
$$
Suppose for $u$ in an open interval we have a simple zero of $Y$ with $X\ne0$ at one fixed $\tau$ and a simple zero of $X$ with $Y\ne0$ at another fixed $\tau$. The coordinates and frame need only be defined on strips near the two zeros. Assume $A,B,a,b$ are the same functions on both strips. Then on an open set off the zeros the cylindrical radius is a function of $\tau$ alone.

No sign assumption on the rates or convexity of the image is used. It is important that **both** strips are present, as they determine $A$ and $B$ separately.

## 1. Connection

Use subscripts $0,1,2$ for the three coordinate derivatives and set $H_i=h,X,Y$ respectively. Define the rotation coefficients $\beta_{ij}=\partial_i H_j/H_i$ for $i\ne j$ away from the zero sets. By mixed derivatives and orthogonality
$$
 \partial_j e_i=\beta_{ij} e_j,\quad
 \partial_i e_i=-\sum_{j\ne i}\beta_{ji}e_j,\qquad
 \partial_i H_j=\beta_{ij} H_i .
$$
Thus the coefficients extend smoothly to the zero sets. Equality of mixed derivatives also gives
$$
 \partial_x\partial_y h=(\partial_x h)(\partial_y X)/X+
                              (\partial_y h)(\partial_x Y)/Y .        \tag{2}
$$
For instance compare the $e_0$ components of $\partial_y\partial_\sigma e_1$ and $\partial_\sigma\partial_y e_1$ to get $\partial_y\beta_{10}=\beta_{12}\beta_{20}$.

Write $R=e_z\times\mathcal X$ about an origin on the axis and $z_i=-e_z\cdot e_i$. The frame rotates under the sum of the three coordinate derivatives since the factors are invariant. Consequently
$$
\begin{gathered}
 z_2=\beta_{10}-\beta_{01}=-a h'/X-X'/h,\qquad
 z_1=\beta_{02}-\beta_{20}=Y'/h+b h'/Y,\\
 z_0=\beta_{21}-\beta_{12},\qquad h z_0+X z_1+Y z_2=0,\qquad
                      z_0^2+z_1^2+z_2^2=1 ,\\
 z_1'=-a h' z_0/X,\qquad z_2'=-b h' z_0/Y,\qquad
 z_0'=a h' z_1/X+b h' z_2/Y .                                      \tag{3}
\end{gathered}
$$
The last row comes from the frame derivatives. The squared radius is $|R|^2=h^2+X^2+Y^2$.

## 2. First consequences at $Y=0$

Place $\tau=0$ at this zero. Here $h'=0$ since $\partial_y h=-b h'=\beta_{20} Y$. In $(\tau,u)$ variables (2) reads, off the zero,
$$
  a_u+ab\,h''/h'= -a(\partial_y X)/X-b(\partial_x Y)/Y,\quad
    \partial_x=\partial_u-a\partial_\tau,\quad
    \partial_y=-\partial_u-b\partial_\tau .                         \tag{4}
$$
Since $Y$ has a simple zero at a common time, the right side has residue $ab$ in $\tau$, in the sense of the coefficient of $1/\tau$. The analytic $h'$ therefore has a simple zero.

Choose Cartesian length units so $h(0)=1$, keeping the parameters $\sigma,x,y$ fixed. Under that change the three length factors scale alike, the rotation still has unit angular speed, and (1) retains its form with rescaled $A,B$. In the following formulas letters on the right without derivatives denote values at zero whenever we evaluate a derivative there. Write
$$
       d=A X,\quad v=z_1-d,\quad H=h''(0).
$$
From (1), (3) we have $Y'=d\ne0,\ X'=-z_2,\ b H=d v$, so $v\ne0$. Differentiating (1) at zero gives $Y''=0$, since the terms containing $X'$ cancel. In (3), $z_1'=0$ at zero, so differentiating $z_1=Y'/h+b h'/Y$ gives $h'''=0$. Now compare constant terms in (4). Since $\partial_y X=\beta_{21}Y$ vanishes there, we get
$$
             a_u=-b d_u/d,\qquad d=c b,\qquad v=H/c
$$
with $c$ a nonzero constant on the interval. This also makes $v$ constant.

At zero one has $X_u=-b X'=b z_2$, $\beta_{12}=-a A$, $\beta_{21}=z_0-a A$. Taking $b\partial_x-a\partial_y$ at fixed $\tau$ in the frame gives
$$
 (z_1)_u=-b\beta_{01} z_0-(b\beta_{21}+a\beta_{12}) z_2
                =a A z_2 .
$$
But $z_1=v+cb$, so $c b_u=a A z_2$ and $b_u=a X_u/X$. Thus $a X=L$ is a nonzero constant, and $A/(ab)=c/L$ is constant. By interchanging $x,y$ and replacing the ordered normal pair by $(e_2,-e_1)$ the same argument applies at the other zero. It shows
$$
                        B/(ab)=k
$$
is also constant. Independent normalization of length on that strip has no effect on constancy.

## 3. Fourth derivative

At $Y=0$ in the first normalization write $z=z_1=v+d$, $q=z_2$, so $z_0=-Xz$. Differentiation of (1), (3) gives
$$
\begin{aligned}
 X''&=-v X z-a H/X,\qquad z_1''=a H z ,\\
 Y'''&=d\left(3H+v z+(a H+2q^2)/X^2+2B d/X\right),\\
 b h^{(4)}&=3d H(d+a z)+(v-3d)Y''' .
\end{aligned}                                                       \tag{5}
$$
For the last two equations compare degree two in $(XY)' h-XY h'=h^2(A X^2+B Y^2)$ and degree three in $Y Y'=h(Y z_1-b h')$. Thus the division by $Y$ costs exactly one order.

In (5) use $q^2=1-(1+X^2)z^2$, $X=L/a$, $d=cb$, $H=cv$, $B=kab$, $b=1-a$. We obtain $h^{(4)}/c$ as a polynomial of degree at most five in $a$. Its coefficient of $a^5$ is
$$
                  6c^2(k/L-c/L^2).
$$
If this vanishes, its coefficient of $a^4$ is $15c^2 v/L^2\ne0$. These short identities, including (5), have an **exact** internal check in [orthogonal_check.py](orthogonal_check.py), [output](orthogonal_check.txt). Run

    SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X314 swarm/X314/orthogonal_check.py

Thus $a$ is constant since $h^{(4)}(0)$ is common to the interval. All parameters and the initial $X,Y,z_i$ are now constant, with $z_2=0$ since $X_u=0$.

## 4. Uniqueness through the fold

To see ordinary differential equation uniqueness directly, substitute the first row of (3) into (1). This gives
$$
 h'=\frac{XY(X z_1-Y z_2-A X^2-B Y^2)}
             {aY^2+bX^2+X^2 Y^2/h^2}.
$$
The denominator is nonzero at this fold. Both $h'/X$ and $h'/Y$ thereby become smooth. Together with (3) this is a smooth autonomous system for $h,X,Y,z_i$ even there. The common initial data therefore give a common radius on a smaller open strip. This proves Lemma 10.
