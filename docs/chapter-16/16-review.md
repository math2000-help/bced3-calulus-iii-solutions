# Chapter 16 Review Exercises

## Key formulas

!!! note "Double integrals and Fubini's Theorem (Theorems 16.1, 16.2)"
    *Rectangle (Theorem 16.1).* If \(f\) is continuous on \(R = \{(x, y): a \le x \le b,\ c \le y \le d\}\), then

    \[
    \iint_R f(x, y) \dd A = \int_a^b \int_c^d f(x, y) \dd y \dd x = \int_c^d \int_a^b f(x, y) \dd x \dd y .
    \]

    *General region (Theorem 16.2).* If \(f\) is continuous on \(R = \{(x, y): a \le x \le b,\ g(x) \le y \le h(x)\}\) with \(g\), \(h\) continuous and \(g \le h\), then

    \[
    \iint_R f(x, y) \dd A = \int_a^b \int_{g(x)}^{h(x)} f(x, y) \dd y \dd x ,
    \]

    and in the same way \(\int_c^d \int_{G(y)}^{H(y)} f(x, y) \dd x \dd y\) for \(R = \{c \le y \le d,\ G(y) \le x \le H(y)\}\).

    *Working rule.* In the inner integral the outer variable is held constant. Every substitution changes the limits too.

    *Changing the order.* Write the region as inequalities, draw it, then solve each boundary for the other variable. The integrand does not change; only the limits do. Change the order when the inner integral has no elementary antiderivative in the given order (for example \(\sin x^2\), \(\cos(\pi x^4 y)\) in \(x\)), or when it removes a split.

    *Product rule for integrals.* \(\int_c^d \int_a^b g_1(x)\, g_2(y) \dd x \dd y = \left(\int_a^b g_1(x) \dd x\right)\left(\int_c^d g_2(y) \dd y\right)\) holds when the integrand is a product of a function of \(x\) only and a function of \(y\) only, over a rectangle.

    *When to use:* Exercises 1(a), 2–7, 11, 12, 14–16, 39.

!!! abstract "Area, volume and average value"
    *Area of a plane region.* \(\text{area}(R) = \iint_R 1 \dd A\). For \(R\) between \(y = g(x)\) (bottom) and \(y = h(x)\) (top) this is \(\int_a^b (h(x) - g(x)) \dd x\). The boundary curves meet where their formulas are equal; a test point between the meeting points tells which curve is on top.

    *Volume between two surfaces.* If \(g(x, y) \le f(x, y)\) on \(R\), the solid between them has volume

    \[
    V = \iint_R \bigl(f(x, y) - g(x, y)\bigr) \dd A = \iiint_D 1 \dd V .
    \]

    The shadow \(R\) of the solid is often found where the two surfaces meet.

    *Average value.* Over a plane region and over a solid:

    \[
    \bar f = \frac{1}{\text{area}(R)} \iint_R f \dd A , \qquad \bar f = \frac{1}{\text{volume}(D)} \iiint_D f \dd V .
    \]

    *When to use:* Exercises 8–10, 19–23, 32–38, 42, 43, 46, 47, 50–52, 65, 66.

!!! note "Double integrals in polar coordinates (Theorems 16.3, 16.4)"
    *Conversion.* \(x = r\cos\theta\), \(y = r\sin\theta\), \(x^2 + y^2 = r^2\) and

    \[
    dA = r \dd r \dd \theta .
    \]

    *Theorem 16.4.* If \(f\) is continuous on \(R = \{(r, \theta): 0 \le g(\theta) \le r \le h(\theta),\ \alpha \le \theta \le \beta\}\) with \(0 < \beta - \alpha \le 2\pi\), then

    \[
    \iint_R f(x, y) \dd A = \int_\alpha^\beta \int_{g(\theta)}^{h(\theta)} f(r\cos\theta, r\sin\theta)\, r \dd r \dd \theta .
    \]

    (Theorem 16.3 is the case of constant \(g\) and \(h\), a polar rectangle.) The area of \(R\) is \(\int_\alpha^\beta \int_{g(\theta)}^{h(\theta)} r \dd r \dd \theta = \frac12\int_\alpha^\beta \bigl(h(\theta)^2 - g(\theta)^2\bigr) \dd \theta\).

    *Where polar curves meet.* Set the two formulas equal and solve for \(\theta\); check the origin separately, because a curve can pass through it at a different angle than the other curve.

    *Useful polar curves.* \(r = 2a\sin\theta\) is the circle of radius \(a\) centered at \((0, a)\) (\(0 \le \theta \le \pi\)); \(r = 2a\cos\theta\) is the circle of radius \(a\) centered at \((a, 0)\) (\(-\frac\pi2 \le \theta \le \frac\pi2\)); \(r = c\sec\theta\) is the vertical line \(x = c\).

    *When to use:* Exercises 13, 17–22, 41, 55, 63.

!!! note "Triple integrals (Theorem 16.5)"
    If \(f\) is continuous on

    \[
    D = \{(x, y, z): a \le x \le b,\ g(x) \le y \le h(x),\ G(x, y) \le z \le H(x, y)\}
    \]

    with continuous limit functions, then

    \[
    \iiint_D f(x, y, z) \dd V = \int_a^b \int_{g(x)}^{h(x)} \int_{G(x, y)}^{H(x, y)} f(x, y, z) \dd z \dd y \dd x ,
    \]

    and in the same way for the other five orders.

    *Finding limits.* (1) The inner variable runs between two surfaces (bottom and top, back and front, left and right). (2) The shadow of \(D\) on the coordinate plane of the two remaining variables is a plane region; describe it as in a double integral.

    *Changing the order.* Write \(D\) as a list of inequalities, drop any inequality that the others already imply, then solve for the new inner variable and find the new shadow. The integrand \(f(x, y, z)\) never changes.

    *When to use:* Exercises 1(c), 24–31, 33, 34, 38, 40, 43, 58, 60.

!!! abstract "Cylindrical and spherical coordinates (Theorems 16.6, 16.7)"
    *Cylindrical.* \(x = r\cos\theta\), \(y = r\sin\theta\), \(z = z\) and

    \[
    dV = r \dd z \dd r \dd \theta .
    \]

    *Spherical.* \(\rho \ge 0\) is the distance to the origin, \(\varphi \in [0, \pi]\) the angle from the positive \(z\)-axis, \(\theta\) the polar angle:

    \[
    x = \rho\sin\varphi\cos\theta,\quad y = \rho\sin\varphi\sin\theta,\quad z = \rho\cos\varphi,\quad x^2 + y^2 + z^2 = \rho^2,
    \]

    \[
    dV = \rho^2 \sin\varphi \dd \rho \dd \varphi \dd \theta .
    \]

    *Standard surfaces.* \(\varphi = \frac\pi2\): the \(xy\)-plane. \(\varphi = \varphi_0\): a cone around the \(z\)-axis; the cone \(z = \sqrt{x^2 + y^2}\) is \(\varphi = \frac\pi4\). \(\rho = 2a\cos\varphi\): the sphere of radius \(a\) centered at \((0, 0, a)\). \(\rho = c\sec\varphi\): the plane \(z = c\).

    *Choosing a system.* Cylindrical when the solid or the integrand has \(x^2 + y^2\) (cylinders, paraboloids, cones written as \(z = \ldots\)); spherical when it has \(x^2 + y^2 + z^2\) and cones through the origin.

    *When to use:* Exercises 1(b), 22, 23, 35, 36, 42, 44–52, 57, 59, 61, 64–66.

!!! abstract "Mass, moments and center of mass"
    *Plate* with density \(\rho(x, y)\) on \(R\): \(m = \iint_R \rho \dd A\), \(M_y = \iint_R x\rho \dd A\), \(M_x = \iint_R y\rho \dd A\) and

    \[
    \bar x = \frac{M_y}{m}, \qquad \bar y = \frac{M_x}{m} .
    \]

    *Solid* with density \(\rho(x, y, z)\) on \(D\): \(m = \iiint_D \rho \dd V\), \(M_{yz} = \iiint_D x\rho \dd V\), \(M_{xz} = \iiint_D y\rho \dd V\), \(M_{xy} = \iiint_D z\rho \dd V\), and \(\bar x = M_{yz}/m\), \(\bar y = M_{xz}/m\), \(\bar z = M_{xy}/m\).

    *Constant density.* The density cancels, so the center of mass is the centroid: \(m\) is replaced by the area or the volume.

    *Symmetry.* If the region and the density are unchanged by \(x \to -x\), then \(M_y = 0\) (or \(M_{yz} = 0\)) and \(\bar x = 0\); in general, the center of mass lies on every line or plane of symmetry of the region and the density.

    *When to use:* Exercises 53–64.

!!! note "Change of variables (Theorems 16.8, 16.9)"
    *Jacobian.* For \(T: x = g(u, v),\ y = h(u, v)\),

    \[
    J(u, v) = \frac{\partial(x, y)}{\partial(u, v)} = \begin{vmatrix} x_u & x_v \\ y_u & y_v \end{vmatrix} = x_u y_v - x_v y_u ,
    \]

    and in three variables the \(3 \times 3\) determinant of the partial derivatives of \(x, y, z\) with respect to \(u, v, w\).

    *Theorem 16.8.* If \(T\) is one-to-one on the interior of \(S\), maps \(S\) onto \(R\), has continuous first partial derivatives and \(J(u, v) \ne 0\) on the interior of \(S\), and \(f\) is continuous on \(R\), then

    \[
    \iint_R f(x, y) \dd A = \iint_S f\bigl(g(u, v), h(u, v)\bigr)\, \norm{J(u, v)} \dd A .
    \]

    Theorem 16.9 is the same with three variables and \(dV\).

    *Inverse Jacobian.* If the new variables are given as \(u = u(x, y)\), \(v = v(x, y)\), then

    \[
    \frac{\partial(x, y)}{\partial(u, v)} = \frac{1}{\partial(u, v)/\partial(x, y)} ,
    \]

    so the Jacobian can be found without solving for \(x\) and \(y\).

    *Finding the new region.* Either solve for \(u, v\) in terms of \(x, y\) and rewrite each boundary of \(R\), or send each side of \(S\) through \(T\). A linear \(T\) (all entries of the matrix constant) with nonzero determinant sends lines to lines, so a polygon goes to a polygon with the same number of corners.

    *When to use:* Exercises 1(d), 67–82.

!!! abstract "Symmetry and integrals used in this review"
    *Odd and even functions.* \(\int_{-a}^a g(x) \dd x = 0\) when \(g\) is odd (\(g(-x) = -g(x)\)), and \(= 2\int_0^a g(x) \dd x\) when \(g\) is even.

    *Power reduction.* \(\cos^2\theta = \frac{1 + \cos 2\theta}{2}\), \(\sin^2\theta = \frac{1 - \cos 2\theta}{2}\), so

    \[
    \int_0^{\pi} \sin^2\theta \dd \theta = \frac\pi2, \qquad \int_0^{\pi} \sin^4\theta \dd \theta = \frac{3\pi}{8}, \qquad \int_0^{\pi/2} \cos^4 t \dd t = \frac{3\pi}{16} .
    \]

    (The last two follow from \(\sin^4\theta = \frac{3 - 4\cos 2\theta + \cos 4\theta}{8}\), which is shown where it is used.)

    *Area under a quarter circle.* With \(x = \sin t\), \(dx = \cos t \dd t\):

    \[
    \int \sqrt{1 - x^2} \dd x = \frac12\left(x\sqrt{1 - x^2} + \sin^{-1} x\right) + C .
    \]

    *When to use:* Exercises 9, 13, 19–21, 27, 30, 53, 55, 56, and wherever a symmetric region appears.

## Solutions

### Exercise 1

**Task.** Decide whether each statement is true or false and give a reason or a counterexample. (a) For integrable \(g\) and constants \(a, b, c, d\): \(\int_c^d \int_a^b g(x, y) \dd x \dd y = \left(\int_a^b g(x, y) \dd x\right)\left(\int_c^d g(x, y) \dd y\right)\). (b) The spherical equation \(\varphi = \pi/2\), the cylindrical equation \(z = 0\) and the rectangular equation \(z = 0\) describe the same set of points. (c) Changing the order of integration in \(\iiint_D f(x, y, z) \dd x \dd y \dd z\) from \(dx\,dy\,dz\) to \(dy\,dz\,dx\) also requires changing the integrand from \(f(x, y, z)\) to \(f(y, z, x)\). (d) The transformation \(T: x = v,\ y = -u\) maps a square in the \(uv\)-plane to a triangle in the \(xy\)-plane.

??? success "Solution"
    **(a) False.** The left side is one number. On the right, \(\int_a^b g(x, y) \dd x\) still depends on \(y\) and \(\int_c^d g(x, y) \dd y\) still depends on \(x\), so the product is in general a function of \(x\) and \(y\), not a number.

    *Counterexample.* Take \(g(x, y) = x + y\) and \(a = c = 0\), \(b = d = 1\).

    Left side: the inner integral is \(\int_0^1 (x + y) \dd x = \left[\frac{x^2}{2} + xy\right]_0^1 = \frac12 + y\), and then

    \[
    \int_0^1 \left(\frac12 + y\right) \dd y = \left[\frac y2 + \frac{y^2}{2}\right]_0^1 = \frac12 + \frac12 = 1 .
    \]

    Right side: \(\int_0^1 (x + y) \dd x = \frac12 + y\) and \(\int_0^1 (x + y) \dd y = \left[xy + \frac{y^2}{2}\right]_0^1 = x + \frac12\), so the right side is \(\left(\frac12 + y\right)\left(x + \frac12\right)\). At \(x = y = 0\) it equals \(\frac14 \ne 1\), and at other points it takes other values. So the two sides are not equal.

    (The statement becomes true when \(g(x, y) = g_1(x)\, g_2(y)\) and the factors are written \(\int_a^b g_1(x) \dd x\) and \(\int_c^d g_2(y) \dd y\): see the box "Double integrals and Fubini's Theorem".)

    **(b) True.**

    - Spherical: \(z = \rho\cos\varphi\), so \(\varphi = \frac\pi2\) gives \(z = \rho\cos\frac\pi2 = 0\) for every \(\rho \ge 0\) and every \(\theta\). Conversely every point with \(z = 0\) other than the origin has \(\cos\varphi = z/\rho = 0\), so \(\varphi = \frac\pi2\); the origin is the point \(\rho = 0\), which belongs to \(\varphi = \frac\pi2\) as well. So \(\varphi = \frac\pi2\) is the whole \(xy\)-plane.
    - Cylindrical: the coordinate \(z\) is the same as the rectangular \(z\), and \(r \ge 0\), \(\theta\) are free, so \(z = 0\) is the whole \(xy\)-plane.
    - Rectangular: \(z = 0\) is the \(xy\)-plane.

    All three describe the \(xy\)-plane.

    **(c) False.** Changing the order of integration changes only the limits, because the integral is still the integral of the same function over the same solid \(D\) (Theorem 16.5 gives the same value \(\iiint_D f \dd V\) for every order). The integrand stays \(f(x, y, z)\).

    *Counterexample.* Let \(D = [0, 1] \times [0, 2] \times [0, 3]\) (\(0 \le x \le 1\), \(0 \le y \le 2\), \(0 \le z \le 3\)) and \(f(x, y, z) = x\). Then

    \[
    \iiint_D x \dd V = \int_0^1 x \dd x \cdot \int_0^2 \dd y \cdot \int_0^3 \dd z = \frac12 \cdot 2 \cdot 3 = 3 .
    \]

    Replacing the integrand by \(f(y, z, x) = y\) gives

    \[
    \iiint_D y \dd V = \int_0^1 \dd x \cdot \int_0^2 y \dd y \cdot \int_0^3 \dd z = 1 \cdot 2 \cdot 3 = 6 \ne 3 .
    \]

    So the change of integrand would give a wrong answer.

    **(d) False.** \(T\) is linear: \((x, y) = (v, -u)\). Its Jacobian is

    \[
    J(u, v) = \begin{vmatrix} x_u & x_v \\ y_u & y_v \end{vmatrix} = \begin{vmatrix} 0 & 1 \\ -1 & 0 \end{vmatrix} = 0 \cdot 0 - 1 \cdot (-1) = 1 \ne 0 ,
    \]

    so \(T\) is one-to-one and sends segments to segments and distinct corners to distinct corners. The square with corners \((0, 0)\), \((1, 0)\), \((1, 1)\), \((0, 1)\) goes to

    \[
    T(0, 0) = (0, 0),\quad T(1, 0) = (0, -1),\quad T(1, 1) = (1, -1),\quad T(0, 1) = (1, 0),
    \]

    which are the corners of a square of side 1 (the unit square turned by \(90^\circ\) clockwise). In general, \(x^2 + y^2 = v^2 + u^2\), so \(T\) keeps all distances: it is a rotation, and the image of any square is a square, never a triangle.

### Exercise 2

**Task.** Evaluate \(\int_1^2 \int_1^4 \frac{xy}{(x^2 + y^2)^2} \dd x \dd y\) as written.

??? success "Solution"
    **Fubini.** The integrand is continuous on the rectangle \(1 \le x \le 4\), \(1 \le y \le 2\) (the denominator is at least \(2^2 = 4\)), so the iterated integral equals the double integral and can be done in the given order: first \(x\), then \(y\).

    **Inner integral** (\(y\) constant). Substitute \(w = x^2 + y^2\), \(dw = 2x \dd x\), so \(x \dd x = \frac12 dw\); \(x = 1 \Rightarrow w = 1 + y^2\), \(x = 4 \Rightarrow w = 16 + y^2\):

    \[
    \int_1^4 \frac{xy}{(x^2 + y^2)^2} \dd x = \frac y2 \int_{1 + y^2}^{16 + y^2} w^{-2} \dd w = \frac y2\left[-\frac1w\right]_{1 + y^2}^{16 + y^2} = \frac y2\left(\frac{1}{1 + y^2} - \frac{1}{16 + y^2}\right) .
    \]

    **Outer integral.** Split into two integrals. For each, substitute \(q = 1 + y^2\) (or \(q = 16 + y^2\)), \(dq = 2y \dd y\):

    \[
    \int_1^2 \frac{y}{2(1 + y^2)} \dd y = \frac14\int_2^5 \frac{dq}{q} = \frac14(\ln 5 - \ln 2), \qquad
    \int_1^2 \frac{y}{2(16 + y^2)} \dd y = \frac14\int_{17}^{20} \frac{dq}{q} = \frac14(\ln 20 - \ln 17) .
    \]

    Subtract:

    \[
    \frac14\left(\ln 5 - \ln 2 - \ln 20 + \ln 17\right) = \frac14\ln\frac{5 \cdot 17}{2 \cdot 20} = \frac14\ln\frac{85}{40} = \frac14\ln\frac{17}{8} .
    \]

    \[
    \boxed{\int_1^2 \int_1^4 \frac{xy}{(x^2 + y^2)^2} \dd x \dd y = \frac14\ln\frac{17}{8} \approx 0.1884}
    \]

### Exercise 3

**Task.** Evaluate \(\int_1^3 \int_1^{e^x} \frac{x}{y} \dd y \dd x\) as written.

??? success "Solution"
    **Region.** \(1 \le x \le 3\) and \(1 \le y \le e^x\); since \(e^x \ge e > 1\) the inner interval is not empty. The integrand \(x/y\) is continuous there (\(y \ge 1\)), so Theorem 16.2 applies in the given order.

    **Inner integral** (\(x\) constant):

    \[
    \int_1^{e^x} \frac{x}{y} \dd y = x\bigl[\ln y\bigr]_1^{e^x} = x\left(\ln e^x - \ln 1\right) = x(x - 0) = x^2 .
    \]

    **Outer integral:**

    \[
    \int_1^3 x^2 \dd x = \left[\frac{x^3}{3}\right]_1^3 = \frac{27}{3} - \frac13 = \frac{26}{3} .
    \]

    \[
    \boxed{\int_1^3 \int_1^{e^x} \frac{x}{y} \dd y \dd x = \frac{26}{3}}
    \]

### Exercise 4

**Task.** Evaluate \(\int_1^2 \int_0^{\ln x} x^3 e^y \dd y \dd x\) as written.

??? success "Solution"
    **Region.** \(1 \le x \le 2\), \(0 \le y \le \ln x\) (\(\ln x \ge 0\) for \(x \ge 1\)). The integrand is continuous, so Theorem 16.2 applies in the given order.

    **Inner integral** (\(x\) constant, so \(x^3\) is a constant factor):

    \[
    \int_0^{\ln x} x^3 e^y \dd y = x^3\bigl[e^y\bigr]_0^{\ln x} = x^3\left(e^{\ln x} - e^0\right) = x^3(x - 1) = x^4 - x^3 .
    \]

    **Outer integral:**

    \[
    \int_1^2 (x^4 - x^3) \dd x = \left[\frac{x^5}{5} - \frac{x^4}{4}\right]_1^2 = \left(\frac{32}{5} - 4\right) - \left(\frac15 - \frac14\right) = \frac{12}{5} + \frac{1}{20} = \frac{48}{20} + \frac{1}{20} = \frac{49}{20} .
    \]

    \[
    \boxed{\int_1^2 \int_0^{\ln x} x^3 e^y \dd y \dd x = \frac{49}{20}}
    \]

### Exercise 5

**Task.** Assuming \(f\) is integrable, change the order of integration in \(\int_{-1}^1 \int_{x^2}^1 f(x, y) \dd y \dd x\).

??? success "Solution"
    **Region.** The limits say \(-1 \le x \le 1\) and \(x^2 \le y \le 1\): the region between the parabola \(y = x^2\) (bottom) and the line \(y = 1\) (top). They meet where \(x^2 = 1\), at \((-1, 1)\) and \((1, 1)\); the lowest point is \((0, 0)\).

    **Rewrite for the other order.** The values of \(y\) in the region run from \(0\) to \(1\). For a fixed \(y\) in \([0, 1]\), the inequality \(x^2 \le y\) means \(-\sqrt y \le x \le \sqrt y\) (left half and right half of the parabola). The other inequalities \(y \le 1\) and \(-1 \le x \le 1\) hold automatically for these points, since \(\norm{x} \le \sqrt y \le 1\).

    \[
    \boxed{\int_{-1}^1 \int_{x^2}^1 f(x, y) \dd y \dd x = \int_0^1 \int_{-\sqrt y}^{\sqrt y} f(x, y) \dd x \dd y}
    \]

    *Check* with \(f = 1\) (the area): \(\int_{-1}^1 (1 - x^2) \dd x = 2 - \frac23 = \frac43\) and \(\int_0^1 2\sqrt y \dd y = \frac43\).
    ![Region of Exercise 5: between the parabola y = x^2 (red) and the line y = 1 (red), with corners (-1, 1), (1, 1); a horizontal slice (green, dashed) runs from x = -sqrt(y) to x = sqrt(y).](../figures/16-review-ex05.svg){ .figure }

### Exercise 6

**Task.** Assuming \(f\) is integrable, change the order of integration in \(\int_0^2 \int_{y - 1}^1 f(x, y) \dd x \dd y\).

??? success "Solution"
    **Region.** \(0 \le y \le 2\) and \(y - 1 \le x \le 1\). The left boundary is the line \(x = y - 1\), that is \(y = x + 1\); the right boundary is \(x = 1\); the bottom is \(y = 0\). Corners: \(y = 0\) on the line gives \((-1, 0)\); \(y = 0\), \(x = 1\) gives \((1, 0)\); the line meets \(x = 1\) at \(y = 2\), giving \((1, 2)\). The region is the triangle with these three corners.

    **Rewrite for the other order.** In the triangle \(x\) runs from \(-1\) to \(1\). For fixed \(x\), the inequality \(y - 1 \le x\) gives \(y \le x + 1\), and \(y \ge 0\). The remaining inequality \(y \le 2\) is implied by \(y \le x + 1 \le 2\).

    \[
    \boxed{\int_0^2 \int_{y - 1}^1 f(x, y) \dd x \dd y = \int_{-1}^1 \int_0^{x + 1} f(x, y) \dd y \dd x}
    \]

    *Check* with \(f = 1\): \(\int_0^2 (1 - (y - 1)) \dd y = \int_0^2 (2 - y) \dd y = 2\) and \(\int_{-1}^1 (x + 1) \dd x = 0 + 2 = 2\).
    ![Region of Exercise 6: the triangle with corners (-1, 0), (1, 0), (1, 2), bounded by the line y = x + 1, the line x = 1 and the x-axis (red); a vertical slice (green, dashed) runs from y = 0 to y = x + 1.](../figures/16-review-ex06.svg){ .figure }

### Exercise 7

**Task.** Assuming \(f\) is integrable, change the order of integration in \(\int_0^1 \int_0^{\sqrt{1 - y^2}} f(x, y) \dd x \dd y\).

??? success "Solution"
    **Region.** \(0 \le y \le 1\) and \(0 \le x \le \sqrt{1 - y^2}\). The right boundary \(x = \sqrt{1 - y^2}\) means \(x^2 + y^2 = 1\) with \(x \ge 0\). So the region is the quarter of the unit disk in the first quadrant: \(x \ge 0\), \(y \ge 0\), \(x^2 + y^2 \le 1\).

    **Rewrite for the other order.** In this quarter disk \(0 \le x \le 1\), and for fixed \(x\) the inequality \(x^2 + y^2 \le 1\) with \(y \ge 0\) gives \(0 \le y \le \sqrt{1 - x^2}\).

    \[
    \boxed{\int_0^1 \int_0^{\sqrt{1 - y^2}} f(x, y) \dd x \dd y = \int_0^1 \int_0^{\sqrt{1 - x^2}} f(x, y) \dd y \dd x}
    \]

    *Check* with \(f = 1\): both sides equal the area \(\frac\pi4\) of a quarter of the unit disk.
    ![Region of Exercise 7: the quarter of the unit disk in the first quadrant, bounded by the circle x^2 + y^2 = 1 (red) and the two axes; a vertical slice (green, dashed) from y = 0 to y = sqrt(1 - x^2).](../figures/16-review-ex07.svg){ .figure }

### Exercise 8

**Task.** Use a double integral to find the area of the region bounded by the lines \(y = -x - 4\), \(y = x\) and \(y = 2x - 4\). Sketch the region.

??? success "Solution"
    **Corners.** Set the formulas equal two at a time.

    - \(y = x\) and \(y = 2x - 4\): \(x = 2x - 4\), so \(x = 4\) and the corner is \((4, 4)\).
    - \(y = x\) and \(y = -x - 4\): \(x = -x - 4\), so \(x = -2\) and the corner is \((-2, -2)\).
    - \(y = -x - 4\) and \(y = 2x - 4\): \(-x - 4 = 2x - 4\), so \(x = 0\) and the corner is \((0, -4)\).

    The region is the triangle with these corners (see the figure).

    **Top and bottom.** For \(-2 \le x \le 4\) the top is \(y = x\). (Test at \(x = 0\): \(y = x\) gives \(0\), the other two lines give \(-4\).) The bottom changes at the corner \((0, -4)\): it is \(y = -x - 4\) for \(-2 \le x \le 0\) and \(y = 2x - 4\) for \(0 \le x \le 4\). So the region is split at \(x = 0\).

    **Area.**

    \[
    A = \iint_R 1 \dd A = \int_{-2}^0 \int_{-x - 4}^{x} \dd y \dd x + \int_0^4 \int_{2x - 4}^{x} \dd y \dd x .
    \]

    Inner integrals: \(\int_{-x - 4}^{x} \dd y = x - (-x - 4) = 2x + 4\) and \(\int_{2x - 4}^{x} \dd y = x - (2x - 4) = 4 - x\). Outer integrals:

    \[
    \int_{-2}^0 (2x + 4) \dd x = \bigl[x^2 + 4x\bigr]_{-2}^0 = 0 - (4 - 8) = 4, \qquad
    \int_0^4 (4 - x) \dd x = \left[4x - \frac{x^2}{2}\right]_0^4 = 16 - 8 = 8 .
    \]

    \[
    \boxed{A = 4 + 8 = 12}
    \]

    *Check* with the area of a triangle from its corners \((x_1, y_1) = (-2, -2)\), \((x_2, y_2) = (4, 4)\), \((x_3, y_3) = (0, -4)\):

    \[
    \frac12\norm{(x_2 - x_1)(y_3 - y_1) - (x_3 - x_1)(y_2 - y_1)} = \frac12\norm{6 \cdot (-2) - 2 \cdot 6} = \frac12 \cdot 24 = 12 .
    \]
    ![Region of Exercise 8: the triangle with corners (-2, -2), (4, 4) and (0, -4); its sides lie on y = x, y = 2x - 4 and y = -x - 4 (red). The dashed line x = 0 shows where the bottom boundary changes.](../figures/16-review-ex08.svg){ .figure }

### Exercise 9

**Task.** Use a double integral to find the area of the region bounded by \(y = \norm{x}\) and \(y = 20 - x^2\). Sketch the region.

??? success "Solution"
    **Corners.** For \(x \ge 0\), \(\norm{x} = x\) and \(x = 20 - x^2\) gives \(x^2 + x - 20 = 0\), \((x + 5)(x - 4) = 0\), so \(x = 4\) (the root \(x = -5\) is not \(\ge 0\)). For \(x \le 0\), \(\norm{x} = -x\) and \(-x = 20 - x^2\) gives \(x^2 - x - 20 = 0\), \((x - 5)(x + 4) = 0\), so \(x = -4\). The curves meet at \((-4, 4)\) and \((4, 4)\).

    **Top and bottom.** At the test point \(x = 0\): \(20 - 0 = 20 > 0 = \norm{0}\), so the parabola is on top for \(-4 \le x \le 4\).

    **Symmetry.** Both \(\norm{x}\) and \(20 - x^2\) are even functions of \(x\), so the region is symmetric about the \(y\)-axis and its area is twice the area of the right half, where \(\norm{x} = x\).

    **Area.**

    \[
    A = 2\int_0^4 \int_x^{20 - x^2} \dd y \dd x = 2\int_0^4 (20 - x^2 - x) \dd x = 2\left[20x - \frac{x^3}{3} - \frac{x^2}{2}\right]_0^4 = 2\left(80 - \frac{64}{3} - 8\right) .
    \]

    Inside the parentheses: \(72 - \frac{64}{3} = \frac{216 - 64}{3} = \frac{152}{3}\). So

    \[
    \boxed{A = \frac{304}{3} \approx 101.33}
    \]
    ![Region of Exercise 9: between the V-shaped graph y = |x| (bottom, red) and the parabola y = 20 - x^2 (top, red), with corners (-4, 4) and (4, 4).](../figures/16-review-ex09.svg){ .figure }

### Exercise 10

**Task.** Use a double integral to find the area of the region between the curves \(y = x^2\) and \(y = 1 + x - x^2\). Sketch the region.

??? success "Solution"
    **Corners.** \(x^2 = 1 + x - x^2\) gives \(2x^2 - x - 1 = 0\), \((2x + 1)(x - 1) = 0\), so \(x = -\frac12\) or \(x = 1\). The meeting points are \(\left(-\frac12, \frac14\right)\) and \((1, 1)\).

    **Top and bottom.** At the test point \(x = 0\): \(1 + 0 - 0 = 1 > 0 = 0^2\), so \(y = 1 + x - x^2\) is on top for \(-\frac12 \le x \le 1\).

    **Area.**

    \[
    A = \int_{-1/2}^1 \int_{x^2}^{1 + x - x^2} \dd y \dd x = \int_{-1/2}^1 (1 + x - 2x^2) \dd x = \left[x + \frac{x^2}{2} - \frac{2x^3}{3}\right]_{-1/2}^1 .
    \]

    At \(x = 1\): \(1 + \frac12 - \frac23 = \frac56\). At \(x = -\frac12\): \(-\frac12 + \frac18 + \frac{2}{24} = -\frac{12}{24} + \frac{3}{24} + \frac{2}{24} = -\frac{7}{24}\). So

    \[
    \boxed{A = \frac56 + \frac{7}{24} = \frac{20}{24} + \frac{7}{24} = \frac{27}{24} = \frac98}
    \]
    ![Region of Exercise 10: between the parabola y = x^2 (bottom, red) and the parabola y = 1 + x - x^2 (top, red), meeting at (-1/2, 1/4) and (1, 1).](../figures/16-review-ex10.svg){ .figure }

### Exercise 11

**Task.** Evaluate \(\iint_R \frac{2y}{\sqrt{x^4 + 1}} \dd A\), where \(R\) is the region bounded by \(x = 1\), \(x = 2\), \(y = x^{3/2}\) and \(y = 0\).

??? success "Solution"
    **Order.** \(R = \{1 \le x \le 2,\ 0 \le y \le x^{3/2}\}\) (the curve \(y = x^{3/2}\) is above \(y = 0\) for \(x \ge 1\)). The factor \(\frac{1}{\sqrt{x^4 + 1}}\) has no elementary antiderivative in \(x\), so integrate in \(y\) first; then the \(x\)-integral will contain a factor \(x^3\) that makes a substitution work. The integrand is continuous on \(R\), so Theorem 16.2 applies.

    **Inner integral** (\(x\) constant):

    \[
    \int_0^{x^{3/2}} \frac{2y}{\sqrt{x^4 + 1}} \dd y = \frac{1}{\sqrt{x^4 + 1}}\bigl[y^2\bigr]_0^{x^{3/2}} = \frac{x^3}{\sqrt{x^4 + 1}} .
    \]

    **Outer integral.** Substitute \(w = x^4 + 1\), \(dw = 4x^3 \dd x\); \(x = 1 \Rightarrow w = 2\), \(x = 2 \Rightarrow w = 17\):

    \[
    \int_1^2 \frac{x^3}{\sqrt{x^4 + 1}} \dd x = \frac14\int_2^{17} w^{-1/2} \dd w = \frac14\bigl[2w^{1/2}\bigr]_2^{17} = \frac12\left(\sqrt{17} - \sqrt2\right) .
    \]

    \[
    \boxed{\iint_R \frac{2y}{\sqrt{x^4 + 1}} \dd A = \frac{\sqrt{17} - \sqrt2}{2} \approx 1.3544}
    \]

### Exercise 12

**Task.** Evaluate \(\iint_R x^{-1/2} e^y \dd A\), where \(R\) is the region bounded by \(x = 1\), \(x = 4\), \(y = \sqrt x\) and \(y = 0\).

??? success "Solution"
    **Order.** \(R = \{1 \le x \le 4,\ 0 \le y \le \sqrt x\}\). Integrating in \(y\) first gives \(e^{\sqrt x}\), and the factor \(x^{-1/2}\) is exactly what the substitution \(w = \sqrt x\) needs. The integrand is continuous on \(R\) (\(x \ge 1\)).

    **Inner integral** (\(x\) constant):

    \[
    \int_0^{\sqrt x} x^{-1/2} e^y \dd y = x^{-1/2}\bigl[e^y\bigr]_0^{\sqrt x} = x^{-1/2}\left(e^{\sqrt x} - 1\right) = \frac{e^{\sqrt x}}{\sqrt x} - \frac{1}{\sqrt x} .
    \]

    **Outer integral.** For the first term substitute \(w = \sqrt x\), \(dw = \frac{1}{2\sqrt x} \dd x\), so \(\frac{dx}{\sqrt x} = 2 \dd w\); \(x = 1 \Rightarrow w = 1\), \(x = 4 \Rightarrow w = 2\):

    \[
    \int_1^4 \frac{e^{\sqrt x}}{\sqrt x} \dd x = \int_1^2 2e^w \dd w = 2e^2 - 2e, \qquad \int_1^4 x^{-1/2} \dd x = \bigl[2\sqrt x\bigr]_1^4 = 4 - 2 = 2 .
    \]

    \[
    \boxed{\iint_R x^{-1/2} e^y \dd A = 2e^2 - 2e - 2 \approx 7.3415}
    \]

### Exercise 13

**Task.** Evaluate \(\iint_R (x + y) \dd A\), where \(R\) is the disk bounded by the circle \(r = 4\sin\theta\).

??? success "Solution"
    **Region.** \(r = 4\sin\theta\) is the circle of radius 2 centered at \((0, 2)\): multiply by \(r\) to get \(x^2 + y^2 = 4y\), that is \(x^2 + (y - 2)^2 = 4\). It is traced once for \(0 \le \theta \le \pi\) (where \(\sin\theta \ge 0\)), so

    \[
    R = \{(r, \theta): 0 \le \theta \le \pi,\ 0 \le r \le 4\sin\theta\} .
    \]

    **Convert.** \(x + y = r\cos\theta + r\sin\theta\) and \(dA = r \dd r \dd \theta\). By Theorem 16.4 (the integrand is continuous):

    \[
    \iint_R (x + y) \dd A = \int_0^\pi \int_0^{4\sin\theta} (\cos\theta + \sin\theta)\, r^2 \dd r \dd \theta .
    \]

    **Inner integral** (\(\theta\) constant):

    \[
    \int_0^{4\sin\theta} r^2 \dd r = \frac{(4\sin\theta)^3}{3} = \frac{64}{3}\sin^3\theta ,
    \]

    so the integral is \(\frac{64}{3}\int_0^\pi (\cos\theta\sin^3\theta + \sin^4\theta) \dd \theta\).

    **Outer integral.** First term: with \(w = \sin\theta\), \(dw = \cos\theta \dd \theta\), \(\theta = 0 \Rightarrow w = 0\) and \(\theta = \pi \Rightarrow w = 0\), so \(\int_0^\pi \cos\theta\sin^3\theta \dd \theta = \int_0^0 w^3 \dd w = 0\). Second term: by power reduction twice,

    \[
    \sin^4\theta = \left(\frac{1 - \cos 2\theta}{2}\right)^2 = \frac{1 - 2\cos 2\theta + \cos^2 2\theta}{4} = \frac{1 - 2\cos 2\theta}{4} + \frac{1 + \cos 4\theta}{8} = \frac{3 - 4\cos 2\theta + \cos 4\theta}{8} ,
    \]

    and \(\int_0^\pi \cos 2\theta \dd \theta = \left[\frac{\sin 2\theta}{2}\right]_0^\pi = 0\), \(\int_0^\pi \cos 4\theta \dd \theta = \left[\frac{\sin 4\theta}{4}\right]_0^\pi = 0\), so \(\int_0^\pi \sin^4\theta \dd \theta = \frac{3\pi}{8}\). Together:

    \[
    \frac{64}{3}\left(0 + \frac{3\pi}{8}\right) = 8\pi .
    \]

    \[
    \boxed{\iint_R (x + y) \dd A = 8\pi \approx 25.13}
    \]

    *Check by symmetry.* The disk is symmetric about the \(y\)-axis and \(x\) is odd in \(x\), so \(\iint_R x \dd A = 0\). The centroid of the disk is its center \((0, 2)\), so \(\iint_R y \dd A = 2 \cdot \text{area} = 2 \cdot 4\pi = 8\pi\).
    ![Region of Exercise 13: the disk bounded by the circle r = 4 sin(theta) (red), centered at (0, 2) with radius 2; a sample ray (green) from the origin to the circle.](../figures/16-review-ex13.svg){ .figure }

### Exercise 14

**Task.** Evaluate \(\iint_R (x^2 + y^2) \dd A\), where \(R = \{(x, y): 0 \le x \le 2,\ 0 \le y \le x\}\).

??? success "Solution"
    **Order.** \(R\) is the triangle with corners \((0, 0)\), \((2, 0)\), \((2, 2)\), already written with \(y\) between functions of \(x\). The integrand is a polynomial, so Theorem 16.2 applies in the order \(dy \dd x\).

    **Inner integral** (\(x\) constant):

    \[
    \int_0^x (x^2 + y^2) \dd y = \left[x^2 y + \frac{y^3}{3}\right]_0^x = x^3 + \frac{x^3}{3} = \frac{4x^3}{3} .
    \]

    **Outer integral:**

    \[
    \int_0^2 \frac{4x^3}{3} \dd x = \frac13\bigl[x^4\bigr]_0^2 = \frac{16}{3} .
    \]

    \[
    \boxed{\iint_R (x^2 + y^2) \dd A = \frac{16}{3}}
    \]

    *Check in polar coordinates.* The triangle is \(0 \le \theta \le \frac\pi4\), \(0 \le r \le 2\sec\theta\) (the side \(x = 2\) is \(r = 2\sec\theta\)). Then \(\int_0^{\pi/4} \int_0^{2\sec\theta} r^3 \dd r \dd \theta = \int_0^{\pi/4} 4\sec^4\theta \dd \theta\). With \(w = \tan\theta\), \(dw = \sec^2\theta \dd \theta\) and \(\sec^2\theta = 1 + w^2\): \(4\int_0^1 (1 + w^2) \dd w = 4\left(1 + \frac13\right) = \frac{16}{3}\).

### Exercise 15

**Task.** Evaluate \(\int_0^1 \int_{y^{1/3}}^1 x^{10}\cos(\pi x^4 y) \dd x \dd y\).

??? success "Solution"
    **Choose the order.** In the given order the inner integral \(\int x^{10}\cos(\pi x^4 y) \dd x\) has no elementary antiderivative. In the other order the inner variable is \(y\), and \(\cos(\pi x^4 y)\) is easy to integrate in \(y\).

    **Region.** \(0 \le y \le 1\) and \(y^{1/3} \le x \le 1\). The curve \(x = y^{1/3}\) is \(y = x^3\). For \(0 \le x \le 1\), the condition \(y^{1/3} \le x\) is \(y \le x^3\), and \(y \ge 0\). So \(R = \{0 \le x \le 1,\ 0 \le y \le x^3\}\), the region under \(y = x^3\).

    \[
    \int_0^1 \int_{y^{1/3}}^1 x^{10}\cos(\pi x^4 y) \dd x \dd y = \int_0^1 \int_0^{x^3} x^{10}\cos(\pi x^4 y) \dd y \dd x .
    \]

    **Inner integral** (\(x\) constant, \(x > 0\)):

    \[
    \int_0^{x^3} x^{10}\cos(\pi x^4 y) \dd y = x^{10}\left[\frac{\sin(\pi x^4 y)}{\pi x^4}\right]_0^{x^3} = \frac{x^6}{\pi}\bigl(\sin(\pi x^7) - 0\bigr) = \frac{x^6\sin(\pi x^7)}{\pi} .
    \]

    At \(x = 0\) the inner integral is \(\int_0^0 \ldots = 0\), and the formula also gives \(0\).

    **Outer integral.** Substitute \(w = \pi x^7\), \(dw = 7\pi x^6 \dd x\); \(x = 0 \Rightarrow w = 0\), \(x = 1 \Rightarrow w = \pi\):

    \[
    \int_0^1 \frac{x^6\sin(\pi x^7)}{\pi} \dd x = \frac{1}{\pi}\cdot\frac{1}{7\pi}\int_0^\pi \sin w \dd w = \frac{1}{7\pi^2}\bigl[-\cos w\bigr]_0^\pi = \frac{1}{7\pi^2}(1 + 1) = \frac{2}{7\pi^2} .
    \]

    \[
    \boxed{\int_0^1 \int_{y^{1/3}}^1 x^{10}\cos(\pi x^4 y) \dd x \dd y = \frac{2}{7\pi^2} \approx 0.02895}
    \]
    ![Region of Exercise 15: under the curve y = x^3 (red) for 0 <= x <= 1, above the x-axis; given order: horizontal slices from x = y^(1/3) to x = 1; new order: vertical slices (green, dashed) from y = 0 to y = x^3.](../figures/16-review-ex15.svg){ .figure }

### Exercise 16

**Task.** Evaluate \(\int_0^2 \int_{y^2}^4 x^8 y\sqrt{1 + x^4 y^2} \dd x \dd y\).

??? success "Solution"
    **Choose the order.** In \(x\) the integrand has no elementary antiderivative. In \(y\) the factor \(y\) next to \(\sqrt{1 + x^4 y^2}\) allows the substitution \(w = 1 + x^4 y^2\). So reverse the order.

    **Region.** \(0 \le y \le 2\) and \(y^2 \le x \le 4\). The curve \(x = y^2\) with \(y \ge 0\) is \(y = \sqrt x\). For \(0 \le x \le 4\), the condition \(y^2 \le x\) with \(y \ge 0\) is \(0 \le y \le \sqrt x\); and \(y \le 2\) follows from \(\sqrt x \le 2\). So \(R = \{0 \le x \le 4,\ 0 \le y \le \sqrt x\}\):

    \[
    \int_0^2 \int_{y^2}^4 x^8 y\sqrt{1 + x^4 y^2} \dd x \dd y = \int_0^4 \int_0^{\sqrt x} x^8 y\sqrt{1 + x^4 y^2} \dd y \dd x .
    \]

    **Inner integral** (\(x > 0\) constant). Substitute \(w = 1 + x^4 y^2\), \(dw = 2x^4 y \dd y\), so \(y \dd y = \frac{dw}{2x^4}\); \(y = 0 \Rightarrow w = 1\), \(y = \sqrt x \Rightarrow w = 1 + x^4 \cdot x = 1 + x^5\):

    \[
    \int_0^{\sqrt x} x^8 y\sqrt{1 + x^4 y^2} \dd y = \frac{x^8}{2x^4}\int_1^{1 + x^5} w^{1/2} \dd w = \frac{x^4}{2}\cdot\frac23\Bigl[w^{3/2}\Bigr]_1^{1 + x^5} = \frac{x^4}{3}\left((1 + x^5)^{3/2} - 1\right) .
    \]

    (At \(x = 0\) both sides are \(0\).)

    **Outer integral.** Split into two terms. First term: substitute \(q = 1 + x^5\), \(dq = 5x^4 \dd x\); \(x = 0 \Rightarrow q = 1\), \(x = 4 \Rightarrow q = 1 + 1024 = 1025\):

    \[
    \int_0^4 \frac{x^4}{3}(1 + x^5)^{3/2} \dd x = \frac{1}{15}\int_1^{1025} q^{3/2} \dd q = \frac{1}{15}\cdot\frac25\Bigl[q^{5/2}\Bigr]_1^{1025} = \frac{2}{75}\left(1025^{5/2} - 1\right) .
    \]

    Second term: \(\int_0^4 \frac{x^4}{3} \dd x = \frac{4^5}{15} = \frac{1024}{15} = \frac{5120}{75}\).

    **Simplify the number.** \(1025 = 25 \cdot 41\), so \(\sqrt{1025} = 5\sqrt{41}\) and \(1025^{5/2} = 1025^2\sqrt{1025} = 1050625 \cdot 5\sqrt{41} = 5253125\sqrt{41}\). Therefore

    \[
    \frac{2}{75}\left(5253125\sqrt{41} - 1\right) - \frac{5120}{75} = \frac{10506250\sqrt{41} - 2 - 5120}{75} = \frac{10506250\sqrt{41} - 5122}{75} .
    \]

    \[
    \boxed{\int_0^2 \int_{y^2}^4 x^8 y\sqrt{1 + x^4 y^2} \dd x \dd y = \frac{10506250\sqrt{41} - 5122}{75} = \frac{2}{75}\left(1025^{5/2} - 2561\right) \approx 896902.69}
    \]
    ![Region of Exercise 16: between the curve y = sqrt(x) (red, the same as x = y^2) and the x-axis for 0 <= x <= 4, with corner (4, 2); vertical slices (green, dashed) from y = 0 to y = sqrt(x).](../figures/16-review-ex16.svg){ .figure }

### Exercise 17

**Task.** Evaluate \(\iint_R 3x^2 y \dd A\), where \(R = \{(r, \theta): 0 \le r \le 1,\ 0 \le \theta \le \pi/2\}\) (polar coordinates).

??? success "Solution"
    **Region.** The quarter of the unit disk in the first quadrant, a polar rectangle.

    **Convert.** \(3x^2 y = 3(r\cos\theta)^2(r\sin\theta) = 3r^3\cos^2\theta\sin\theta\) and \(dA = r \dd r \dd \theta\). By Theorem 16.3 the integrand \(3r^4\cos^2\theta\sin\theta\) is a product of a function of \(r\) and a function of \(\theta\) over a rectangle in \((r, \theta)\), so the integral is a product:

    \[
    \iint_R 3x^2 y \dd A = \int_0^{\pi/2} \int_0^1 3r^4\cos^2\theta\sin\theta \dd r \dd \theta = 3\left(\int_0^1 r^4 \dd r\right)\left(\int_0^{\pi/2} \cos^2\theta\sin\theta \dd \theta\right) .
    \]

    **The two integrals.** \(\int_0^1 r^4 \dd r = \frac15\). For the second, \(w = \cos\theta\), \(dw = -\sin\theta \dd \theta\), \(\theta = 0 \Rightarrow w = 1\), \(\theta = \frac\pi2 \Rightarrow w = 0\):

    \[
    \int_0^{\pi/2} \cos^2\theta\sin\theta \dd \theta = \int_1^0 w^2(-\dd w) = \int_0^1 w^2 \dd w = \frac13 .
    \]

    \[
    \boxed{\iint_R 3x^2 y \dd A = 3 \cdot \frac15 \cdot \frac13 = \frac15}
    \]

### Exercise 18

**Task.** Evaluate \(\iint_R \frac{dA}{(1 + x^2 + y^2)^2}\), where \(R = \{(r, \theta): 1 \le r \le 4,\ 0 \le \theta \le \pi\}\).

??? success "Solution"
    **Region.** The upper half of the annulus between the circles of radius 1 and 4 (a polar rectangle).

    **Convert.** \(1 + x^2 + y^2 = 1 + r^2\) and \(dA = r \dd r \dd \theta\); the integrand is continuous. By Theorem 16.3:

    \[
    \iint_R \frac{dA}{(1 + x^2 + y^2)^2} = \int_0^\pi \int_1^4 \frac{r}{(1 + r^2)^2} \dd r \dd \theta .
    \]

    **Inner integral.** Substitute \(w = 1 + r^2\), \(dw = 2r \dd r\); \(r = 1 \Rightarrow w = 2\), \(r = 4 \Rightarrow w = 17\):

    \[
    \int_1^4 \frac{r}{(1 + r^2)^2} \dd r = \frac12\int_2^{17} w^{-2} \dd w = \frac12\left[-\frac1w\right]_2^{17} = \frac12\left(\frac12 - \frac{1}{17}\right) = \frac12\cdot\frac{15}{34} = \frac{15}{68} .
    \]

    **Outer integral.** \(\int_0^\pi \frac{15}{68} \dd \theta = \frac{15\pi}{68}\).

    \[
    \boxed{\iint_R \frac{dA}{(1 + x^2 + y^2)^2} = \frac{15\pi}{68} \approx 0.6930}
    \]

### Exercise 19

**Task.** Sketch the region bounded by all leaves of the rose \(r = 3\cos 2\theta\) and use a double integral to find its area.

??? success "Solution"
    **Region.** \(r = 3\cos 2\theta\) is a rose with four leaves. A point with a negative value \(r < 0\) at angle \(\theta\) is the point at distance \(\norm{r}\) in the direction \(\theta + \pi\). With this rule the leaves are:

    - \(-\frac\pi4 \le \theta \le \frac\pi4\) and \(\frac{3\pi}{4} \le \theta \le \frac{5\pi}{4}\): \(r \ge 0\); the leaves along the positive and the negative \(x\)-axis;
    - \(\frac\pi4 \le \theta \le \frac{3\pi}{4}\) and \(\frac{5\pi}{4} \le \theta \le \frac{7\pi}{4}\): \(r \le 0\); these points are drawn in the opposite direction and give the leaves along the negative and the positive \(y\)-axis.

    Since \(\cos 2(\theta + \pi) = \cos(2\theta + 2\pi) = \cos 2\theta\), a point drawn in direction \(\theta + \pi\) at distance \(\norm{3\cos 2\theta}\) is at distance \(\norm{3\cos 2(\theta + \pi)}\). So the whole rose, all four leaves, is the region

    \[
    R = \{(r, \theta): 0 \le \theta \le 2\pi,\ 0 \le r \le \norm{3\cos 2\theta}\} .
    \]

    **Area** (Theorem 16.4 with \(g = 0\), \(h = \norm{3\cos 2\theta}\), which is continuous):

    \[
    A = \int_0^{2\pi} \int_0^{\norm{3\cos 2\theta}} r \dd r \dd \theta = \int_0^{2\pi} \frac{9\cos^2 2\theta}{2} \dd \theta .
    \]

    Power reduction: \(\cos^2 2\theta = \frac{1 + \cos 4\theta}{2}\), and \(\int_0^{2\pi} \cos 4\theta \dd \theta = \left[\frac{\sin 4\theta}{4}\right]_0^{2\pi} = 0\), so

    \[
    \int_0^{2\pi} \cos^2 2\theta \dd \theta = \frac12 \cdot 2\pi = \pi, \qquad A = \frac92 \cdot \pi .
    \]

    \[
    \boxed{A = \frac{9\pi}{2} \approx 14.14}
    \]

    *Check with one leaf.* The leaf \(-\frac\pi4 \le \theta \le \frac\pi4\) has area \(\int_{-\pi/4}^{\pi/4} \frac{9\cos^2 2\theta}{2} \dd \theta = \frac92\left[\frac\theta2 + \frac{\sin 4\theta}{8}\right]_{-\pi/4}^{\pi/4} = \frac92 \cdot \frac\pi4 = \frac{9\pi}{8}\), and four equal leaves give \(4 \cdot \frac{9\pi}{8} = \frac{9\pi}{2}\).
    ![Region of Exercise 19: the four-leaf rose r = 3 cos(2 theta) (red) with its leaves along the x- and y-axes, each of length 3, shaded light blue; the dashed gray rays theta = pi/4 and theta = 3 pi/4 separate the leaves.](../figures/16-review-ex19.svg){ .figure }

### Exercise 20

**Task.** Sketch the region inside both of the circles \(r = 2\) and \(r = 4\cos\theta\) and use a double integral to find its area.

??? success "Solution"
    **The curves.** \(r = 2\) is the circle of radius 2 about the origin. \(r = 4\cos\theta\) is the circle of radius 2 centered at \((2, 0)\) (\(x^2 + y^2 = 4x\), that is \((x - 2)^2 + y^2 = 4\)), traced for \(-\frac\pi2 \le \theta \le \frac\pi2\).

    **Where they meet.** \(4\cos\theta = 2\) gives \(\cos\theta = \frac12\), \(\theta = \pm\frac\pi3\). (The origin is on \(r = 4\cos\theta\) but not on \(r = 2\), so it is not a meeting point.)

    **Which curve is inside.** The region lies in \(-\frac\pi2 \le \theta \le \frac\pi2\). For a ray at angle \(\theta\), the point must satisfy \(r \le 2\) and \(r \le 4\cos\theta\), so \(r \le \min(2, 4\cos\theta)\).

    - For \(\norm{\theta} \le \frac\pi3\): \(\cos\theta \ge \frac12\), so \(4\cos\theta \ge 2\) and the bound is \(r \le 2\). (Test \(\theta = 0\): \(4 > 2\).)
    - For \(\frac\pi3 \le \norm{\theta} \le \frac\pi2\): \(4\cos\theta \le 2\) and the bound is \(r \le 4\cos\theta\).

    **Symmetry.** Both circles are symmetric about the \(x\)-axis (\(\theta \to -\theta\) does not change \(\cos\theta\)), so the area is twice the area for \(0 \le \theta \le \frac\pi2\).

    **Area.**

    \[
    A = 2\left(\int_0^{\pi/3} \int_0^2 r \dd r \dd \theta + \int_{\pi/3}^{\pi/2} \int_0^{4\cos\theta} r \dd r \dd \theta\right) = 2\left(\int_0^{\pi/3} 2 \dd \theta + \int_{\pi/3}^{\pi/2} 8\cos^2\theta \dd \theta\right) .
    \]

    First integral: \(2 \cdot \frac\pi3 = \frac{2\pi}{3}\). Second: with \(\cos^2\theta = \frac{1 + \cos 2\theta}{2}\),

    \[
    \int_{\pi/3}^{\pi/2} 8\cos^2\theta \dd \theta = 4\left[\theta + \frac{\sin 2\theta}{2}\right]_{\pi/3}^{\pi/2} = 4\left(\frac\pi2 + 0 - \frac\pi3 - \frac{\sqrt3}{4}\right) = \frac{2\pi}{3} - \sqrt3 .
    \]

    (Here \(\sin\pi = 0\) and \(\sin\frac{2\pi}{3} = \frac{\sqrt3}{2}\).) So

    \[
    \boxed{A = 2\left(\frac{2\pi}{3} + \frac{2\pi}{3} - \sqrt3\right) = \frac{8\pi}{3} - 2\sqrt3 \approx 4.9135}
    \]

    *Check with geometry.* The lens of two circles of radius \(a = 2\) whose centers are \(d = 2\) apart has area \(2a^2\cos^{-1}\frac{d}{2a} - \frac d2\sqrt{4a^2 - d^2} = 8 \cdot \frac\pi3 - 1 \cdot \sqrt{12} = \frac{8\pi}{3} - 2\sqrt3\).
    ![Region of Exercise 20: the lens inside both circles r = 2 (red) and r = 4 cos(theta) (blue), meeting at the points with theta = pi/3 and theta = -pi/3 (black dots), which are (1, sqrt(3)) and (1, -sqrt(3)).](../figures/16-review-ex20.svg){ .figure }

### Exercise 21

**Task.** Sketch the region inside both of the cardioids \(r = 2 - 2\cos\theta\) and \(r = 2 + 2\cos\theta\) and use a double integral to find its area.

??? success "Solution"
    **The curves.** \(r = 2 + 2\cos\theta\) is a cardioid pointing right (\(r = 4\) at \(\theta = 0\), \(r = 0\) at \(\theta = \pi\)); \(r = 2 - 2\cos\theta\) is its mirror image pointing left. Both have \(r \ge 0\) for all \(\theta\).

    **Where they meet.** \(2 - 2\cos\theta = 2 + 2\cos\theta\) gives \(\cos\theta = 0\), \(\theta = \pm\frac\pi2\), at \(r = 2\): the points \((0, 2)\) and \((0, -2)\). The origin is on both curves (at \(\theta = 0\) and \(\theta = \pi\)), so it is a third common point.

    **Which curve is inside.** A point at angle \(\theta\) is in both regions when \(r \le \min(2 - 2\cos\theta,\ 2 + 2\cos\theta) = 2 - 2\norm{\cos\theta}\). For \(-\frac\pi2 \le \theta \le \frac\pi2\), \(\cos\theta \ge 0\) and the inner curve is \(r = 2 - 2\cos\theta\). (Test \(\theta = 0\): \(0 < 4\).)

    **Symmetry.** \(\theta \to -\theta\) leaves both cardioids unchanged (symmetry about the \(x\)-axis), and \(\theta \to \pi - \theta\) changes \(\cos\theta\) to \(-\cos\theta\), so it swaps the two cardioids and leaves the region "inside both" unchanged (symmetry about the \(y\)-axis). So the area is 4 times the area in the first quadrant, \(0 \le \theta \le \frac\pi2\), where \(r \le 2 - 2\cos\theta\).

    **Area.**

    \[
    A = 4\int_0^{\pi/2} \int_0^{2 - 2\cos\theta} r \dd r \dd \theta = 4\int_0^{\pi/2} \frac{(2 - 2\cos\theta)^2}{2} \dd \theta = 8\int_0^{\pi/2} (1 - 2\cos\theta + \cos^2\theta) \dd \theta .
    \]

    The three pieces:

    - \(\int_0^{\pi/2} 1 \dd \theta = \frac\pi2\);
    - \(\int_0^{\pi/2} 2\cos\theta \dd \theta = 2\bigl[\sin\theta\bigr]_0^{\pi/2} = 2\);
    - \(\int_0^{\pi/2} \cos^2\theta \dd \theta = \left[\frac\theta2 + \frac{\sin 2\theta}{4}\right]_0^{\pi/2} = \frac\pi4\).

    So

    \[
    \boxed{A = 8\left(\frac\pi2 - 2 + \frac\pi4\right) = 8\left(\frac{3\pi}{4} - 2\right) = 6\pi - 16 \approx 2.8496}
    \]
    ![Region of Exercise 21: the region inside both cardioids r = 2 - 2 cos(theta) (red) and r = 2 + 2 cos(theta) (blue), shaded; the cardioids meet at (0, 2), (0, -2) and the origin (black dots).](../figures/16-review-ex21.svg){ .figure }

### Exercise 22

**Task.** Find the average value of \(z = \sqrt{16 - x^2 - y^2}\) over the disk in the \(xy\)-plane centered at the origin with radius 4.

??? success "Solution"
    **Formula.** \(\bar z = \frac{1}{\text{area}(R)}\iint_R \sqrt{16 - x^2 - y^2} \dd A\) with \(R = \{(r, \theta): 0 \le r \le 4,\ 0 \le \theta \le 2\pi\}\). The area of \(R\) is \(\pi \cdot 4^2 = 16\pi\). The function is continuous on \(R\) (\(16 - x^2 - y^2 \ge 0\) there).

    **Convert.** \(\sqrt{16 - x^2 - y^2} = \sqrt{16 - r^2}\), \(dA = r \dd r \dd \theta\):

    \[
    \iint_R \sqrt{16 - x^2 - y^2} \dd A = \int_0^{2\pi} \int_0^4 \sqrt{16 - r^2}\, r \dd r \dd \theta .
    \]

    **Inner integral.** Substitute \(w = 16 - r^2\), \(dw = -2r \dd r\); \(r = 0 \Rightarrow w = 16\), \(r = 4 \Rightarrow w = 0\):

    \[
    \int_0^4 \sqrt{16 - r^2}\, r \dd r = \int_{16}^0 w^{1/2}\left(-\frac{dw}{2}\right) = \frac12\int_0^{16} w^{1/2} \dd w = \frac12\cdot\frac23\Bigl[w^{3/2}\Bigr]_0^{16} = \frac13 \cdot 64 = \frac{64}{3} .
    \]

    **Outer integral.** \(\int_0^{2\pi} \frac{64}{3} \dd \theta = \frac{128\pi}{3}\). (This is the volume of a half ball of radius 4, \(\frac12\cdot\frac43\pi \cdot 64 = \frac{128\pi}{3}\).)

    **Average.**

    \[
    \boxed{\bar z = \frac{128\pi/3}{16\pi} = \frac83}
    \]

### Exercise 23

**Task.** Find the average distance from the points of the solid cone bounded by \(z = 2\sqrt{x^2 + y^2}\) (for \(0 \le z \le 8\)) to the \(z\)-axis.

??? success "Solution"
    **Region.** The solid lies above the cone \(z = 2\sqrt{x^2 + y^2}\) and below the plane \(z = 8\). In cylindrical coordinates the cone is \(z = 2r\), and the cone meets \(z = 8\) where \(2r = 8\), \(r = 4\). So

    \[
    D = \{(r, \theta, z): 0 \le \theta \le 2\pi,\ 0 \le r \le 4,\ 2r \le z \le 8\} .
    \]

    **Function.** The distance from \((x, y, z)\) to the \(z\)-axis is \(\sqrt{x^2 + y^2} = r\). The average is \(\bar d = \frac{1}{V}\iiint_D r \dd V\), with \(dV = r \dd z \dd r \dd \theta\) (Theorem 16.6).

    **Volume.**

    \[
    V = \int_0^{2\pi} \int_0^4 \int_{2r}^8 r \dd z \dd r \dd \theta = 2\pi\int_0^4 (8 - 2r) r \dd r = 2\pi\left[4r^2 - \frac{2r^3}{3}\right]_0^4 = 2\pi\left(64 - \frac{128}{3}\right) = \frac{128\pi}{3} .
    \]

    (Check: a cone of radius 4 and height 8 has volume \(\frac13\pi \cdot 4^2 \cdot 8 = \frac{128\pi}{3}\).)

    **Integral of the distance.**

    \[
    \begin{aligned}
    \iiint_D r \dd V &= \int_0^{2\pi} \int_0^4 \int_{2r}^8 r \cdot r \dd z \dd r \dd \theta = 2\pi\int_0^4 (8 - 2r) r^2 \dd r \\
    &= 2\pi\left[\frac{8r^3}{3} - \frac{r^4}{2}\right]_0^4 = 2\pi\left(\frac{512}{3} - 128\right) = \frac{256\pi}{3} .
    \end{aligned}
    \]

    **Average.**

    \[
    \boxed{\bar d = \frac{256\pi/3}{128\pi/3} = 2}
    \]

### Exercise 24

**Task.** Rewrite \(\int_0^1 \int_0^{\sqrt{1 - z^2}} \int_0^{\sqrt{1 - x^2}} f(x, y, z) \dd y \dd x \dd z\) in the order \(dz \dd y \dd x\).

??? success "Solution"
    **Region as inequalities.** From the limits:

    \[
    0 \le z \le 1, \qquad 0 \le x \le \sqrt{1 - z^2}, \qquad 0 \le y \le \sqrt{1 - x^2} .
    \]

    The middle inequality means \(x \ge 0\) and \(x^2 + z^2 \le 1\) (with \(z \ge 0\)); the inner one means \(y \ge 0\) and \(x^2 + y^2 \le 1\). So \(D\) is the part of the first octant inside both cylinders \(x^2 + z^2 = 1\) and \(x^2 + y^2 = 1\):

    \[
    D = \{x \ge 0,\ y \ge 0,\ z \ge 0,\ x^2 + z^2 \le 1,\ x^2 + y^2 \le 1\} .
    \]

    **New inner variable \(z\).** For fixed \((x, y)\): \(z \ge 0\) and \(z^2 \le 1 - x^2\), so \(0 \le z \le \sqrt{1 - x^2}\). (This upper limit does not depend on \(y\).)

    **Shadow in the \(xy\)-plane.** The remaining conditions on \((x, y)\) are \(x \ge 0\), \(y \ge 0\), \(x^2 + y^2 \le 1\) (and \(x \le 1\), so that the \(z\)-interval is not empty): the quarter disk \(0 \le x \le 1\), \(0 \le y \le \sqrt{1 - x^2}\).

    \[
    \boxed{\int_0^1 \int_0^{\sqrt{1 - x^2}} \int_0^{\sqrt{1 - x^2}} f(x, y, z) \dd z \dd y \dd x}
    \]

    *Check* with \(f = 1\): the new integral gives \(\int_0^1 \int_0^{\sqrt{1 - x^2}} \sqrt{1 - x^2} \dd y \dd x = \int_0^1 (1 - x^2) \dd x = \frac23\); the check script computes the given integral numerically and also gets \(\frac23\).

### Exercise 25

**Task.** Rewrite \(\int_0^1 \int_0^{\sqrt{1 - x^2}} \int_{2\sqrt{x^2 + y^2}}^2 f(x, y, z) \dd z \dd y \dd x\) in the order \(dx \dd z \dd y\).

??? success "Solution"
    **Region as inequalities.**

    \[
    0 \le x \le 1, \qquad 0 \le y \le \sqrt{1 - x^2}, \qquad 2\sqrt{x^2 + y^2} \le z \le 2 .
    \]

    This is the part of the solid cone \(2\sqrt{x^2 + y^2} \le z \le 2\) with \(x \ge 0\) and \(y \ge 0\). The condition \(x^2 + y^2 \le 1\) is already implied by the last one: \(2\sqrt{x^2 + y^2} \le 2\) means \(x^2 + y^2 \le 1\). So

    \[
    D = \{x \ge 0,\ y \ge 0,\ 2\sqrt{x^2 + y^2} \le z \le 2\} .
    \]

    **New inner variable \(x\).** For fixed \((y, z)\): \(2\sqrt{x^2 + y^2} \le z\) means \(x^2 + y^2 \le \frac{z^2}{4}\) (both sides are \(\ge 0\)), so \(x^2 \le \frac{z^2}{4} - y^2\). With \(x \ge 0\):

    \[
    0 \le x \le \sqrt{\frac{z^2}{4} - y^2} .
    \]

    **Shadow in the \(yz\)-plane.** The \(x\)-interval is not empty exactly when \(\frac{z^2}{4} - y^2 \ge 0\), that is \(z \ge 2y\) (since \(y, z \ge 0\)). With \(z \le 2\) and \(y \ge 0\), the shadow is the triangle \(0 \le y \le 1\), \(2y \le z \le 2\).

    \[
    \boxed{\int_0^1 \int_{2y}^2 \int_0^{\sqrt{z^2/4 - y^2}} f(x, y, z) \dd x \dd z \dd y}
    \]

    *Check* with \(f = 1\): the given integral is the volume of a quarter cone of radius 1 and height 2, \(\frac14\cdot\frac13\pi \cdot 1^2 \cdot 2 = \frac\pi6\); the check script evaluates the new integral numerically and gets \(\frac\pi6\) as well.

### Exercise 26

**Task.** Rewrite \(\int_0^2 \int_0^{9 - x^2} \int_0^x f(x, y, z) \dd y \dd z \dd x\) in the order \(dz \dd x \dd y\).

??? success "Solution"
    **Region as inequalities.**

    \[
    0 \le x \le 2, \qquad 0 \le z \le 9 - x^2, \qquad 0 \le y \le x .
    \]

    **New inner variable \(z\).** The only inequality that involves \(z\) is \(0 \le z \le 9 - x^2\), and it does not involve \(y\). So for fixed \((x, y)\), \(0 \le z \le 9 - x^2\) (\(9 - x^2 \ge 5 > 0\) on \(0 \le x \le 2\)).

    **Shadow in the \(xy\)-plane.** The remaining conditions are \(0 \le x \le 2\), \(0 \le y \le x\): the triangle with corners \((0, 0)\), \((2, 0)\), \((2, 2)\). With \(y\) outside: \(0 \le y \le 2\) and \(y \le x \le 2\).

    \[
    \boxed{\int_0^2 \int_y^2 \int_0^{9 - x^2} f(x, y, z) \dd z \dd x \dd y}
    \]

    *Check* with \(f = 1\): given order \(\int_0^2 x(9 - x^2) \dd x = 18 - 4 = 14\); new order \(\int_0^2 \int_y^2 (9 - x^2) \dd x \dd y = \int_0^2 \left(18 - \frac83 - 9y + \frac{y^3}{3}\right) \dd y = \frac{92}{3} - 18 + \frac43 = 14\).

### Exercise 27

**Task.** Evaluate \(\int_0^1 \int_{-z}^z \int_{-\sqrt{1 - x^2}}^{\sqrt{1 - x^2}} \dd y \dd x \dd z\), changing the order of integration if needed.

??? success "Solution"
    **Region.** \(0 \le z \le 1\), \(-z \le x \le z\) (so \(\norm{x} \le 1\) and the square root is defined), \(-\sqrt{1 - x^2} \le y \le \sqrt{1 - x^2}\). The integrand is \(1\), so the integral is the volume of this solid. The given order works.

    **Inner integral.**

    \[
    \int_{-\sqrt{1 - x^2}}^{\sqrt{1 - x^2}} \dd y = 2\sqrt{1 - x^2} .
    \]

    **Middle integral.** \(2\sqrt{1 - x^2}\) is even in \(x\), so \(\int_{-z}^z 2\sqrt{1 - x^2} \dd x = 4\int_0^z \sqrt{1 - x^2} \dd x\). For this integral put \(x = \sin t\), \(dx = \cos t \dd t\), \(\sqrt{1 - \sin^2 t} = \cos t\) for \(0 \le t \le \frac\pi2\):

    \[
    \int \sqrt{1 - x^2} \dd x = \int \cos^2 t \dd t = \frac t2 + \frac{\sin 2t}{4} + C = \frac t2 + \frac{\sin t\cos t}{2} + C = \frac12\left(\sin^{-1} x + x\sqrt{1 - x^2}\right) + C .
    \]

    So

    \[
    4\int_0^z \sqrt{1 - x^2} \dd x = 2\left(\sin^{-1} z + z\sqrt{1 - z^2}\right) .
    \]

    **Outer integral.**

    \[
    \int_0^1 2\left(\sin^{-1} z + z\sqrt{1 - z^2}\right) \dd z = 2\int_0^1 \sin^{-1} z \dd z + \int_0^1 2z\sqrt{1 - z^2} \dd z .
    \]

    *First piece* by parts with \(u = \sin^{-1} z\), \(dv = dz\), \(du = \frac{dz}{\sqrt{1 - z^2}}\), \(v = z\):

    \[
    \int_0^1 \sin^{-1} z \dd z = \bigl[z\sin^{-1} z\bigr]_0^1 - \int_0^1 \frac{z}{\sqrt{1 - z^2}} \dd z = \frac\pi2 - \Bigl[-\sqrt{1 - z^2}\Bigr]_0^1 = \frac\pi2 - (0 + 1) = \frac\pi2 - 1 .
    \]

    *Second piece* with \(w = 1 - z^2\), \(dw = -2z \dd z\); \(z = 0 \Rightarrow w = 1\), \(z = 1 \Rightarrow w = 0\):

    \[
    \int_0^1 2z\sqrt{1 - z^2} \dd z = \int_0^1 w^{1/2} \dd w = \frac23 .
    \]

    Together: \(2\left(\frac\pi2 - 1\right) + \frac23 = \pi - 2 + \frac23 = \pi - \frac43\).

    \[
    \boxed{\int_0^1 \int_{-z}^z \int_{-\sqrt{1 - x^2}}^{\sqrt{1 - x^2}} \dd y \dd x \dd z = \pi - \frac43 \approx 1.8083}
    \]

    *Check with the order \(dz \dd y \dd x\).* The conditions on \(z\) are \(\norm{x} \le z \le 1\), and \((x, y)\) runs over the unit disk. Then the volume is \(\iint (1 - \norm{x}) \dd A\) over the unit disk \(= \pi - 4\int_0^1 x\sqrt{1 - x^2} \dd x = \pi - 4 \cdot \frac13 = \pi - \frac43\).

### Exercise 28

**Task.** Evaluate \(\int_0^\pi \int_0^y \int_0^{\sin x} \dd z \dd x \dd y\), changing the order of integration if needed.

??? success "Solution"
    **Region.** \(0 \le y \le \pi\), \(0 \le x \le y\), \(0 \le z \le \sin x\) (\(\sin x \ge 0\) for \(0 \le x \le \pi\)). The given order works.

    **Inner integral.** \(\int_0^{\sin x} \dd z = \sin x\).

    **Middle integral.** \(\int_0^y \sin x \dd x = \bigl[-\cos x\bigr]_0^y = 1 - \cos y\).

    **Outer integral.**

    \[
    \int_0^\pi (1 - \cos y) \dd y = \bigl[y - \sin y\bigr]_0^\pi = \pi - 0 = \pi .
    \]

    \[
    \boxed{\int_0^\pi \int_0^y \int_0^{\sin x} \dd z \dd x \dd y = \pi}
    \]

    *Check with the order \(dz \dd y \dd x\):* \(\int_0^\pi \int_x^\pi \sin x \dd y \dd x = \int_0^\pi (\pi - x)\sin x \dd x = \bigl[-(\pi - x)\cos x - \sin x\bigr]_0^\pi = 0 + \pi = \pi\).

### Exercise 29

**Task.** Evaluate \(\int_1^9 \int_0^1 \int_{2y}^2 \frac{4\sin x^2}{\sqrt z} \dd x \dd y \dd z\), changing the order of integration if needed.

??? success "Solution"
    **Why change the order.** The inner integral \(\int \sin x^2 \dd x\) has no elementary antiderivative. If \(x\) is integrated after \(y\), the factor coming from the \(y\)-integral will be \(x\), and \(x\sin x^2\) can be integrated.

    **Region.** \(1 \le z \le 9\), \(0 \le y \le 1\), \(2y \le x \le 2\). The \(z\)-limits do not depend on \(x\) or \(y\), so only the \(x\) and \(y\) limits change. In the \(xy\)-plane the region is the triangle \(0 \le y \le 1\), \(2y \le x \le 2\), with corners \((0, 0)\), \((2, 0)\), \((2, 1)\). With \(x\) outside: \(0 \le x \le 2\) and \(0 \le y \le \frac x2\).

    \[
    \int_1^9 \int_0^1 \int_{2y}^2 \frac{4\sin x^2}{\sqrt z} \dd x \dd y \dd z = \int_1^9 \int_0^2 \int_0^{x/2} \frac{4\sin x^2}{\sqrt z} \dd y \dd x \dd z .
    \]

    The integrand is continuous on the box-like region (\(z \ge 1\)).

    **Inner integral** (in \(y\)):

    \[
    \int_0^{x/2} \frac{4\sin x^2}{\sqrt z} \dd y = \frac x2 \cdot \frac{4\sin x^2}{\sqrt z} = \frac{2x\sin x^2}{\sqrt z} .
    \]

    **Middle integral** (in \(x\)). Substitute \(w = x^2\), \(dw = 2x \dd x\); \(x = 0 \Rightarrow w = 0\), \(x = 2 \Rightarrow w = 4\):

    \[
    \int_0^2 2x\sin x^2 \dd x = \int_0^4 \sin w \dd w = \bigl[-\cos w\bigr]_0^4 = 1 - \cos 4 .
    \]

    **Outer integral** (in \(z\)):

    \[
    (1 - \cos 4)\int_1^9 z^{-1/2} \dd z = (1 - \cos 4)\bigl[2\sqrt z\bigr]_1^9 = (1 - \cos 4)(6 - 2) = 4(1 - \cos 4) .
    \]

    \[
    \boxed{\int_1^9 \int_0^1 \int_{2y}^2 \frac{4\sin x^2}{\sqrt z} \dd x \dd y \dd z = 4(1 - \cos 4) \approx 6.6146}
    \]

    (\(\cos 4 \approx -0.6536\); the angle is in radians.)
    ![The x- and y-limits of Exercise 29: the triangle with corners (0, 0), (2, 0), (2, 1) under the line y = x/2 (red); a vertical slice (green, dashed) runs from y = 0 to y = x/2.](../figures/16-review-ex29.svg){ .figure }

### Exercise 30

**Task.** Evaluate \(\int_0^2 \int_{-\sqrt{2 - x^2/2}}^{\sqrt{2 - x^2/2}} \int_{x^2 + 3y^2}^{8 - x^2 - y^2} \dd z \dd y \dd x\), changing the order of integration if needed.

??? success "Solution"
    **Region.** \(z\) runs from the paraboloid \(z = x^2 + 3y^2\) up to the paraboloid \(z = 8 - x^2 - y^2\). They meet where \(x^2 + 3y^2 = 8 - x^2 - y^2\), that is \(2x^2 + 4y^2 = 8\), or \(y^2 = 2 - \frac{x^2}{2}\): exactly the \(y\)-limits. So the shadow is the half of the ellipse \(\frac{x^2}{4} + \frac{y^2}{2} \le 1\) with \(x \ge 0\), and inside it \(8 - x^2 - y^2 \ge x^2 + 3y^2\). The given order works.

    **Inner integral.**

    \[
    \int_{x^2 + 3y^2}^{8 - x^2 - y^2} \dd z = 8 - 2x^2 - 4y^2 .
    \]

    **Middle integral.** Write \(b = \sqrt{2 - \frac{x^2}{2}}\), so \(4b^2 = 8 - 2x^2\) and the inner result is \(4b^2 - 4y^2 = 4(b^2 - y^2)\). Since it is even in \(y\):

    \[
    \int_{-b}^{b} 4(b^2 - y^2) \dd y = 8\int_0^b (b^2 - y^2) \dd y = 8\left(b^3 - \frac{b^3}{3}\right) = \frac{16}{3}b^3 = \frac{16}{3}\left(2 - \frac{x^2}{2}\right)^{3/2} .
    \]

    **Outer integral.** Substitute \(x = 2\sin t\), \(dx = 2\cos t \dd t\); \(x = 0 \Rightarrow t = 0\), \(x = 2 \Rightarrow t = \frac\pi2\). Then \(2 - \frac{x^2}{2} = 2 - 2\sin^2 t = 2\cos^2 t\) and, with \(\cos t \ge 0\), \(\left(2\cos^2 t\right)^{3/2} = 2\sqrt2\cos^3 t\):

    \[
    \frac{16}{3}\int_0^2 \left(2 - \frac{x^2}{2}\right)^{3/2} \dd x = \frac{16}{3}\int_0^{\pi/2} 2\sqrt2\cos^3 t \cdot 2\cos t \dd t = \frac{64\sqrt2}{3}\int_0^{\pi/2} \cos^4 t \dd t .
    \]

    Power reduction: \(\cos^4 t = \frac{3 + 4\cos 2t + \cos 4t}{8}\), and \(\int_0^{\pi/2} \cos 2t \dd t = \left[\frac{\sin 2t}{2}\right]_0^{\pi/2} = 0\), \(\int_0^{\pi/2} \cos 4t \dd t = \left[\frac{\sin 4t}{4}\right]_0^{\pi/2} = 0\), so \(\int_0^{\pi/2} \cos^4 t \dd t = \frac38 \cdot \frac\pi2 = \frac{3\pi}{16}\). Then

    \[
    \frac{64\sqrt2}{3}\cdot\frac{3\pi}{16} = 4\sqrt2\,\pi .
    \]

    \[
    \boxed{\int_0^2 \int_{-\sqrt{2 - x^2/2}}^{\sqrt{2 - x^2/2}} \int_{x^2 + 3y^2}^{8 - x^2 - y^2} \dd z \dd y \dd x = 4\sqrt2\,\pi \approx 17.772}
    \]

    *Check with elliptical coordinates.* \(x = 2s\cos\theta\), \(y = \sqrt2\, s\sin\theta\) has Jacobian \(2\sqrt2\, s\), the half ellipse is \(0 \le s \le 1\), \(-\frac\pi2 \le \theta \le \frac\pi2\), and \(8 - 2x^2 - 4y^2 = 8(1 - s^2)\). The integral is \(\pi\int_0^1 8(1 - s^2)\, 2\sqrt2\, s \dd s = 16\sqrt2\,\pi\left(\frac12 - \frac14\right) = 4\sqrt2\,\pi\).

### Exercise 31

**Task.** Evaluate \(\int_0^2 \int_0^{y^{1/3}} \int_0^{y^2} yz^5(1 + x + y^2 + z^6)^2 \dd x \dd z \dd y\), changing the order of integration if needed.

??? success "Solution"
    **Order.** The given order works: in \(x\) the integrand is a constant times the square of a linear function of \(x\); then the factor \(z^5\) suits the substitution \(s = z^6\), and the factor \(y\) suits \(q = y^2\). The integrand is a polynomial.

    **Inner integral** (\(y, z\) constant). With \(w = 1 + x + y^2 + z^6\), \(dw = dx\):

    \[
    \int_0^{y^2} (1 + x + y^2 + z^6)^2 \dd x = \left[\frac{(1 + x + y^2 + z^6)^3}{3}\right]_0^{y^2} = \frac{(1 + 2y^2 + z^6)^3 - (1 + y^2 + z^6)^3}{3} .
    \]

    **Middle integral** (\(y\) constant). The integral is \(\int_0^{y^{1/3}} \frac{yz^5}{3}\left[(1 + 2y^2 + z^6)^3 - (1 + y^2 + z^6)^3\right] \dd z\). Substitute \(s = z^6\), \(ds = 6z^5 \dd z\); \(z = 0 \Rightarrow s = 0\), \(z = y^{1/3} \Rightarrow s = y^2\):

    \[
    \frac{y}{18}\int_0^{y^2} \left[(1 + 2y^2 + s)^3 - (1 + y^2 + s)^3\right] \dd s = \frac{y}{72}\Bigl[(1 + 2y^2 + s)^4 - (1 + y^2 + s)^4\Bigr]_0^{y^2} .
    \]

    At \(s = y^2\): \((1 + 3y^2)^4 - (1 + 2y^2)^4\). At \(s = 0\): \((1 + 2y^2)^4 - (1 + y^2)^4\). The difference is

    \[
    \frac{y}{72}\left[(1 + 3y^2)^4 - 2(1 + 2y^2)^4 + (1 + y^2)^4\right] .
    \]

    **Outer integral.** For each constant \(k > 0\), substitute \(q = 1 + ky^2\), \(dq = 2ky \dd y\); \(y = 0 \Rightarrow q = 1\), \(y = 2 \Rightarrow q = 1 + 4k\):

    \[
    \int_0^2 y(1 + ky^2)^4 \dd y = \frac{1}{2k}\int_1^{1 + 4k} q^4 \dd q = \frac{(1 + 4k)^5 - 1}{10k} .
    \]

    - \(k = 3\): \(\frac{13^5 - 1}{30} = \frac{371292}{30} = \frac{61882}{5}\).
    - \(k = 2\): \(\frac{9^5 - 1}{20} = \frac{59048}{20} = \frac{14762}{5}\).
    - \(k = 1\): \(\frac{5^5 - 1}{10} = \frac{3124}{10} = \frac{1562}{5}\).

    So

    \[
    \int_0^2 \bigl[\ldots\bigr] \dd y = \frac{61882 - 2 \cdot 14762 + 1562}{5} = \frac{61882 - 29524 + 1562}{5} = \frac{33920}{5} = 6784 ,
    \]

    and the whole integral is \(\frac{6784}{72} = \frac{848}{9}\).

    \[
    \boxed{\int_0^2 \int_0^{y^{1/3}} \int_0^{y^2} yz^5(1 + x + y^2 + z^6)^2 \dd x \dd z \dd y = \frac{848}{9} \approx 94.22}
    \]

### Exercise 32

**Task.** Find the volume of the solid beneath the paraboloid \(f(x, y) = 12 - x^2 - 2y^2\) and above the region \(R = \{(x, y): 1 \le x \le 2,\ 0 \le y \le 1\}\).

??? success "Solution"
    **Check \(f \ge 0\) on \(R\).** On \(R\), \(x^2 \le 4\) and \(2y^2 \le 2\), so \(f \ge 12 - 4 - 2 = 6 > 0\). The volume is \(\iint_R f \dd A\), and by Fubini (Theorem 16.1) it is an iterated integral over the rectangle.

    **Inner integral** (in \(y\), \(x\) constant):

    \[
    \int_0^1 (12 - x^2 - 2y^2) \dd y = \left[12y - x^2 y - \frac{2y^3}{3}\right]_0^1 = 12 - x^2 - \frac23 = \frac{34}{3} - x^2 .
    \]

    **Outer integral:**

    \[
    \int_1^2 \left(\frac{34}{3} - x^2\right) \dd x = \frac{34}{3} - \left[\frac{x^3}{3}\right]_1^2 = \frac{34}{3} - \frac73 = \frac{27}{3} = 9 .
    \]

    \[
    \boxed{V = 9}
    \]

### Exercise 33

**Task.** Find the volume of the solid bounded by the surfaces \(x = 0\), \(y = 0\), \(z = 3 - 2y\) and \(z = 2x^2 + 1\).

??? success "Solution"
    **Top and bottom.** The solid lies above the parabolic cylinder \(z = 2x^2 + 1\) and below the plane \(z = 3 - 2y\). They meet where \(2x^2 + 1 = 3 - 2y\), that is \(y = 1 - x^2\). The top is above the bottom when \(3 - 2y \ge 2x^2 + 1\), that is \(y \le 1 - x^2\).

    **Shadow.** With the planes \(x = 0\) and \(y = 0\), the shadow in the \(xy\)-plane is \(R = \{0 \le x \le 1,\ 0 \le y \le 1 - x^2\}\) (the parabola \(y = 1 - x^2\) meets \(y = 0\) at \(x = 1\)).

    **Volume.**

    \[
    V = \iint_R \bigl[(3 - 2y) - (2x^2 + 1)\bigr] \dd A = \int_0^1 \int_0^{1 - x^2} (2 - 2x^2 - 2y) \dd y \dd x .
    \]

    **Inner integral.** Write \(a = 1 - x^2\), so the integrand is \(2a - 2y\):

    \[
    \int_0^a (2a - 2y) \dd y = \bigl[2ay - y^2\bigr]_0^a = 2a^2 - a^2 = a^2 = (1 - x^2)^2 .
    \]

    **Outer integral:**

    \[
    \int_0^1 (1 - x^2)^2 \dd x = \int_0^1 (1 - 2x^2 + x^4) \dd x = 1 - \frac23 + \frac15 = \frac{15 - 10 + 3}{15} = \frac{8}{15} .
    \]

    \[
    \boxed{V = \frac{8}{15}}
    \]
    ![Shadow of the solid of Exercise 33 in the xy-plane: the region under the parabola y = 1 - x^2 (red) in the first quadrant, with corners (0, 0), (1, 0), (0, 1). Over each point the solid runs from z = 2x^2 + 1 up to z = 3 - 2y.](../figures/16-review-ex33.svg){ .figure }

### Exercise 34

**Task.** Find the volume of the prism in the first octant bounded by the planes \(y = 3 - 3x\) and \(z = 2\).

??? success "Solution"
    **Region.** In the first octant (\(x, y, z \ge 0\)), below \(z = 2\) and on the side of the plane \(y = 3 - 3x\) that contains the origin (\(y \le 3 - 3x\)). Its shadow in the \(xy\)-plane is the triangle with corners \((0, 0)\), \((1, 0)\), \((0, 3)\):

    \[
    D = \{0 \le x \le 1,\ 0 \le y \le 3 - 3x,\ 0 \le z \le 2\} .
    \]

    **Volume** (Theorem 16.5 with \(f = 1\)):

    \[
    V = \int_0^1 \int_0^{3 - 3x} \int_0^2 \dd z \dd y \dd x = \int_0^1 \int_0^{3 - 3x} 2 \dd y \dd x = \int_0^1 2(3 - 3x) \dd x = 2\left[3x - \frac{3x^2}{2}\right]_0^1 = 2 \cdot \frac32 .
    \]

    \[
    \boxed{V = 3}
    \]

    *Check:* a prism has volume (area of base) times height \(= \frac12 \cdot 1 \cdot 3 \cdot 2 = 3\).

### Exercise 35

**Task.** Find the volume of one of the wedges formed when the cylinder \(x^2 + y^2 = 4\) is cut by the planes \(z = 0\) and \(y = z\).

??? success "Solution"
    **Region.** The planes \(z = 0\) and \(z = y\) meet along the \(x\)-axis. One wedge lies over the half disk \(y \ge 0\), \(x^2 + y^2 \le 4\), between \(z = 0\) (bottom) and \(z = y\) (top, since \(y \ge 0\) there). (The other wedge, over \(y \le 0\) between \(z = y\) and \(z = 0\), is its mirror image and has the same volume.)

    In cylindrical coordinates: \(0 \le \theta \le \pi\), \(0 \le r \le 2\), \(0 \le z \le r\sin\theta\).

    **Volume** (Theorem 16.6):

    \[
    V = \int_0^\pi \int_0^2 \int_0^{r\sin\theta} r \dd z \dd r \dd \theta = \int_0^\pi \int_0^2 r^2\sin\theta \dd r \dd \theta = \left(\int_0^2 r^2 \dd r\right)\left(\int_0^\pi \sin\theta \dd \theta\right) = \frac83 \cdot 2 .
    \]

    (\(\int_0^\pi \sin\theta \dd \theta = \bigl[-\cos\theta\bigr]_0^\pi = 2\).)

    \[
    \boxed{V = \frac{16}{3}}
    \]
    ![The wedge of Exercise 35: inside the cylinder x^2 + y^2 = 4 for y >= 0, between the plane z = 0 (gray half disk) and the slanted plane z = y (blue); the curved side is light gray.](../figures/16-review-ex35.svg){ .figure }

### Exercise 36

**Task.** Find the volume of the solid bounded by the parabolic cylinders \(z = y^2 + 1\) and \(z = 2 - x^2\).

??? success "Solution"
    **Top, bottom and shadow.** The surfaces meet where \(y^2 + 1 = 2 - x^2\), that is \(x^2 + y^2 = 1\). Inside this circle \(2 - x^2 - (y^2 + 1) = 1 - x^2 - y^2 > 0\), so \(z = 2 - x^2\) is on top and \(z = y^2 + 1\) at the bottom. The shadow is the unit disk \(R\).

    **Volume.**

    \[
    V = \iint_R \bigl[(2 - x^2) - (y^2 + 1)\bigr] \dd A = \iint_R (1 - x^2 - y^2) \dd A = \int_0^{2\pi} \int_0^1 (1 - r^2)\, r \dd r \dd \theta .
    \]

    **Inner integral.** \(\int_0^1 (r - r^3) \dd r = \frac12 - \frac14 = \frac14\).

    **Outer integral.** \(\int_0^{2\pi} \frac14 \dd \theta = \frac\pi2\).

    \[
    \boxed{V = \frac\pi2}
    \]
    ![The solid of Exercise 36: the cylinder z = 2 - x^2 on top (blue) and the cylinder z = y^2 + 1 at the bottom (red); they meet over the unit circle.](../figures/16-review-ex36.svg){ .figure }

### Exercise 37

**Task.** Find the volume of the solid common to the two cylinders \(x^2 + y^2 = 4\) and \(x^2 + z^2 = 4\).

??? success "Solution"
    **Region.** A point is in both solid cylinders when \(x^2 + y^2 \le 4\) and \(x^2 + z^2 \le 4\). For a fixed \(x\) with \(\norm{x} \le 2\), this means

    \[
    -\sqrt{4 - x^2} \le y \le \sqrt{4 - x^2}, \qquad -\sqrt{4 - x^2} \le z \le \sqrt{4 - x^2} .
    \]

    So \(D = \{-2 \le x \le 2,\ \norm{y} \le \sqrt{4 - x^2},\ \norm{z} \le \sqrt{4 - x^2}\}\).

    **Volume** (Theorem 16.5, order \(dz \dd y \dd x\)):

    \[
    V = \int_{-2}^2 \int_{-\sqrt{4 - x^2}}^{\sqrt{4 - x^2}} \int_{-\sqrt{4 - x^2}}^{\sqrt{4 - x^2}} \dd z \dd y \dd x .
    \]

    Inner: \(2\sqrt{4 - x^2}\). Middle: the inner result does not depend on \(y\), so \(\int_{-\sqrt{4 - x^2}}^{\sqrt{4 - x^2}} 2\sqrt{4 - x^2} \dd y = 2\sqrt{4 - x^2} \cdot 2\sqrt{4 - x^2} = 4(4 - x^2)\). (The cross-section at \(x\) is a square of side \(2\sqrt{4 - x^2}\).) Outer, using that \(4(4 - x^2)\) is even:

    \[
    \int_{-2}^2 4(4 - x^2) \dd x = 8\left[4x - \frac{x^3}{3}\right]_0^2 = 8\left(8 - \frac83\right) = \frac{128}{3} .
    \]

    \[
    \boxed{V = \frac{128}{3} \approx 42.67}
    \]

### Exercise 38

**Task.** Find the volume of the tetrahedron with vertices \((0, 0, 0)\), \((1, 0, 0)\), \((1, 1, 0)\) and \((1, 1, 1)\).

??? success "Solution"
    **Faces.** Each face is the plane through three of the vertices.

    - \((0, 0, 0)\), \((1, 0, 0)\), \((1, 1, 0)\): all have \(z = 0\); the face lies in \(z = 0\).
    - \((1, 0, 0)\), \((1, 1, 0)\), \((1, 1, 1)\): all have \(x = 1\); the face lies in \(x = 1\).
    - \((0, 0, 0)\), \((1, 1, 0)\), \((1, 1, 1)\): all have \(y = x\); the face lies in \(y = x\).
    - \((0, 0, 0)\), \((1, 0, 0)\), \((1, 1, 1)\): all have \(z = y\); the face lies in \(z = y\).

    The fourth vertex of each face is on a definite side: \((1, 1, 1)\) has \(z \ge 0\); \((0, 0, 0)\) has \(x \le 1\); \((1, 0, 0)\) has \(y \le x\); \((1, 1, 0)\) has \(z \le y\). So

    \[
    D = \{(x, y, z): 0 \le z \le y \le x \le 1\} .
    \]

    **Volume.**

    \[
    V = \int_0^1 \int_0^x \int_0^y \dd z \dd y \dd x = \int_0^1 \int_0^x y \dd y \dd x = \int_0^1 \frac{x^2}{2} \dd x = \frac16 .
    \]

    \[
    \boxed{V = \frac16}
    \]

    *Check with the triple product:* the edges from the origin are \(\ang{1, 0, 0}\), \(\ang{1, 1, 0}\), \(\ang{1, 1, 1}\); the determinant of these rows is \(1(1 \cdot 1 - 0 \cdot 1) - 0 + 0 = 1\), and the tetrahedron has \(\frac16\) of that volume.
    ![The tetrahedron of Exercise 38 with vertices (0, 0, 0), (1, 0, 0), (1, 1, 0) and (1, 1, 1): base in the plane z = 0 (gray), the slanted face z = y (blue), the faces x = 1 and y = x drawn by their black edges.](../figures/16-review-ex38.svg){ .figure }

### Exercise 39

**Task.** Evaluate \(\int_0^{1/2} \frac{\sin^{-1} 2x - \sin^{-1} x}{x} \dd x\) by converting it to a double integral.

??? success "Solution"
    **Write the numerator as an integral.** For fixed \(x\) with \(0 < x \le \frac12\), the function \(y \mapsto \sin^{-1}(xy)\) has derivative \(\frac{\partial}{\partial y}\sin^{-1}(xy) = \frac{x}{\sqrt{1 - x^2y^2}}\) for \(1 \le y \le 2\) (where \(xy \le 1\)). By the Fundamental Theorem of Calculus,

    \[
    \sin^{-1} 2x - \sin^{-1} x = \int_1^2 \frac{x}{\sqrt{1 - x^2y^2}} \dd y, \qquad\text{so}\qquad \frac{\sin^{-1} 2x - \sin^{-1} x}{x} = \int_1^2 \frac{dy}{\sqrt{1 - x^2y^2}} .
    \]

    **Double integral.**

    \[
    I = \int_0^{1/2} \frac{\sin^{-1} 2x - \sin^{-1} x}{x} \dd x = \int_0^{1/2} \int_1^2 \frac{dy \dd x}{\sqrt{1 - x^2y^2}} .
    \]

    The integrand is positive and continuous on the rectangle \([0, \frac12] \times [1, 2]\) except at the corner \(\left(\frac12, 2\right)\), where \(xy = 1\); the integral there is improper but converges (the inner integral below is finite), so the order may be reversed.

    **Reverse the order and do the inner integral** (\(y\) constant). Substitute \(s = xy\), \(ds = y \dd x\); \(x = 0 \Rightarrow s = 0\), \(x = \frac12 \Rightarrow s = \frac y2\):

    \[
    \int_0^{1/2} \frac{dx}{\sqrt{1 - x^2y^2}} = \frac1y\int_0^{y/2} \frac{ds}{\sqrt{1 - s^2}} = \frac{\sin^{-1}(y/2)}{y} .
    \]

    **Outer integral.** Substitute \(t = \frac y2\) (\(\frac{dy}{y} = \frac{dt}{t}\); \(y = 1 \Rightarrow t = \frac12\), \(y = 2 \Rightarrow t = 1\)) and then \(t = \sin\theta\) (\(\frac{dt}{t} = \cot\theta \dd \theta\); \(t = \frac12 \Rightarrow \theta = \frac\pi6\), \(t = 1 \Rightarrow \theta = \frac\pi2\)):

    \[
    I = \int_1^2 \frac{\sin^{-1}(y/2)}{y} \dd y = \int_{1/2}^1 \frac{\sin^{-1} t}{t} \dd t = \int_{\pi/6}^{\pi/2} \theta\cot\theta \dd \theta .
    \]

    By parts with \(u = \theta\), \(dv = \cot\theta \dd \theta\), \(du = d\theta\), \(v = \ln\sin\theta\):

    \[
    I = \bigl[\theta\ln\sin\theta\bigr]_{\pi/6}^{\pi/2} - \int_{\pi/6}^{\pi/2} \ln\sin\theta \dd \theta = \left(0 - \frac\pi6\ln\frac12\right) - \int_{\pi/6}^{\pi/2} \ln\sin\theta \dd \theta = \frac\pi6\ln2 - \int_{\pi/6}^{\pi/2} \ln\sin\theta \dd \theta .
    \]

    **The last integral is not elementary.** \(\ln\sin\theta\) has no antiderivative in terms of elementary functions, so the integral cannot be finished with the usual rules. Its value is \(\int_{\pi/6}^{\pi/2} \ln\sin\theta \dd \theta \approx -0.21839\) (numerical integration in the check script). In closed form it equals \(-\frac\pi3\ln2 + \frac12\operatorname{Cl}_2\!\left(\frac\pi3\right)\), where \(\operatorname{Cl}_2(\frac\pi3) = \sum_{k \ge 1} \frac{\sin(k\pi/3)}{k^2} \approx 1.014942\) is a Clausen function value. So

    \[
    \boxed{I = \int_{1/2}^1 \frac{\sin^{-1} t}{t} \dd t = \frac\pi2\ln2 - \frac12\operatorname{Cl}_2\!\left(\frac\pi3\right) \approx 0.58132}
    \]

    *Check:* the check script evaluates the original single integral numerically, the double integral in both orders, and the closed form; all give \(0.581322\). The answer is not an elementary number, which suggests that the exercise intended a different interval or integrand; the method (turn the difference into an integral of a derivative, then reverse the order) is the one asked for.

### Exercise 40

**Task.** Let \(D\) be the tetrahedron with vertices \((0, 0, 0)\), \((1, 0, 0)\), \((0, 2, 0)\) and \((0, 0, 3)\). Give the limits of integration for the volume of \(D\) as a triple integral, in all six orders.

??? success "Solution"
    **The slanted face.** The plane through \((1, 0, 0)\), \((0, 2, 0)\), \((0, 0, 3)\) has intercept form \(\frac x1 + \frac y2 + \frac z3 = 1\), that is \(6x + 3y + 2z = 6\). Each vertex satisfies it: \(6 = 6\), \(6 = 6\), \(6 = 6\). So

    \[
    D = \{x \ge 0,\ y \ge 0,\ z \ge 0,\ 6x + 3y + 2z \le 6\} .
    \]

    **Solving the plane for each variable.** \(z = 3 - 3x - \frac{3y}{2}\), \(y = 2 - 2x - \frac{2z}{3}\), \(x = 1 - \frac y2 - \frac z3\). The traces in the coordinate planes (set the third variable to 0): \(xy\)-plane \(y = 2 - 2x\); \(xz\)-plane \(z = 3 - 3x\); \(yz\)-plane \(z = 3 - \frac{3y}{2}\).

    **The six orders** (inner limits from the plane, middle limits from the trace in the plane of the two outer variables, outer limits from the intercepts):

    \[
    \begin{aligned}
    V &= \int_0^1 \int_0^{2 - 2x} \int_0^{3 - 3x - 3y/2} \dd z \dd y \dd x
      = \int_0^2 \int_0^{1 - y/2} \int_0^{3 - 3x - 3y/2} \dd z \dd x \dd y \\
      &= \int_0^1 \int_0^{3 - 3x} \int_0^{2 - 2x - 2z/3} \dd y \dd z \dd x
      = \int_0^3 \int_0^{1 - z/3} \int_0^{2 - 2x - 2z/3} \dd y \dd x \dd z \\
      &= \int_0^2 \int_0^{3 - 3y/2} \int_0^{1 - y/2 - z/3} \dd x \dd z \dd y
      = \int_0^3 \int_0^{2 - 2z/3} \int_0^{1 - y/2 - z/3} \dd x \dd y \dd z .
    \end{aligned}
    \]

    **Check by evaluating one of them.** In the first: the inner integral is \(3 - 3x - \frac{3y}{2}\); with \(c = 1 - x\) the middle integral is \(\int_0^{2c} \left(3c - \frac{3y}{2}\right) \dd y = 6c^2 - 3c^2 = 3c^2\); and \(\int_0^1 3(1 - x)^2 \dd x = 1\). This agrees with the volume of a tetrahedron with three perpendicular edges \(1, 2, 3\): \(\frac16 \cdot 1 \cdot 2 \cdot 3 = 1\). The check script evaluates all six orders and gets \(1\) each time.

    \[
    \boxed{V = 1 \text{ (each of the six integrals above)}}
    \]
    ![The tetrahedron of Exercise 40 with vertices (0, 0, 0), (1, 0, 0), (0, 2, 0), (0, 0, 3); the slanted face 6x + 3y + 2z = 6 is blue, the faces in the coordinate planes are gray.](../figures/16-review-ex40.svg){ .figure }

### Exercise 41

**Task.** Evaluate \(\int_0^{\pi/4} \int_0^{\sec\theta} r^3 \dd r \dd \theta\) using rectangular coordinates, where \((r, \theta)\) are polar coordinates.

??? success "Solution"
    **Region in rectangular coordinates.** \(0 \le \theta \le \frac\pi4\) is the wedge between the positive \(x\)-axis (\(y = 0\)) and the line \(y = x\). The outer boundary \(r = \sec\theta\) means \(r\cos\theta = 1\), that is the line \(x = 1\). So the region is the triangle

    \[
    R = \{(x, y): 0 \le x \le 1,\ 0 \le y \le x\}
    \]

    with corners \((0, 0)\), \((1, 0)\), \((1, 1)\).

    **Integrand.** In the polar integral, \(r^3 \dd r \dd \theta = r^2 \cdot r \dd r \dd \theta = (x^2 + y^2) \dd A\), since \(dA = r \dd r \dd \theta\) and \(r^2 = x^2 + y^2\). So

    \[
    \int_0^{\pi/4} \int_0^{\sec\theta} r^3 \dd r \dd \theta = \iint_R (x^2 + y^2) \dd A = \int_0^1 \int_0^x (x^2 + y^2) \dd y \dd x .
    \]

    **Inner integral:** \(\int_0^x (x^2 + y^2) \dd y = x^3 + \frac{x^3}{3} = \frac{4x^3}{3}\).

    **Outer integral:** \(\int_0^1 \frac{4x^3}{3} \dd x = \frac13\bigl[x^4\bigr]_0^1 = \frac13\).

    \[
    \boxed{\int_0^{\pi/4} \int_0^{\sec\theta} r^3 \dd r \dd \theta = \frac13}
    \]

    *Check in polar form:* \(\int_0^{\sec\theta} r^3 \dd r = \frac{\sec^4\theta}{4}\), and with \(w = \tan\theta\), \(dw = \sec^2\theta \dd \theta\): \(\frac14\int_0^1 (1 + w^2) \dd w = \frac14 \cdot \frac43 = \frac13\).
    ![Region of Exercise 41: the triangle with corners (0, 0), (1, 0), (1, 1) between the rays theta = 0 and theta = pi/4 (dashed gray) and the line x = 1, which is r = sec(theta) (red).](../figures/16-review-ex41.svg){ .figure }

### Exercise 42

**Task.** Find the average of the square of the distance between the origin and the points of the solid paraboloid \(D = \{(x, y, z): 0 \le z \le 4 - x^2 - y^2\}\).

??? success "Solution"
    **Region.** In cylindrical coordinates \(0 \le z \le 4 - r^2\); this needs \(r \le 2\). So \(D = \{0 \le \theta \le 2\pi,\ 0 \le r \le 2,\ 0 \le z \le 4 - r^2\}\).

    **Function.** The squared distance to the origin is \(x^2 + y^2 + z^2 = r^2 + z^2\). The average is \(\frac{1}{V}\iiint_D (r^2 + z^2) \dd V\) with \(dV = r \dd z \dd r \dd \theta\).

    **Volume.**

    \[
    V = \int_0^{2\pi} \int_0^2 (4 - r^2)\, r \dd r \dd \theta = 2\pi\left[2r^2 - \frac{r^4}{4}\right]_0^2 = 2\pi(8 - 4) = 8\pi .
    \]

    **Integral of the squared distance.** Inner integral (in \(z\)):

    \[
    \int_0^{4 - r^2} (r^2 + z^2) \dd z = r^2(4 - r^2) + \frac{(4 - r^2)^3}{3} .
    \]

    Multiply by \(r\) and integrate in \(r\). First term: \(\int_0^2 (4r^3 - r^5) \dd r = 16 - \frac{64}{6} = \frac{16}{3}\). Second term: substitute \(w = 4 - r^2\), \(dw = -2r \dd r\); \(r = 0 \Rightarrow w = 4\), \(r = 2 \Rightarrow w = 0\):

    \[
    \int_0^2 \frac{(4 - r^2)^3}{3}\, r \dd r = \frac16\int_0^4 w^3 \dd w = \frac16 \cdot 64 = \frac{32}{3} .
    \]

    So \(\iiint_D (r^2 + z^2) \dd V = 2\pi\left(\frac{16}{3} + \frac{32}{3}\right) = 2\pi \cdot 16 = 32\pi\).

    **Average.**

    \[
    \boxed{\overline{x^2 + y^2 + z^2} = \frac{32\pi}{8\pi} = 4}
    \]

### Exercise 43

**Task.** Find the average \(x\)-coordinate of the points in the prism \(D = \{(x, y, z): 0 \le x \le 1,\ 0 \le y \le 3 - 3x,\ 0 \le z \le 2\}\).

??? success "Solution"
    **Volume.** This is the prism of Exercise 34: \(V = \int_0^1 \int_0^{3 - 3x} \int_0^2 \dd z \dd y \dd x = 3\).

    **Integral of \(x\).**

    \[
    \begin{aligned}
    \iiint_D x \dd V &= \int_0^1 \int_0^{3 - 3x} \int_0^2 x \dd z \dd y \dd x = \int_0^1 \int_0^{3 - 3x} 2x \dd y \dd x \\
    &= \int_0^1 2x(3 - 3x) \dd x = \bigl[3x^2 - 2x^3\bigr]_0^1 = 1 .
    \end{aligned}
    \]

    **Average.**

    \[
    \boxed{\bar x = \frac{1}{3}}
    \]

    *Check:* every cross-section \(z = \text{const}\) is the same triangle with corners \((0, 0)\), \((1, 0)\), \((0, 3)\), whose centroid has \(x = \frac{0 + 1 + 0}{3} = \frac13\).

### Exercise 44

**Task.** Evaluate \(\int_0^3 \int_0^{\sqrt{9 - x^2}} \int_0^3 (x^2 + y^2)^{3/2} \dd z \dd y \dd x\) in cylindrical coordinates.

??? success "Solution"
    **Region.** \(0 \le x \le 3\), \(0 \le y \le \sqrt{9 - x^2}\): the quarter of the disk of radius 3 in the first quadrant, that is \(0 \le r \le 3\), \(0 \le \theta \le \frac\pi2\). And \(0 \le z \le 3\).

    **Convert.** \((x^2 + y^2)^{3/2} = (r^2)^{3/2} = r^3\) (since \(r \ge 0\)) and \(dV = r \dd z \dd r \dd \theta\). By Theorem 16.6:

    \[
    \int_0^{\pi/2} \int_0^3 \int_0^3 r^3 \cdot r \dd z \dd r \dd \theta .
    \]

    **Integrate.** The integrand \(r^4\) is a product of functions of single variables over a box, so

    \[
    \left(\int_0^{\pi/2} \dd \theta\right)\left(\int_0^3 r^4 \dd r\right)\left(\int_0^3 \dd z\right) = \frac\pi2 \cdot \frac{243}{5} \cdot 3 = \frac{729\pi}{10} .
    \]

    \[
    \boxed{\frac{729\pi}{10} \approx 229.02}
    \]

### Exercise 45

**Task.** Evaluate \(\int_{-1}^1 \int_{-2}^2 \int_0^{\sqrt{1 - y^2}} \frac{1}{(1 + x^2 + y^2)^2} \dd x \dd z \dd y\) in cylindrical coordinates.

??? success "Solution"
    **Region.** \(-1 \le y \le 1\) and \(0 \le x \le \sqrt{1 - y^2}\): the right half (\(x \ge 0\)) of the unit disk in the \(xy\)-plane. And \(-2 \le z \le 2\). In cylindrical coordinates (\(x = r\cos\theta\), \(y = r\sin\theta\)):

    \[
    -\frac\pi2 \le \theta \le \frac\pi2, \qquad 0 \le r \le 1, \qquad -2 \le z \le 2 .
    \]

    **Convert.** \(1 + x^2 + y^2 = 1 + r^2\), \(dV = r \dd z \dd r \dd \theta\):

    \[
    \int_{-\pi/2}^{\pi/2} \int_0^1 \int_{-2}^2 \frac{r}{(1 + r^2)^2} \dd z \dd r \dd \theta = \pi \cdot 4 \cdot \int_0^1 \frac{r}{(1 + r^2)^2} \dd r .
    \]

    **The \(r\)-integral.** \(w = 1 + r^2\), \(dw = 2r \dd r\); \(r = 0 \Rightarrow w = 1\), \(r = 1 \Rightarrow w = 2\):

    \[
    \int_0^1 \frac{r}{(1 + r^2)^2} \dd r = \frac12\int_1^2 w^{-2} \dd w = \frac12\left(1 - \frac12\right) = \frac14 .
    \]

    \[
    \boxed{4\pi \cdot \frac14 = \pi}
    \]

### Exercise 46

**Task.** Use cylindrical coordinates to find the volume of the solid bounded by the hemisphere \(z = \sqrt{9 - x^2 - y^2}\) and the hyperboloid \(z = \sqrt{1 + x^2 + y^2}\).

??? success "Solution"
    **Where the surfaces meet.** In cylindrical coordinates: \(z = \sqrt{9 - r^2}\) and \(z = \sqrt{1 + r^2}\). Equal when \(9 - r^2 = 1 + r^2\), \(r^2 = 4\), \(r = 2\) (at \(z = \sqrt5\)).

    **Top and bottom.** For \(0 \le r < 2\): \(9 - r^2 > 1 + r^2\) (test \(r = 0\): \(9 > 1\)), so the hemisphere is on top. So

    \[
    D = \{0 \le \theta \le 2\pi,\ 0 \le r \le 2,\ \sqrt{1 + r^2} \le z \le \sqrt{9 - r^2}\} .
    \]

    **Volume.**

    \[
    V = \int_0^{2\pi} \int_0^2 \int_{\sqrt{1 + r^2}}^{\sqrt{9 - r^2}} r \dd z \dd r \dd \theta = 2\pi\int_0^2 \left(r\sqrt{9 - r^2} - r\sqrt{1 + r^2}\right) \dd r .
    \]

    First piece: \(w = 9 - r^2\), \(dw = -2r \dd r\); \(r = 0 \Rightarrow w = 9\), \(r = 2 \Rightarrow w = 5\):

    \[
    \int_0^2 r\sqrt{9 - r^2} \dd r = \frac12\int_5^9 w^{1/2} \dd w = \frac13\left(27 - 5\sqrt5\right) .
    \]

    Second piece: \(w = 1 + r^2\), \(dw = 2r \dd r\); \(r = 0 \Rightarrow w = 1\), \(r = 2 \Rightarrow w = 5\):

    \[
    \int_0^2 r\sqrt{1 + r^2} \dd r = \frac12\int_1^5 w^{1/2} \dd w = \frac13\left(5\sqrt5 - 1\right) .
    \]

    Difference: \(\frac13\left(27 - 5\sqrt5 - 5\sqrt5 + 1\right) = \frac{28 - 10\sqrt5}{3}\).

    \[
    \boxed{V = \frac{2\pi(28 - 10\sqrt5)}{3} = \frac{4\pi}{3}\left(14 - 5\sqrt5\right) \approx 11.811}
    \]
    ![The solid of Exercise 46: the hemisphere z = sqrt(9 - x^2 - y^2) on top (blue) and the hyperboloid z = sqrt(1 + x^2 + y^2) at the bottom (red), meeting over the circle r = 2 at height sqrt(5).](../figures/16-review-ex46.svg){ .figure }

### Exercise 47

**Task.** Use cylindrical coordinates to find the volume of the solid cylinder of height 4 whose base is the disk \(\{(r, \theta): 0 \le r \le 2\cos\theta\}\).

??? success "Solution"
    **Region.** \(r = 2\cos\theta\) is the circle of radius 1 centered at \((1, 0)\), traced for \(-\frac\pi2 \le \theta \le \frac\pi2\). With height 4 (from \(z = 0\) to \(z = 4\)):

    \[
    D = \{-\tfrac\pi2 \le \theta \le \tfrac\pi2,\ 0 \le r \le 2\cos\theta,\ 0 \le z \le 4\} .
    \]

    **Volume.**

    \[
    V = \int_{-\pi/2}^{\pi/2} \int_0^{2\cos\theta} \int_0^4 r \dd z \dd r \dd \theta = \int_{-\pi/2}^{\pi/2} \int_0^{2\cos\theta} 4r \dd r \dd \theta = \int_{-\pi/2}^{\pi/2} 2(2\cos\theta)^2 \dd \theta = 8\int_{-\pi/2}^{\pi/2} \cos^2\theta \dd \theta .
    \]

    With \(\cos^2\theta = \frac{1 + \cos 2\theta}{2}\): \(\int_{-\pi/2}^{\pi/2} \cos^2\theta \dd \theta = \left[\frac\theta2 + \frac{\sin 2\theta}{4}\right]_{-\pi/2}^{\pi/2} = \frac\pi2\).

    \[
    \boxed{V = 8 \cdot \frac\pi2 = 4\pi}
    \]

    *Check:* (area of base) times height \(= \pi \cdot 1^2 \cdot 4 = 4\pi\).

### Exercise 48

**Task.** Evaluate \(\int_0^{2\pi} \int_0^{\pi/2} \int_0^{2\cos\varphi} \rho^2\sin\varphi \dd \rho \dd \varphi \dd \theta\) in spherical coordinates.

??? success "Solution"
    **Region.** \(\rho \le 2\cos\varphi\) is the ball of radius 1 centered at \((0, 0, 1)\) (\(\rho^2 = 2\rho\cos\varphi\) means \(x^2 + y^2 + z^2 = 2z\)), and \(0 \le \varphi \le \frac\pi2\) covers all of it. The integrand is \(dV\), so the integral is the volume of this ball.

    **Inner integral.**

    \[
    \int_0^{2\cos\varphi} \rho^2\sin\varphi \dd \rho = \frac{(2\cos\varphi)^3}{3}\sin\varphi = \frac83\cos^3\varphi\sin\varphi .
    \]

    **Middle integral.** \(w = \cos\varphi\), \(dw = -\sin\varphi \dd \varphi\); \(\varphi = 0 \Rightarrow w = 1\), \(\varphi = \frac\pi2 \Rightarrow w = 0\):

    \[
    \frac83\int_0^{\pi/2} \cos^3\varphi\sin\varphi \dd \varphi = \frac83\int_0^1 w^3 \dd w = \frac83 \cdot \frac14 = \frac23 .
    \]

    **Outer integral.** \(\int_0^{2\pi} \frac23 \dd \theta = \frac{4\pi}{3}\).

    \[
    \boxed{\frac{4\pi}{3}}
    \]

    This is \(\frac43\pi \cdot 1^3\), the volume of the unit ball, as expected.

### Exercise 49

**Task.** Evaluate \(\int_0^\pi \int_0^{\pi/4} \int_{2\sec\varphi}^{4\sec\varphi} \rho^2\sin\varphi \dd \rho \dd \varphi \dd \theta\) in spherical coordinates.

??? success "Solution"
    **Region.** \(\rho = 2\sec\varphi\) and \(\rho = 4\sec\varphi\) are the planes \(z = 2\) and \(z = 4\); \(\varphi \le \frac\pi4\) is inside the cone \(z = \sqrt{x^2 + y^2}\); \(0 \le \theta \le \pi\) is the half \(y \ge 0\). So the integral is the volume of half of a frustum of a cone.

    **Inner integral.**

    \[
    \int_{2\sec\varphi}^{4\sec\varphi} \rho^2 \dd \rho = \frac{64\sec^3\varphi - 8\sec^3\varphi}{3} = \frac{56}{3}\sec^3\varphi ,
    \]

    so the inner integral is \(\frac{56}{3}\sec^3\varphi\sin\varphi = \frac{56}{3}\tan\varphi\sec^2\varphi\) (since \(\sec\varphi\sin\varphi = \tan\varphi\)).

    **Middle integral.** \(w = \tan\varphi\), \(dw = \sec^2\varphi \dd \varphi\); \(\varphi = 0 \Rightarrow w = 0\), \(\varphi = \frac\pi4 \Rightarrow w = 1\):

    \[
    \frac{56}{3}\int_0^1 w \dd w = \frac{56}{3}\cdot\frac12 = \frac{28}{3} .
    \]

    **Outer integral.** \(\int_0^\pi \frac{28}{3} \dd \theta = \frac{28\pi}{3}\).

    \[
    \boxed{\frac{28\pi}{3} \approx 29.32}
    \]

    *Check:* the full frustum is the cone of height 4 and radius 4 minus the cone of height 2 and radius 2: \(\frac\pi3(16 \cdot 4 - 4 \cdot 2) = \frac{56\pi}{3}\); half of it is \(\frac{28\pi}{3}\).

### Exercise 50

**Task.** Use spherical coordinates to find the volume of the solid cardioid of revolution \(D = \{(\rho, \varphi, \theta): 0 \le \rho \le (1 - \cos\varphi)/2,\ 0 \le \varphi \le \pi,\ 0 \le \theta \le 2\pi\}\).

??? success "Solution"
    **Volume** (Theorem 16.7; the limits are continuous):

    \[
    V = \int_0^{2\pi} \int_0^\pi \int_0^{(1 - \cos\varphi)/2} \rho^2\sin\varphi \dd \rho \dd \varphi \dd \theta .
    \]

    **Inner integral.**

    \[
    \int_0^{(1 - \cos\varphi)/2} \rho^2 \dd \rho = \frac13\left(\frac{1 - \cos\varphi}{2}\right)^3 = \frac{(1 - \cos\varphi)^3}{24} .
    \]

    **Middle integral.** \(w = 1 - \cos\varphi\), \(dw = \sin\varphi \dd \varphi\); \(\varphi = 0 \Rightarrow w = 0\), \(\varphi = \pi \Rightarrow w = 2\):

    \[
    \int_0^\pi \frac{(1 - \cos\varphi)^3}{24}\sin\varphi \dd \varphi = \frac{1}{24}\int_0^2 w^3 \dd w = \frac{1}{24}\cdot\frac{16}{4} = \frac16 .
    \]

    **Outer integral.** \(\int_0^{2\pi} \frac16 \dd \theta = \frac\pi3\).

    \[
    \boxed{V = \frac\pi3}
    \]

### Exercise 51

**Task.** Use spherical coordinates to find the volume of the solid rose petal of revolution \(D = \{(\rho, \varphi, \theta): 0 \le \rho \le 4\sin 2\varphi,\ 0 \le \varphi \le \pi/2,\ 0 \le \theta \le 2\pi\}\).

??? success "Solution"
    **Volume** (\(4\sin 2\varphi \ge 0\) for \(0 \le \varphi \le \frac\pi2\)):

    \[
    V = \int_0^{2\pi} \int_0^{\pi/2} \int_0^{4\sin 2\varphi} \rho^2\sin\varphi \dd \rho \dd \varphi \dd \theta .
    \]

    **Inner integral.** \(\int_0^{4\sin 2\varphi} \rho^2 \dd \rho = \frac{64}{3}\sin^3 2\varphi\). With \(\sin 2\varphi = 2\sin\varphi\cos\varphi\) we get \(\sin^3 2\varphi = 8\sin^3\varphi\cos^3\varphi\), so the inner integral times \(\sin\varphi\) is

    \[
    \frac{64}{3} \cdot 8\sin^4\varphi\cos^3\varphi = \frac{512}{3}\sin^4\varphi\cos^3\varphi .
    \]

    **Middle integral.** Write \(\cos^3\varphi = (1 - \sin^2\varphi)\cos\varphi\) and put \(w = \sin\varphi\), \(dw = \cos\varphi \dd \varphi\); \(\varphi = 0 \Rightarrow w = 0\), \(\varphi = \frac\pi2 \Rightarrow w = 1\):

    \[
    \int_0^{\pi/2} \sin^4\varphi\cos^3\varphi \dd \varphi = \int_0^1 w^4(1 - w^2) \dd w = \frac15 - \frac17 = \frac{2}{35} .
    \]

    So the middle integral is \(\frac{512}{3}\cdot\frac{2}{35} = \frac{1024}{105}\).

    **Outer integral.** \(\int_0^{2\pi} \frac{1024}{105} \dd \theta = \frac{2048\pi}{105}\).

    \[
    \boxed{V = \frac{2048\pi}{105} \approx 61.28}
    \]

### Exercise 52

**Task.** Use spherical coordinates to find the volume of the solid above the cone \(\varphi = \pi/4\) and inside the sphere \(\rho = 4\cos\varphi\).

??? success "Solution"
    **Region.** \(\rho = 4\cos\varphi\) is the sphere of radius 2 centered at \((0, 0, 2)\). "Above the cone \(\varphi = \frac\pi4\)" means closer to the positive \(z\)-axis: \(0 \le \varphi \le \frac\pi4\). For each such \(\varphi\), a ray from the origin stays inside the sphere for \(0 \le \rho \le 4\cos\varphi\). So

    \[
    D = \{0 \le \theta \le 2\pi,\ 0 \le \varphi \le \tfrac\pi4,\ 0 \le \rho \le 4\cos\varphi\} .
    \]

    **Volume.**

    \[
    V = \int_0^{2\pi} \int_0^{\pi/4} \int_0^{4\cos\varphi} \rho^2\sin\varphi \dd \rho \dd \varphi \dd \theta = 2\pi\int_0^{\pi/4} \frac{64\cos^3\varphi}{3}\sin\varphi \dd \varphi .
    \]

    **Middle integral.** \(w = \cos\varphi\), \(dw = -\sin\varphi \dd \varphi\); \(\varphi = 0 \Rightarrow w = 1\), \(\varphi = \frac\pi4 \Rightarrow w = \frac{\sqrt2}{2}\):

    \[
    \int_0^{\pi/4} \cos^3\varphi\sin\varphi \dd \varphi = \int_{\sqrt2/2}^1 w^3 \dd w = \frac14\left(1 - \frac14\right) = \frac{3}{16} ,
    \]

    because \(\left(\frac{\sqrt2}{2}\right)^4 = \frac{4}{16} = \frac14\).

    \[
    \boxed{V = 2\pi \cdot \frac{64}{3} \cdot \frac{3}{16} = 8\pi}
    \]

    *Check:* the solid is a cone of height 2 and radius 2 (the cone \(\varphi = \frac\pi4\) meets the sphere on the circle \(z = 2\), \(r = 2\)) with a half ball of radius 2 on top: \(\frac13\pi \cdot 4 \cdot 2 + \frac23\pi \cdot 8 = \frac{8\pi}{3} + \frac{16\pi}{3} = 8\pi\).

### Exercise 53

**Task.** Find the center of mass (centroid) of the constant-density plate bounded by \(y = \sin x\) and \(y = 0\) between \(x = 0\) and \(x = \pi\). Sketch the region and mark the center of mass.

??? success "Solution"
    **Region.** \(R = \{0 \le x \le \pi,\ 0 \le y \le \sin x\}\) (\(\sin x \ge 0\) there).

    **Symmetry.** \(\sin(\pi - x) = \sin x\), so \(R\) is symmetric about the line \(x = \frac\pi2\), and \(\bar x = \frac\pi2\).

    **Area.** \(A = \int_0^\pi \sin x \dd x = \bigl[-\cos x\bigr]_0^\pi = 2\).

    **Moment about the \(x\)-axis.**

    \[
    M_x = \int_0^\pi \int_0^{\sin x} y \dd y \dd x = \int_0^\pi \frac{\sin^2 x}{2} \dd x = \frac12\int_0^\pi \frac{1 - \cos 2x}{2} \dd x = \frac12 \cdot \frac\pi2 = \frac\pi4 .
    \]

    **Center of mass.** \(\bar y = \frac{M_x}{A} = \frac{\pi/4}{2} = \frac\pi8\).

    \[
    \boxed{(\bar x, \bar y) = \left(\frac\pi2, \frac\pi8\right) \approx (1.571, 0.393)}
    \]

    *Check of \(\bar x\) by integration:* \(M_y = \int_0^\pi x\sin x \dd x = \bigl[-x\cos x + \sin x\bigr]_0^\pi = \pi\), and \(\frac{\pi}{2}\) is \(M_y / A\).
    ![Plate of Exercise 53: the region under y = sin x (red) for 0 <= x <= pi, with its center of mass (pi/2, pi/8) marked by a black dot.](../figures/16-review-ex53.svg){ .figure }

### Exercise 54

**Task.** Find the center of mass (centroid) of the constant-density plate bounded by \(y = x^3\) and \(y = x^2\) between \(x = 0\) and \(x = 1\). Sketch the region and mark the center of mass.

??? success "Solution"
    **Region.** For \(0 \le x \le 1\), \(x^3 \le x^2\) (since \(x^2 - x^3 = x^2(1 - x) \ge 0\)), so \(R = \{0 \le x \le 1,\ x^3 \le y \le x^2\}\). No symmetry.

    **Area.** \(A = \int_0^1 (x^2 - x^3) \dd x = \frac13 - \frac14 = \frac{1}{12}\).

    **Moment about the \(y\)-axis.**

    \[
    M_y = \int_0^1 \int_{x^3}^{x^2} x \dd y \dd x = \int_0^1 x(x^2 - x^3) \dd x = \frac14 - \frac15 = \frac{1}{20} .
    \]

    **Moment about the \(x\)-axis.**

    \[
    M_x = \int_0^1 \int_{x^3}^{x^2} y \dd y \dd x = \int_0^1 \frac{x^4 - x^6}{2} \dd x = \frac12\left(\frac15 - \frac17\right) = \frac12 \cdot \frac{2}{35} = \frac{1}{35} .
    \]

    **Center of mass.** \(\bar x = \frac{1/20}{1/12} = \frac{12}{20} = \frac35\), \(\bar y = \frac{1/35}{1/12} = \frac{12}{35}\).

    \[
    \boxed{(\bar x, \bar y) = \left(\frac35, \frac{12}{35}\right) \approx (0.600, 0.343)}
    \]
    ![Plate of Exercise 54: the thin region between y = x^2 (top, red) and y = x^3 (bottom, blue) for 0 <= x <= 1, with its center of mass (3/5, 12/35) marked by a black dot.](../figures/16-review-ex54.svg){ .figure }

### Exercise 55

**Task.** Find the center of mass (centroid) of the constant-density half-annulus \(\{(r, \theta): 2 \le r \le 4,\ 0 \le \theta \le \pi\}\). Sketch the region and mark the center of mass.

??? success "Solution"
    **Symmetry.** The region is symmetric about the \(y\)-axis (\(\theta \to \pi - \theta\) keeps it), so \(\bar x = 0\).

    **Area.** Half of the annulus: \(A = \frac12\pi(4^2 - 2^2) = 6\pi\). As an integral: \(\int_0^\pi \int_2^4 r \dd r \dd \theta = \pi \cdot \frac{16 - 4}{2} = 6\pi\).

    **Moment about the \(x\)-axis.** With \(y = r\sin\theta\) and \(dA = r \dd r \dd \theta\):

    \[
    M_x = \int_0^\pi \int_2^4 r\sin\theta \cdot r \dd r \dd \theta = \left(\int_0^\pi \sin\theta \dd \theta\right)\left(\int_2^4 r^2 \dd r\right) = 2 \cdot \frac{64 - 8}{3} = \frac{112}{3} .
    \]

    **Center of mass.**

    \[
    \boxed{(\bar x, \bar y) = \left(0, \frac{112/3}{6\pi}\right) = \left(0, \frac{56}{9\pi}\right) \approx (0, 1.981)}
    \]

    Note that the center of mass, at distance \(1.98 < 2\) from the origin, lies in the hole: it does not have to be a point of the plate.
    ![Plate of Exercise 55: the upper half of the annulus 2 <= r <= 4 (outer circle red, inner circle blue), with its center of mass (0, 56/(9 pi)) marked by a black dot just inside the hole.](../figures/16-review-ex55.svg){ .figure }

### Exercise 56

**Task.** Find the center of mass (centroid) of the constant-density plate bounded by \(y = x^2\) and \(y = a^2 - x^2\), where \(a > 0\). Sketch the region and mark the center of mass.

??? success "Solution"
    **Region.** \(x^2 = a^2 - x^2\) gives \(x^2 = \frac{a^2}{2}\), \(x = \pm\frac{a}{\sqrt2}\). At \(x = 0\): \(a^2 > 0\), so \(y = a^2 - x^2\) is on top. Write \(c = \frac{a}{\sqrt2}\): \(R = \{-c \le x \le c,\ x^2 \le y \le a^2 - x^2\}\).

    **Symmetry.** Both curves are even in \(x\), so \(R\) is symmetric about the \(y\)-axis and \(\bar x = 0\).

    **Area.**

    \[
    A = \int_{-c}^c (a^2 - 2x^2) \dd x = 2\left[a^2 x - \frac{2x^3}{3}\right]_0^c = 2\left(a^2 c - \frac{2c^3}{3}\right) .
    \]

    Since \(c^2 = \frac{a^2}{2}\), \(\frac{2c^3}{3} = \frac{2c \cdot c^2}{3} = \frac{a^2 c}{3}\), so \(A = 2 \cdot \frac{2a^2 c}{3} = \frac{4a^2 c}{3} = \frac{4a^3}{3\sqrt2} = \frac{2\sqrt2\, a^3}{3}\).

    **Moment about the \(x\)-axis.**

    \[
    M_x = \int_{-c}^c \int_{x^2}^{a^2 - x^2} y \dd y \dd x = \int_{-c}^c \frac{(a^2 - x^2)^2 - x^4}{2} \dd x .
    \]

    Expand: \((a^2 - x^2)^2 - x^4 = a^4 - 2a^2x^2 = a^2(a^2 - 2x^2)\). So

    \[
    M_x = \frac{a^2}{2}\int_{-c}^c (a^2 - 2x^2) \dd x = \frac{a^2}{2}A .
    \]

    **Center of mass.** \(\bar y = \frac{M_x}{A} = \frac{a^2}{2}\).

    \[
    \boxed{(\bar x, \bar y) = \left(0, \frac{a^2}{2}\right)}
    \]

    (The region is also symmetric about the line \(y = \frac{a^2}{2}\): the map \(y \to a^2 - y\) swaps the two parabolas. This is a second reason for \(\bar y = \frac{a^2}{2}\).)
    ![Plate of Exercise 56, drawn for a = 2: between y = x^2 (bottom, blue) and y = 4 - x^2 (top, red), meeting at (-sqrt(2), 2) and (sqrt(2), 2); the center of mass (0, a^2/2) = (0, 2) is the black dot.](../figures/16-review-ex56.svg){ .figure }

### Exercise 57

**Task.** Find the center of mass of the constant-density paraboloid bowl bounded by \(z = x^2 + y^2\) and \(z = 36\).

??? success "Solution"
    **Region.** In cylindrical coordinates \(r^2 \le z \le 36\); this needs \(r \le 6\). So \(D = \{0 \le \theta \le 2\pi,\ 0 \le r \le 6,\ r^2 \le z \le 36\}\).

    **Symmetry.** \(D\) is unchanged by \(x \to -x\) and by \(y \to -y\), so \(\bar x = \bar y = 0\).

    **Volume.**

    \[
    V = \int_0^{2\pi} \int_0^6 \int_{r^2}^{36} r \dd z \dd r \dd \theta = 2\pi\int_0^6 (36r - r^3) \dd r = 2\pi\left(18 \cdot 36 - \frac{6^4}{4}\right) = 2\pi(648 - 324) = 648\pi .
    \]

    **Moment about the \(xy\)-plane.**

    \[
    \begin{aligned}
    M_{xy} &= \int_0^{2\pi} \int_0^6 \int_{r^2}^{36} z\, r \dd z \dd r \dd \theta = 2\pi\int_0^6 \frac{36^2 - r^4}{2}\, r \dd r = \pi\int_0^6 (1296\, r - r^5) \dd r \\
    &= \pi\left(1296 \cdot \frac{36}{2} - \frac{6^6}{6}\right) = \pi(23328 - 7776) = 15552\pi .
    \end{aligned}
    \]

    **Center of mass.** \(\bar z = \frac{15552\pi}{648\pi} = 24\).

    \[
    \boxed{(\bar x, \bar y, \bar z) = (0, 0, 24)}
    \]

    (The center is two thirds of the way up the axis; for a solid paraboloid with its vertex at the bottom the center of mass is at \(\frac23\) of the height.)

### Exercise 58

**Task.** Find the center of mass of the constant-density tetrahedron bounded by \(z = 4 - x - 2y\) and the coordinate planes.

??? success "Solution"
    **Region.** The plane meets the axes at \((4, 0, 0)\), \((0, 2, 0)\), \((0, 0, 4)\). The shadow is the triangle \(0 \le x \le 4\), \(0 \le y \le \frac{4 - x}{2}\) (from \(4 - x - 2y = 0\)), and \(0 \le z \le 4 - x - 2y\). Write \(b = \frac{4 - x}{2}\), so \(4 - x - 2y = 2b - 2y = 2(b - y)\). There is no symmetry to use.

    **Volume.**

    \[
    V = \int_0^4 \int_0^b 2(b - y) \dd y \dd x = \int_0^4 b^2 \dd x = \int_0^4 \frac{(4 - x)^2}{4} \dd x = \frac14\cdot\frac{64}{3} = \frac{16}{3} .
    \]

    (Inner: \(\int_0^b 2(b - y) \dd y = 2b^2 - b^2 = b^2\). For the outer, \(\int_0^4 (4 - x)^2 \dd x = \left[-\frac{(4 - x)^3}{3}\right]_0^4 = \frac{64}{3}\).)

    **Moment \(M_{yz} = \iiint x \dd V\).**

    \[
    \begin{aligned}
    M_{yz} &= \int_0^4 x\, b^2 \dd x = \frac14\int_0^4 x(4 - x)^2 \dd x = \frac14\int_0^4 (16x - 8x^2 + x^3) \dd x \\
    &= \frac14\left(128 - \frac{512}{3} + 64\right) = \frac14 \cdot \frac{64}{3} = \frac{16}{3} .
    \end{aligned}
    \]

    **Moment \(M_{xz} = \iiint y \dd V\).** Inner part: \(\int_0^b 2y(b - y) \dd y = b^3 - \frac{2b^3}{3} = \frac{b^3}{3}\). Then

    \[
    M_{xz} = \int_0^4 \frac{(4 - x)^3}{24} \dd x = \frac{1}{24}\cdot\frac{4^4}{4} = \frac{64}{24} = \frac83 .
    \]

    **Moment \(M_{xy} = \iiint z \dd V\).** Inner part (in \(z\)): \(\int_0^{2(b - y)} z \dd z = 2(b - y)^2\); then \(\int_0^b 2(b - y)^2 \dd y = \frac{2b^3}{3}\). So

    \[
    M_{xy} = \int_0^4 \frac{2}{3}\cdot\frac{(4 - x)^3}{8} \dd x = \frac{1}{12}\cdot 64 = \frac{16}{3} .
    \]

    **Center of mass.** \(\bar x = \frac{16/3}{16/3} = 1\), \(\bar y = \frac{8/3}{16/3} = \frac12\), \(\bar z = \frac{16/3}{16/3} = 1\).

    \[
    \boxed{(\bar x, \bar y, \bar z) = \left(1, \frac12, 1\right)}
    \]

    *Check:* the centroid of a tetrahedron is the average of its vertices: \(\frac14\bigl((0, 0, 0) + (4, 0, 0) + (0, 2, 0) + (0, 0, 4)\bigr) = \left(1, \frac12, 1\right)\).

### Exercise 59

**Task.** Find the center of mass of the upper half of the ball \(\{(\rho, \varphi, \theta): 0 \le \rho \le 16,\ 0 \le \varphi \le \pi/2,\ 0 \le \theta \le 2\pi\}\) with density \(f(\rho, \varphi, \theta) = 1 + \rho/4\).

??? success "Solution"
    (The density is called \(f\) so that \(\rho\) stays the spherical coordinate.)

    **Symmetry.** The half ball and the density (which depends only on \(\rho\)) are unchanged by \(x \to -x\) and \(y \to -y\), so \(\bar x = \bar y = 0\).

    **Mass.**

    \[
    m = \int_0^{2\pi} \int_0^{\pi/2} \int_0^{16} \left(1 + \frac\rho4\right)\rho^2\sin\varphi \dd \rho \dd \varphi \dd \theta = 2\pi \cdot \left(\int_0^{\pi/2} \sin\varphi \dd \varphi\right) \cdot \left[\frac{\rho^3}{3} + \frac{\rho^4}{16}\right]_0^{16} .
    \]

    \(\int_0^{\pi/2} \sin\varphi \dd \varphi = 1\); \(\frac{16^3}{3} + \frac{16^4}{16} = \frac{4096}{3} + 4096 = \frac{16384}{3}\). So \(m = \frac{32768\pi}{3}\).

    **Moment about the \(xy\)-plane.** \(z = \rho\cos\varphi\):

    \[
    M_{xy} = \int_0^{2\pi} \int_0^{\pi/2} \int_0^{16} \rho\cos\varphi\left(1 + \frac\rho4\right)\rho^2\sin\varphi \dd \rho \dd \varphi \dd \theta = 2\pi\left(\int_0^{\pi/2} \sin\varphi\cos\varphi \dd \varphi\right)\left[\frac{\rho^4}{4} + \frac{\rho^5}{20}\right]_0^{16} .
    \]

    \(\int_0^{\pi/2} \sin\varphi\cos\varphi \dd \varphi = \left[\frac{\sin^2\varphi}{2}\right]_0^{\pi/2} = \frac12\); \(\frac{16^4}{4} + \frac{16^5}{20} = 16384 + \frac{1048576}{20} = 16384 + \frac{262144}{5} = \frac{344064}{5}\). So \(M_{xy} = 2\pi \cdot \frac12 \cdot \frac{344064}{5} = \frac{344064\pi}{5}\).

    **Center of mass.**

    \[
    \bar z = \frac{344064\pi/5}{32768\pi/3} = \frac{344064 \cdot 3}{5 \cdot 32768} = \frac{1032192}{163840} = \frac{63}{10} .
    \]

    \[
    \boxed{(\bar x, \bar y, \bar z) = \left(0, 0, \frac{63}{10}\right)}
    \]

    *Comparison:* for constant density the half ball of radius 16 has \(\bar z = \frac38 \cdot 16 = 6\). The density grows with \(\rho\), giving more weight to the outer part, which is higher on average, so \(\bar z = 6.3 > 6\) is reasonable.

### Exercise 60

**Task.** Find the center of mass of the cube in the first octant bounded by the planes \(x = 2\), \(y = 2\), \(z = 2\), with density \(\rho(x, y, z) = 1 + x + y + z\).

??? success "Solution"
    **Symmetry.** The cube \([0, 2]^3\) and the density are unchanged by any exchange of the variables (for example \(x \leftrightarrow y\)), so \(\bar x = \bar y = \bar z\). It is enough to find \(m\) and \(M_{yz}\).

    **Basic integrals over the cube.** Each one-variable integral is over \([0, 2]\): \(\int_0^2 \dd t = 2\), \(\int_0^2 t \dd t = 2\), \(\int_0^2 t^2 \dd t = \frac83\). By Fubini over a box, products split:

    \[
    \iiint 1 \dd V = 8, \qquad \iiint x \dd V = 2 \cdot 2 \cdot 2 = 8,
    \]

    \[
    \iiint x^2 \dd V = \frac83 \cdot 2 \cdot 2 = \frac{32}{3}, \qquad \iiint xy \dd V = 2 \cdot 2 \cdot 2 = 8 .
    \]

    The same values hold with \(y\) or \(z\) in place of \(x\).

    **Mass.**

    \[
    m = \iiint (1 + x + y + z) \dd V = 8 + 8 + 8 + 8 = 32 .
    \]

    **Moment \(M_{yz}\).**

    \[
    \begin{aligned}
    M_{yz} &= \iiint x(1 + x + y + z) \dd V = \iiint x \dd V + \iiint x^2 \dd V + \iiint xy \dd V + \iiint xz \dd V \\
    &= 8 + \frac{32}{3} + 8 + 8 = \frac{104}{3} .
    \end{aligned}
    \]

    **Center of mass.** \(\bar x = \frac{104/3}{32} = \frac{104}{96} = \frac{13}{12}\).

    \[
    \boxed{(\bar x, \bar y, \bar z) = \left(\frac{13}{12}, \frac{13}{12}, \frac{13}{12}\right)}
    \]

    The point is slightly beyond the center \((1, 1, 1)\) of the cube, toward the corner \((2, 2, 2)\) where the density is largest.

### Exercise 61

**Task.** A solid is bounded by a paraboloid and a circular base of radius \(R\); its height is \(h\). Assuming constant density, how far from the base is the center of mass?

??? success "Solution"
    **Set up.** Put the base in the \(xy\)-plane with its center at the origin and the vertex at \((0, 0, h)\). A paraboloid with this vertex that passes through the base circle \(r = R\), \(z = 0\) is

    \[
    z = h\left(1 - \frac{r^2}{R^2}\right) .
    \]

    So \(D = \{0 \le \theta \le 2\pi,\ 0 \le r \le R,\ 0 \le z \le h(1 - r^2/R^2)\}\).

    **Symmetry.** \(D\) is symmetric about the \(z\)-axis, so the center of mass is on the axis: \(\bar x = \bar y = 0\), and the distance from the base is \(\bar z\).

    **Volume.** Substitute \(w = 1 - \frac{r^2}{R^2}\), \(dw = -\frac{2r}{R^2} \dd r\), so \(r \dd r = -\frac{R^2}{2} dw\); \(r = 0 \Rightarrow w = 1\), \(r = R \Rightarrow w = 0\):

    \[
    V = 2\pi\int_0^R h\left(1 - \frac{r^2}{R^2}\right) r \dd r = 2\pi h \cdot \frac{R^2}{2}\int_0^1 w \dd w = \frac{\pi R^2 h}{2} .
    \]

    **Moment.**

    \[
    M_{xy} = 2\pi\int_0^R \int_0^{h(1 - r^2/R^2)} z \dd z\, r \dd r = 2\pi\int_0^R \frac{h^2}{2}\left(1 - \frac{r^2}{R^2}\right)^2 r \dd r = \pi h^2 \cdot \frac{R^2}{2}\int_0^1 w^2 \dd w = \frac{\pi R^2 h^2}{6} .
    \]

    **Center of mass.** \(\bar z = \frac{\pi R^2 h^2/6}{\pi R^2 h/2} = \frac h3\).

    \[
    \boxed{\text{The center of mass is } \frac h3 \text{ above the base (on the axis).}}
    \]

    (This agrees with Exercise 57 turned upside down: there the vertex was at the bottom, \(z = 0\), and the base at height 36; the center was at \(z = 24\), that is \(\frac{36}{3} = 12\) below the base.)

### Exercise 62

**Task.** Let \(R\) be the region enclosed by an equilateral triangle with sides of length \(s\). What is the perpendicular distance between the center of mass of \(R\) (constant density) and the edges of \(R\)?

??? success "Solution"
    **Set up.** Put one side on the \(x\)-axis from \(\left(-\frac s2, 0\right)\) to \(\left(\frac s2, 0\right)\). The height is \(H = \frac{\sqrt3}{2}s\), so the third corner is \((0, H)\). At height \(y\) the triangle is a horizontal segment of length \(s\left(1 - \frac yH\right)\) (it shrinks linearly from \(s\) at \(y = 0\) to \(0\) at \(y = H\)).

    **Symmetry.** The triangle is symmetric about the \(y\)-axis, so \(\bar x = 0\).

    **Area.** \(A = \frac12 sH\).

    **Moment about the \(x\)-axis** (integrate over horizontal slices; the inner \(x\)-integral of \(1\) is the length of the slice):

    \[
    M_x = \int_0^H y \cdot s\left(1 - \frac yH\right) \dd y = s\left(\frac{H^2}{2} - \frac{H^2}{3}\right) = \frac{sH^2}{6} .
    \]

    **Center of mass.** \(\bar y = \frac{sH^2/6}{sH/2} = \frac H3 = \frac{\sqrt3}{6}s\). This is the distance from the center of mass to the bottom edge.

    **The other edges.** A rotation by \(120^\circ\) about the center of mass moves the triangle onto itself and each edge onto the next one (the center of mass lies on all three lines of symmetry, so it is the center of the rotation). So the distance to every edge is the same.

    \[
    \boxed{\text{distance to each edge} = \frac{\sqrt3}{6}s = \frac{s}{2\sqrt3} \approx 0.2887\,s}
    \]
    ![The equilateral triangle of Exercise 62, drawn for s = 2, with corners (-1, 0), (1, 0), (0, sqrt(3)); its center of mass (black dot) at (0, sqrt(3)/3) and the perpendicular distances to the three edges (dashed green).](../figures/16-review-ex62.svg){ .figure }

### Exercise 63

**Task.** A sector of a circle in the first quadrant is bounded by the \(x\)-axis, the line \(y = x\) and the circle \(x^2 + y^2 = a^2\). Assuming constant density, what are the coordinates of the center of mass?

??? success "Solution"
    **Region.** In polar coordinates \(R = \{0 \le \theta \le \frac\pi4,\ 0 \le r \le a\}\).

    **Area.** \(A = \frac{\pi/4}{2\pi}\cdot\pi a^2 = \frac{\pi a^2}{8}\) (as an integral: \(\int_0^{\pi/4} \int_0^a r \dd r \dd \theta = \frac\pi4 \cdot \frac{a^2}{2}\)).

    **Moments.** With \(x = r\cos\theta\), \(y = r\sin\theta\), \(dA = r \dd r \dd \theta\), and \(\int_0^a r^2 \dd r = \frac{a^3}{3}\):

    \[
    M_y = \int_0^{\pi/4} \int_0^a r^2\cos\theta \dd r \dd \theta = \frac{a^3}{3}\bigl[\sin\theta\bigr]_0^{\pi/4} = \frac{a^3}{3}\cdot\frac{\sqrt2}{2} = \frac{\sqrt2\, a^3}{6} ,
    \]

    \[
    M_x = \int_0^{\pi/4} \int_0^a r^2\sin\theta \dd r \dd \theta = \frac{a^3}{3}\bigl[-\cos\theta\bigr]_0^{\pi/4} = \frac{a^3}{3}\left(1 - \frac{\sqrt2}{2}\right) = \frac{(2 - \sqrt2)a^3}{6} .
    \]

    **Center of mass.**

    \[
    \bar x = \frac{\sqrt2\, a^3/6}{\pi a^2/8} = \frac{8\sqrt2\, a}{6\pi} = \frac{4\sqrt2\, a}{3\pi}, \qquad \bar y = \frac{(2 - \sqrt2)a^3/6}{\pi a^2/8} = \frac{4(2 - \sqrt2)a}{3\pi} .
    \]

    \[
    \boxed{(\bar x, \bar y) = \left(\frac{4\sqrt2\, a}{3\pi}, \frac{4(2 - \sqrt2)\, a}{3\pi}\right) \approx (0.6002\,a,\ 0.2486\,a)}
    \]

    *Check:* the sector is symmetric about its bisector \(\theta = \frac\pi8\), so the center of mass must lie on it: \(\frac{\bar y}{\bar x} = \frac{2 - \sqrt2}{\sqrt2} = \sqrt2 - 1 = \tan\frac\pi8\).
    ![The sector of Exercise 63, drawn for a = 1: between the x-axis, the line y = x and the circle (red); its center of mass (black dot) lies on the bisector theta = pi/8 (dashed gray).](../figures/16-review-ex63.svg){ .figure }

### Exercise 64

**Task.** An ice cream cone is bounded above by the sphere \(x^2 + y^2 + z^2 = a^2\) and below by the upper half of the cone \(z^2 = x^2 + y^2\). Assuming constant density, what are the coordinates of the center of mass?

??? success "Solution"
    **Region.** The upper cone \(z = \sqrt{x^2 + y^2}\) is \(\varphi = \frac\pi4\); the sphere is \(\rho = a\). The solid is \(D = \{0 \le \theta \le 2\pi,\ 0 \le \varphi \le \frac\pi4,\ 0 \le \rho \le a\}\).

    **Symmetry.** \(D\) is symmetric about the \(z\)-axis, so \(\bar x = \bar y = 0\).

    **Volume.**

    \[
    V = \int_0^{2\pi} \int_0^{\pi/4} \int_0^a \rho^2\sin\varphi \dd \rho \dd \varphi \dd \theta = 2\pi \cdot \bigl[-\cos\varphi\bigr]_0^{\pi/4} \cdot \frac{a^3}{3} = 2\pi\left(1 - \frac{\sqrt2}{2}\right)\frac{a^3}{3} = \frac{\pi(2 - \sqrt2)a^3}{3} .
    \]

    **Moment.** \(z = \rho\cos\varphi\):

    \[
    M_{xy} = \int_0^{2\pi} \int_0^{\pi/4} \int_0^a \rho^3\cos\varphi\sin\varphi \dd \rho \dd \varphi \dd \theta = 2\pi \cdot \left[\frac{\sin^2\varphi}{2}\right]_0^{\pi/4} \cdot \frac{a^4}{4} = 2\pi \cdot \frac14 \cdot \frac{a^4}{4} = \frac{\pi a^4}{8} .
    \]

    (\(\sin^2\frac\pi4 = \frac12\), so the bracket is \(\frac14\).)

    **Center of mass.**

    \[
    \bar z = \frac{\pi a^4/8}{\pi(2 - \sqrt2)a^3/3} = \frac{3a}{8(2 - \sqrt2)} = \frac{3a(2 + \sqrt2)}{8(4 - 2)} = \frac{3(2 + \sqrt2)a}{16} .
    \]

    \[
    \boxed{(\bar x, \bar y, \bar z) = \left(0, 0, \frac{3(2 + \sqrt2)}{16}a\right) \approx (0, 0, 0.6402\,a)}
    \]
    ![Cross-section of the ice cream cone of Exercise 64 in the xz-plane, drawn for a = 1: inside the circle of radius 1 (red) and above the lines z = |x| (blue); the center of mass (0, 0, 0.640) is the black dot on the z-axis.](../figures/16-review-ex64.svg){ .figure }

### Exercise 65

**Task.** A cake is a solid cone of radius 4 and height 2 with its base on the \(xy\)-plane. A wedge is cut out by two vertical slices from the axis of the cone outward, separated by an angle of \(Q\) radians, \(0 < Q < 2\pi\). (a) Use a double integral to find the volume of the slice for \(Q = \pi/4\), and check with geometry. (b) Do the same for any \(Q\) with \(0 < Q < 2\pi\).

??? success "Solution"
    **Set up.** Put the axis of the cone on the \(z\)-axis. The top surface of the cake goes from height 2 at the axis (\(r = 0\)) down to height 0 at the edge (\(r = 4\)), linearly in \(r\):

    \[
    z = 2 - \frac r2, \qquad 0 \le r \le 4 .
    \]

    The slice lies over the sector \(0 \le \theta \le Q\), \(0 \le r \le 4\) (the first cut along \(\theta = 0\), the second along \(\theta = Q\)), between \(z = 0\) and \(z = 2 - \frac r2 \ge 0\). Its volume is the double integral of the height over the sector, in polar coordinates (Theorem 16.3).

    **(b) Any \(Q\)** (done first, since (a) is a special case).

    \[
    V(Q) = \int_0^Q \int_0^4 \left(2 - \frac r2\right) r \dd r \dd \theta = Q\int_0^4 \left(2r - \frac{r^2}{2}\right) \dd r = Q\left[r^2 - \frac{r^3}{6}\right]_0^4 = Q\left(16 - \frac{64}{6}\right) = \frac{16Q}{3} .
    \]

    *Geometry check.* The whole cake has volume \(\frac13\pi r^2 h = \frac13\pi \cdot 16 \cdot 2 = \frac{32\pi}{3}\). The slice is the fraction \(\frac{Q}{2\pi}\) of it, because every sector of the same angle is congruent: \(\frac{Q}{2\pi}\cdot\frac{32\pi}{3} = \frac{16Q}{3}\). The two answers agree.

    \[
    \boxed{V(Q) = \frac{16Q}{3}}
    \]

    **(a) \(Q = \frac\pi4\).**

    \[
    \boxed{V = \frac{16}{3}\cdot\frac\pi4 = \frac{4\pi}{3} \approx 4.19}
    \]

    *Geometry check:* \(\frac{\pi/4}{2\pi} = \frac18\) of the cake, \(\frac18 \cdot \frac{32\pi}{3} = \frac{4\pi}{3}\).
    ![Top view of the cake of Exercise 65: the base disk of radius 4 (gray outline) and the sector 0 <= theta <= Q under the slice (light blue, red edges), drawn for Q = pi/4.](../figures/16-review-ex65.svg){ .figure }

### Exercise 66

**Task.** A spherical fish tank of radius 1 ft is filled with water to a level 6 in below the top of the tank. (a) Find the volume and the weight of the water (weight density of water about 62.5 lb/ft³). (b) How much additional water must be added to fill the tank completely?

??? success "Solution"
    **Set up.** Put the center of the tank at the origin, so the tank is \(x^2 + y^2 + z^2 \le 1\) (in feet), with the top at \(z = 1\) and the bottom at \(z = -1\). Six inches is \(\frac12\) ft, so the water surface is at \(z = 1 - \frac12 = \frac12\). The water fills

    \[
    W = \{x^2 + y^2 + z^2 \le 1,\ -1 \le z \le \tfrac12\} .
    \]

    In cylindrical coordinates, at height \(z\) the water is the disk \(0 \le r \le \sqrt{1 - z^2}\). So use the order \(dr \dd \theta \dd z\) (Theorem 16.6):

    \[
    V = \int_{-1}^{1/2} \int_0^{2\pi} \int_0^{\sqrt{1 - z^2}} r \dd r \dd \theta \dd z .
    \]

    **(a) Inner integrals.** \(\int_0^{\sqrt{1 - z^2}} r \dd r = \frac{1 - z^2}{2}\), and \(\int_0^{2\pi} \frac{1 - z^2}{2} \dd \theta = \pi(1 - z^2)\) (the area of the circular cross-section).

    **Outer integral.**

    \[
    \begin{aligned}
    V &= \pi\int_{-1}^{1/2} (1 - z^2) \dd z = \pi\left[z - \frac{z^3}{3}\right]_{-1}^{1/2} = \pi\left[\left(\frac12 - \frac{1}{24}\right) - \left(-1 + \frac13\right)\right] \\
    &= \pi\left(\frac{11}{24} + \frac{16}{24}\right) = \frac{27\pi}{24} = \frac{9\pi}{8} .
    \end{aligned}
    \]

    **Weight.** \(62.5 \cdot \frac{9\pi}{8} = \frac{562.5\pi}{8} \approx 220.9\) lb.

    \[
    \boxed{V = \frac{9\pi}{8} \approx 3.534 \text{ ft}^3, \qquad \text{weight} \approx 220.9 \text{ lb}}
    \]

    **(b)** The full tank holds \(\frac43\pi \cdot 1^3 = \frac{4\pi}{3}\) ft³. The missing water is

    \[
    \frac{4\pi}{3} - \frac{9\pi}{8} = \frac{32\pi - 27\pi}{24} = \frac{5\pi}{24} .
    \]

    \[
    \boxed{\frac{5\pi}{24} \approx 0.654 \text{ ft}^3 \text{ of water (about } 40.9 \text{ lb) must be added}}
    \]

    *Check* with the same integral over the empty part: \(\pi\int_{1/2}^1 (1 - z^2) \dd z = \pi\left[\left(1 - \frac13\right) - \left(\frac12 - \frac{1}{24}\right)\right] = \pi\left(\frac{16}{24} - \frac{11}{24}\right) = \frac{5\pi}{24}\).
    ![Cross-section of the fish tank of Exercise 66 through its center: the circle of radius 1 ft (red) with the water (light blue) up to the level z = 1/2 (dashed blue), 6 inches below the top.](../figures/16-review-ex66.svg){ .figure }

### Method for Exercises 67–70

The unit square \(S = \{0 \le u \le 1,\ 0 \le v \le 1\}\) has four sides: \(v = 0\) (bottom), \(u = 1\) (right), \(v = 1\) (top) and \(u = 0\) (left). Each transformation below is linear (plus a constant shift in 70) with a nonzero determinant, so it sends segments to segments. The image of \(S\) is therefore the quadrilateral whose corners are the images of \((0, 0)\), \((1, 0)\), \((1, 1)\), \((0, 1)\). To describe the image by inequalities, solve for \(u\) and \(v\) in terms of \(x\) and \(y\) and put them into \(0 \le u \le 1\), \(0 \le v \le 1\). In the figures, each side of \(S\) and its image have the same color.

### Exercise 67

**Task.** Find the image of the unit square \(S = \{(u, v): 0 \le u \le 1,\ 0 \le v \le 1\}\) under \(T: x = v,\ y = u\).

??? success "Solution"
    **Corners.** \(T(0, 0) = (0, 0)\), \(T(1, 0) = (0, 1)\), \(T(1, 1) = (1, 1)\), \(T(0, 1) = (1, 0)\).

    **Sides.** \(v = 0\) goes to \(x = 0\), \(0 \le y \le 1\) (the left side); \(u = 1\) goes to \(y = 1\) (the top); \(v = 1\) goes to \(x = 1\) (the right side); \(u = 0\) goes to \(y = 0\) (the bottom).

    **Inequalities.** \(u = y\), \(v = x\), so \(0 \le u \le 1\), \(0 \le v \le 1\) become \(0 \le y \le 1\), \(0 \le x \le 1\).

    \[
    \boxed{T(S) = \{(x, y): 0 \le x \le 1,\ 0 \le y \le 1\}}
    \]

    the unit square again (\(T\) is the reflection in the line \(y = x\), which maps this square onto itself).
    ![Exercise 67: the unit square S in the uv-plane (left) and its image under x = v, y = u (right), again the unit square; the side v = 0 (red) goes to the left side x = 0, u = 1 (blue) to the top, v = 1 (green) to the right side, u = 0 (orange) to the bottom.](../figures/16-review-ex67.svg){ .figure }

### Exercise 68

**Task.** Find the image of the unit square \(S = \{(u, v): 0 \le u \le 1,\ 0 \le v \le 1\}\) under \(T: x = -v,\ y = u\).

??? success "Solution"
    **Corners.** \(T(0, 0) = (0, 0)\), \(T(1, 0) = (0, 1)\), \(T(1, 1) = (-1, 1)\), \(T(0, 1) = (-1, 0)\).

    **Sides.** \(v = 0\) goes to \(x = 0\), \(0 \le y \le 1\); \(u = 1\) goes to \(y = 1\), \(-1 \le x \le 0\); \(v = 1\) goes to \(x = -1\); \(u = 0\) goes to \(y = 0\), \(-1 \le x \le 0\).

    **Inequalities.** \(u = y\), \(v = -x\): \(0 \le y \le 1\) and \(0 \le -x \le 1\), that is \(-1 \le x \le 0\).

    \[
    \boxed{T(S) = \{(x, y): -1 \le x \le 0,\ 0 \le y \le 1\}}
    \]

    (\(T\) is the rotation by \(90^\circ\) counterclockwise.)
    ![Exercise 68: the unit square S (left) and its image under x = -v, y = u (right), the square -1 <= x <= 0, 0 <= y <= 1; colors of the sides match.](../figures/16-review-ex68.svg){ .figure }

### Exercise 69

**Task.** Find the image of the unit square \(S = \{(u, v): 0 \le u \le 1,\ 0 \le v \le 1\}\) under \(T: x = 3u + v,\ y = u + 3v\).

??? success "Solution"
    **Corners.** \(T(0, 0) = (0, 0)\), \(T(1, 0) = (3, 1)\), \(T(1, 1) = (4, 4)\), \(T(0, 1) = (1, 3)\).

    **Sides.** \(v = 0\): \((3u, u)\), the segment from \((0, 0)\) to \((3, 1)\) on the line \(y = \frac x3\). \(u = 1\): \((3 + v, 1 + 3v)\), from \((3, 1)\) to \((4, 4)\). \(v = 1\): \((3u + 1, u + 3)\), from \((1, 3)\) to \((4, 4)\). \(u = 0\): \((v, 3v)\), from \((0, 0)\) to \((1, 3)\) on the line \(y = 3x\). The image is a parallelogram (opposite sides are parallel: \(\ang{3, 1}\) and \(\ang{1, 3}\)).

    **Inequalities.** Solve \(x = 3u + v\), \(y = u + 3v\): \(3x - y = 8u\) and \(3y - x = 8v\), so \(u = \frac{3x - y}{8}\), \(v = \frac{3y - x}{8}\). Then

    \[
    \boxed{T(S) = \{(x, y): 0 \le 3x - y \le 8,\ 0 \le 3y - x \le 8\}}
    \]

    the parallelogram with corners \((0, 0)\), \((3, 1)\), \((4, 4)\), \((1, 3)\). (Its area is \(\norm{J} = \norm{3 \cdot 3 - 1 \cdot 1} = 8\) times the area of \(S\), that is 8.)
    ![Exercise 69: the unit square S (left) and its image under x = 3u + v, y = u + 3v (right), the parallelogram with corners (0, 0), (3, 1), (4, 4), (1, 3); colors of the sides match.](../figures/16-review-ex69.svg){ .figure }

### Exercise 70

**Task.** Find the image of the unit square \(S = \{(u, v): 0 \le u \le 1,\ 0 \le v \le 1\}\) under \(T: x = u,\ y = 2v + 2\).

??? success "Solution"
    **Corners.** \(T(0, 0) = (0, 2)\), \(T(1, 0) = (1, 2)\), \(T(1, 1) = (1, 4)\), \(T(0, 1) = (0, 4)\).

    **Inequalities.** \(u = x\), \(v = \frac{y - 2}{2}\): \(0 \le x \le 1\) and \(0 \le \frac{y - 2}{2} \le 1\), that is \(2 \le y \le 4\).

    \[
    \boxed{T(S) = \{(x, y): 0 \le x \le 1,\ 2 \le y \le 4\}}
    \]

    (The square is stretched by 2 in the vertical direction and moved up by 2.)
    ![Exercise 70: the unit square S (left) and its image under x = u, y = 2v + 2 (right), the rectangle 0 <= x <= 1, 2 <= y <= 4; colors of the sides match.](../figures/16-review-ex70.svg){ .figure }

### Method for Exercises 71–74

For \(T: x = g(u, v),\ y = h(u, v)\) compute the four partial derivatives and the determinant \(J(u, v) = x_u y_v - x_v y_u\).

### Exercise 71

**Task.** Compute the Jacobian \(J(u, v)\) of \(T: x = 4u - v,\ y = -2u + 3v\).

??? success "Solution"
    \(x_u = 4\), \(x_v = -1\), \(y_u = -2\), \(y_v = 3\).

    \[
    J(u, v) = \begin{vmatrix} 4 & -1 \\ -2 & 3 \end{vmatrix} = 4 \cdot 3 - (-1)(-2) = 12 - 2 = 10 .
    \]

    \[
    \boxed{J(u, v) = 10}
    \]

### Exercise 72

**Task.** Compute the Jacobian \(J(u, v)\) of \(T: x = u + v,\ y = u - v\).

??? success "Solution"
    \(x_u = 1\), \(x_v = 1\), \(y_u = 1\), \(y_v = -1\).

    \[
    J(u, v) = \begin{vmatrix} 1 & 1 \\ 1 & -1 \end{vmatrix} = 1 \cdot (-1) - 1 \cdot 1 = -2 .
    \]

    \[
    \boxed{J(u, v) = -2}
    \]

    (In a change of variables the factor is \(\norm{J} = 2\).)

### Exercise 73

**Task.** Compute the Jacobian \(J(u, v)\) of \(T: x = 3u,\ y = 2v + 2\).

??? success "Solution"
    \(x_u = 3\), \(x_v = 0\), \(y_u = 0\), \(y_v = 2\).

    \[
    J(u, v) = \begin{vmatrix} 3 & 0 \\ 0 & 2 \end{vmatrix} = 3 \cdot 2 - 0 \cdot 0 = 6 .
    \]

    \[
    \boxed{J(u, v) = 6}
    \]

### Exercise 74

**Task.** Compute the Jacobian \(J(u, v)\) of \(T: x = u^2 - v^2,\ y = 2uv\).

??? success "Solution"
    \(x_u = 2u\), \(x_v = -2v\), \(y_u = 2v\), \(y_v = 2u\).

    \[
    J(u, v) = \begin{vmatrix} 2u & -2v \\ 2v & 2u \end{vmatrix} = 2u \cdot 2u - (-2v)(2v) = 4u^2 + 4v^2 .
    \]

    \[
    \boxed{J(u, v) = 4(u^2 + v^2)}
    \]

    (\(J = 0\) only at \(u = v = 0\).)

### Method for Exercises 75–78

Each exercise follows the four steps of the book. **(a)** Sketch \(R\) and find the new region \(S\) by solving the given transformation for \(u\) and \(v\) and rewriting each boundary of \(R\). **(b)** Read off the limits in \(u\) and \(v\). **(c)** Compute \(J(u, v)\). **(d)** By Theorem 16.8, \(\iint_R f \dd A = \iint_S f(x(u, v), y(u, v))\,\norm{J(u, v)} \dd A\). In each case the transformation is one-to-one with continuous partial derivatives and \(J \ne 0\), so the theorem applies. Each answer is checked by evaluating the original integral directly.

### Exercise 75

**Task.** Evaluate \(\iint_R xy^2 \dd A\), \(R = \{(x, y): y/3 \le x \le (y + 6)/3,\ 0 \le y \le 3\}\), using \(x = u + v/3\), \(y = v\): sketch \(R\) and the new region \(S\), find the limits in \(u\) and \(v\), compute the Jacobian, and evaluate.

??? success "Solution"
    **(a) Regions.** Solve for \(u\), \(v\): \(v = y\) and \(u = x - \frac v3 = x - \frac y3\). The boundaries of \(R\) become:

    - \(x = \frac y3\): \(u = 0\);
    - \(x = \frac{y + 6}{3} = \frac y3 + 2\): \(u = 2\);
    - \(y = 0\): \(v = 0\); \(y = 3\): \(v = 3\).

    \(R\) is the parallelogram with corners \((0, 0)\), \((2, 0)\), \((3, 3)\), \((1, 3)\); \(S\) is the rectangle \(0 \le u \le 2\), \(0 \le v \le 3\).

    **(b) Limits.** \(0 \le u \le 2\), \(0 \le v \le 3\).

    **(c) Jacobian.** \(x_u = 1\), \(x_v = \frac13\), \(y_u = 0\), \(y_v = 1\):

    \[
    J(u, v) = 1 \cdot 1 - \frac13 \cdot 0 = 1 .
    \]

    **(d) Evaluate.** \(xy^2 = \left(u + \frac v3\right)v^2 = uv^2 + \frac{v^3}{3}\):

    \[
    \iint_R xy^2 \dd A = \int_0^3 \int_0^2 \left(uv^2 + \frac{v^3}{3}\right) \cdot 1 \dd u \dd v .
    \]

    Inner: \(\int_0^2 \left(uv^2 + \frac{v^3}{3}\right) \dd u = \left[\frac{u^2}{2}v^2 + \frac{uv^3}{3}\right]_0^2 = 2v^2 + \frac{2v^3}{3}\). Outer:

    \[
    \int_0^3 \left(2v^2 + \frac{2v^3}{3}\right) \dd v = \left[\frac{2v^3}{3} + \frac{v^4}{6}\right]_0^3 = 18 + \frac{81}{6} = 18 + \frac{27}{2} = \frac{63}{2} .
    \]

    \[
    \boxed{\iint_R xy^2 \dd A = \frac{63}{2}}
    \]

    *Check directly* in the order \(dx \dd y\):

    \[
    \begin{aligned}
    \int_0^3 y^2\left[\frac{x^2}{2}\right]_{y/3}^{(y + 6)/3} \dd y &= \int_0^3 y^2\,\frac{(y + 6)^2 - y^2}{18} \dd y = \int_0^3 \frac{y^2(12y + 36)}{18} \dd y \\
    &= \int_0^3 \left(\frac{2y^3}{3} + 2y^2\right) \dd y = \frac{27}{2} + 18 = \frac{63}{2} .
    \end{aligned}
    \]
    ![Exercise 75: S = [0, 2] x [0, 3] in the uv-plane (left) and R (right), the parallelogram with corners (0, 0), (2, 0), (3, 3), (1, 3), under x = u + v/3, y = v; colors of the sides match.](../figures/16-review-ex75.svg){ .figure }

### Exercise 76

**Task.** Evaluate \(\iint_R 3xy^2 \dd A\), \(R = \{(x, y): 0 \le x \le 2,\ x \le y \le x + 4\}\), using \(x = 2u\), \(y = 4v + 2u\): sketch \(R\) and \(S\), find the limits, compute the Jacobian, and evaluate.

??? success "Solution"
    **(a) Regions.** Solve: \(u = \frac x2\), and \(4v = y - 2u = y - x\), so \(v = \frac{y - x}{4}\). Boundaries of \(R\):

    - \(x = 0\): \(u = 0\); \(x = 2\): \(u = 1\);
    - \(y = x\): \(v = 0\); \(y = x + 4\): \(v = 1\).

    \(R\) is the parallelogram with corners \((0, 0)\), \((2, 2)\), \((2, 6)\), \((0, 4)\); \(S\) is the unit square.

    **(b) Limits.** \(0 \le u \le 1\), \(0 \le v \le 1\).

    **(c) Jacobian.** \(x_u = 2\), \(x_v = 0\), \(y_u = 2\), \(y_v = 4\):

    \[
    J(u, v) = 2 \cdot 4 - 0 \cdot 2 = 8 .
    \]

    **(d) Evaluate.** \(3xy^2 = 3(2u)(4v + 2u)^2 = 6u(4v + 2u)^2\):

    \[
    \iint_R 3xy^2 \dd A = \int_0^1 \int_0^1 6u(4v + 2u)^2 \cdot 8 \dd v \dd u = \int_0^1 48u\left(\int_0^1 (4v + 2u)^2 \dd v\right) \dd u .
    \]

    Inner (with \(w = 4v + 2u\), \(dw = 4 \dd v\)):

    \[
    \int_0^1 (4v + 2u)^2 \dd v = \left[\frac{(4v + 2u)^3}{12}\right]_0^1 = \frac{(4 + 2u)^3 - 8u^3}{12} .
    \]

    Expand: \((4 + 2u)^3 = 64 + 96u + 48u^2 + 8u^3\), so the inner result is \(\frac{64 + 96u + 48u^2}{12} = \frac{16 + 24u + 12u^2}{3}\). Then

    \[
    \int_0^1 48u \cdot \frac{16 + 24u + 12u^2}{3} \dd u = \int_0^1 (256u + 384u^2 + 192u^3) \dd u = 128 + 128 + 48 = 304 .
    \]

    \[
    \boxed{\iint_R 3xy^2 \dd A = 304}
    \]

    *Check directly:* \(\int_0^2 3x\left[\frac{y^3}{3}\right]_x^{x + 4} \dd x = \int_0^2 x\bigl((x + 4)^3 - x^3\bigr) \dd x = \int_0^2 (12x^3 + 48x^2 + 64x) \dd x = 48 + 128 + 128 = 304\).
    ![Exercise 76: the unit square S (left) and R (right), the parallelogram with corners (0, 0), (2, 2), (2, 6), (0, 4), under x = 2u, y = 4v + 2u; colors of the sides match.](../figures/16-review-ex76.svg){ .figure }

### Exercise 77

**Task.** Evaluate \(\iint_R (x - y + 1)(x - y)^9 \dd y \dd x\), \(R = \{(x, y): 0 \le y \le x \le 1\}\), using \(x = u + v\), \(y = v - u\): sketch \(R\) and \(S\), find the limits, compute the Jacobian, and evaluate.

??? success "Solution"
    **(a) Regions.** Solve: \(x - y = 2u\) and \(x + y = 2v\), so \(u = \frac{x - y}{2}\), \(v = \frac{x + y}{2}\). \(R\) is the triangle with corners \((0, 0)\), \((1, 0)\), \((1, 1)\), bounded by:

    - \(y = x\): \(u = 0\);
    - \(y = 0\): \(v - u = 0\), that is \(v = u\);
    - \(x = 1\): \(u + v = 1\).

    The corners go to \((u, v) = (0, 0)\), \(\left(\frac12, \frac12\right)\), \((0, 1)\). So \(S\) is the triangle \(0 \le u \le \frac12\), \(u \le v \le 1 - u\). (Test point \((x, y) = \left(\frac34, \frac14\right)\) in \(R\) gives \((u, v) = \left(\frac14, \frac12\right)\), which satisfies \(0 \le \frac14 \le \frac12\) and \(\frac14 \le \frac12 \le \frac34\).)

    **(b) Limits.** \(0 \le u \le \frac12\) and \(u \le v \le 1 - u\).

    **(c) Jacobian.** \(x_u = 1\), \(x_v = 1\), \(y_u = -1\), \(y_v = 1\):

    \[
    J(u, v) = 1 \cdot 1 - 1 \cdot (-1) = 2 .
    \]

    **(d) Evaluate.** \(x - y = 2u\), so the integrand is \((2u + 1)(2u)^9 = 512u^9(2u + 1)\):

    \[
    \iint_R (x - y + 1)(x - y)^9 \dd A = \int_0^{1/2} \int_u^{1 - u} 512u^9(2u + 1) \cdot 2 \dd v \dd u = \int_0^{1/2} 1024u^9(2u + 1)(1 - 2u) \dd u ,
    \]

    since the inner integral of a function of \(u\) alone is that function times \((1 - u) - u = 1 - 2u\). Now \((2u + 1)(1 - 2u) = 1 - 4u^2\):

    \[
    1024\int_0^{1/2} (u^9 - 4u^{11}) \dd u = 1024\left[\frac{u^{10}}{10} - \frac{u^{12}}{3}\right]_0^{1/2} = 1024\left(\frac{1}{10 \cdot 1024} - \frac{1}{3 \cdot 4096}\right) = \frac{1}{10} - \frac{1}{12} = \frac{1}{60} .
    \]

    \[
    \boxed{\iint_R (x - y + 1)(x - y)^9 \dd A = \frac{1}{60}}
    \]

    *Check directly:* for fixed \(x\) put \(w = x - y\), \(dw = -dy\) (\(y = 0 \Rightarrow w = x\), \(y = x \Rightarrow w = 0\)): \(\int_0^x (w + 1)w^9 \dd w = \frac{x^{11}}{11} + \frac{x^{10}}{10}\), and \(\int_0^1 \left(\frac{x^{11}}{11} + \frac{x^{10}}{10}\right) \dd x = \frac{1}{132} + \frac{1}{110} = \frac{5 + 6}{660} = \frac{1}{60}\).
    ![Exercise 77: S (left), the triangle with corners (0, 0), (1/2, 1/2), (0, 1) in the uv-plane, and R (right), the triangle with corners (0, 0), (1, 0), (1, 1), under x = u + v, y = v - u; colors of the sides match.](../figures/16-review-ex77.svg){ .figure }

### Exercise 78

**Task.** Evaluate \(\iint_R xy^2 \dd A\), where \(R\) is the region between the hyperbolas \(xy = 1\) and \(xy = 4\) and the lines \(y = 1\) and \(y = 4\), using \(x = u/v\), \(y = v\): sketch \(R\) and \(S\), find the limits, compute the Jacobian, and evaluate.

??? success "Solution"
    **(a) Regions.** Solve: \(v = y\) and \(u = xv = xy\). The boundaries become \(xy = 1 \to u = 1\), \(xy = 4 \to u = 4\), \(y = 1 \to v = 1\), \(y = 4 \to v = 4\). With \(y \ge 1 > 0\) and \(xy \ge 1 > 0\), \(R\) lies in the first quadrant, with corners \((1, 1)\), \((4, 1)\), \((1, 4)\), \(\left(\frac14, 4\right)\) (left side on \(xy = 1\), right side on \(xy = 4\)). \(S\) is the square \(1 \le u \le 4\), \(1 \le v \le 4\).

    **(b) Limits.** \(1 \le u \le 4\), \(1 \le v \le 4\).

    **(c) Jacobian.** \(x_u = \frac1v\), \(x_v = -\frac{u}{v^2}\), \(y_u = 0\), \(y_v = 1\):

    \[
    J(u, v) = \frac1v \cdot 1 - \left(-\frac{u}{v^2}\right) \cdot 0 = \frac1v \quad (> 0 \text{ on } S).
    \]

    **(d) Evaluate.** \(xy^2 = \frac uv \cdot v^2 = uv\), and \(uv \cdot \frac1v = u\):

    \[
    \iint_R xy^2 \dd A = \int_1^4 \int_1^4 u \dd u \dd v = 3 \cdot \frac{16 - 1}{2} = \frac{45}{2} .
    \]

    \[
    \boxed{\iint_R xy^2 \dd A = \frac{45}{2}}
    \]

    *Check directly:* for fixed \(y\), \(x\) runs from \(\frac1y\) to \(\frac4y\): \(\int_1^4 y^2\left[\frac{x^2}{2}\right]_{1/y}^{4/y} \dd y = \int_1^4 y^2 \cdot \frac{16 - 1}{2y^2} \dd y = \frac{15}{2} \cdot 3 = \frac{45}{2}\).
    ![Exercise 78: S = [1, 4] x [1, 4] (left) and R (right), between the hyperbolas xy = 1 and xy = 4 and the lines y = 1 and y = 4, under x = u/v, y = v; colors of the sides match.](../figures/16-review-ex78.svg){ .figure }

### Exercise 79

**Task.** Evaluate \(\iint_R y^4 \dd A\) using a change of variables, where \(R\) is the region bounded by the hyperbolas \(xy = 1\) and \(xy = 4\) and the lines \(y/x = 1\) and \(y/x = 3\). Sketch the original region \(R\) and the new region \(S\).

??? success "Solution"
    **Which region.** The four curves also bound a second region, the mirror image of the first through the origin in the third quadrant. We use the region in the first quadrant (\(x, y > 0\)). The integrand \(y^4\) does not change under \((x, y) \to (-x, -y)\), so the other region gives the same value.

    **Choice.** The boundaries are level curves of \(u = xy\) and \(v = \frac yx\):

    \[
    u = xy, \qquad v = \frac yx, \qquad S = \{1 \le u \le 4,\ 1 \le v \le 3\} .
    \]

    **Inverse transformation.** \(uv = y^2\) and \(\frac uv = x^2\); with \(x, y > 0\): \(x = \sqrt{u/v}\), \(y = \sqrt{uv}\). This is one-to-one from \(S\) onto \(R\).

    **Jacobian** (inverse rule). \(u_x = y\), \(u_y = x\), \(v_x = -\frac{y}{x^2}\), \(v_y = \frac1x\):

    \[
    \frac{\partial(u, v)}{\partial(x, y)} = y \cdot \frac1x - x\left(-\frac{y}{x^2}\right) = \frac yx + \frac yx = \frac{2y}{x} = 2v, \qquad J(u, v) = \frac{\partial(x, y)}{\partial(u, v)} = \frac{1}{2v} .
    \]

    *Direct check:* \(x_u = \frac{1}{2\sqrt{uv}}\), \(x_v = -\frac{\sqrt u}{2v^{3/2}}\), \(y_u = \frac{\sqrt v}{2\sqrt u}\), \(y_v = \frac{\sqrt u}{2\sqrt v}\), so \(x_u y_v - x_v y_u = \frac{1}{4v} + \frac{1}{4v} = \frac{1}{2v}\).

    **Integrand.** \(y^4 = (y^2)^2 = (uv)^2 = u^2v^2\).

    **Evaluate** (Theorem 16.8, \(J \ne 0\) on \(S\)):

    \[
    \iint_R y^4 \dd A = \int_1^3 \int_1^4 u^2 v^2 \cdot \frac{1}{2v} \dd u \dd v = \frac12\left(\int_1^4 u^2 \dd u\right)\left(\int_1^3 v \dd v\right) = \frac12 \cdot \frac{64 - 1}{3} \cdot \frac{9 - 1}{2} = \frac12 \cdot 21 \cdot 4 .
    \]

    \[
    \boxed{\iint_R y^4 \dd A = 42}
    \]

    *Check:* the check script integrates \(y^4\) over \(R\) in the original coordinates (for each \(y\), \(x\) runs between the boundary curves, split where the boundary changes) and gets \(42\).
    ![Exercise 79: S = [1, 4] x [1, 3] in the uv-plane (left) and R in the first quadrant (right), bounded by xy = 1, xy = 4, y = x and y = 3x, under x = sqrt(u/v), y = sqrt(uv); colors of the sides match.](../figures/16-review-ex79.svg){ .figure }

### Exercise 80

**Task.** Evaluate \(\iint_R (y^2 + xy - 2x^2) \dd A\) using a change of variables, where \(R\) is the region bounded by the lines \(y = x\), \(y = x - 3\), \(y = -2x + 3\) and \(y = -2x - 3\). Sketch the original region \(R\) and the new region \(S\).

??? success "Solution"
    **Choice.** The boundary lines are \(y - x = 0\), \(y - x = -3\), \(y + 2x = 3\), \(y + 2x = -3\), and the integrand factors the same way:

    \[
    y^2 + xy - 2x^2 = (y - x)(y + 2x) .
    \]

    (Check: \((y - x)(y + 2x) = y^2 + 2xy - xy - 2x^2 = y^2 + xy - 2x^2\).) So put \(u = y - x\), \(v = y + 2x\). Then

    \[
    S = \{-3 \le u \le 0,\ -3 \le v \le 3\} .
    \]

    **Inverse transformation.** \(v - u = 3x\), so \(x = \frac{v - u}{3}\), and \(y = u + x = \frac{2u + v}{3}\). \(R\) is the parallelogram with corners (from the corners of \(S\)) \((u, v) = (0, 3) \to (1, 1)\), \((0, -3) \to (-1, -1)\), \((-3, 3) \to (2, -1)\), \((-3, -3) \to (0, -3)\).

    **Jacobian.** \(x_u = -\frac13\), \(x_v = \frac13\), \(y_u = \frac23\), \(y_v = \frac13\):

    \[
    J(u, v) = \left(-\frac13\right)\frac13 - \frac13 \cdot \frac23 = -\frac19 - \frac29 = -\frac13, \qquad \norm{J} = \frac13 .
    \]

    (Inverse rule: \(\frac{\partial(u, v)}{\partial(x, y)} = (-1)(1) - (1)(2) = -3\), and \(\frac{1}{-3} = -\frac13\).)

    **Evaluate.**

    \[
    \iint_R (y - x)(y + 2x) \dd A = \int_{-3}^3 \int_{-3}^0 uv \cdot \frac13 \dd u \dd v = \frac13\left(\int_{-3}^0 u \dd u\right)\left(\int_{-3}^3 v \dd v\right) = \frac13\left(-\frac92\right)(0) .
    \]

    The last factor is \(0\) because \(v\) is odd and the interval \([-3, 3]\) is symmetric.

    \[
    \boxed{\iint_R (y^2 + xy - 2x^2) \dd A = 0}
    \]

    *Check:* the check script integrates the original integrand over the parallelogram numerically and gets \(0\) (to rounding).
    ![Exercise 80: S = [-3, 0] x [-3, 3] in the uv-plane (left) and R (right), the parallelogram with corners (1, 1), (-1, -1), (0, -3), (2, -1) bounded by y = x, y = x - 3, y = -2x + 3, y = -2x - 3, under x = (v - u)/3, y = (2u + v)/3; colors of the sides match.](../figures/16-review-ex80.svg){ .figure }

### Exercise 81

**Task.** Use a change of variables to evaluate \(\iiint_D yz \dd V\), where \(D\) is bounded by the planes \(x + 2y = 1\), \(x + 2y = 2\), \(x - z = 0\), \(x - z = 2\), \(2y - z = 0\) and \(2y - z = 3\).

??? success "Solution"
    **Choice.** The planes come in parallel pairs, so put

    \[
    u = x + 2y, \qquad v = x - z, \qquad w = 2y - z, \qquad S = \{1 \le u \le 2,\ 0 \le v \le 2,\ 0 \le w \le 3\} .
    \]

    **Inverse transformation.** From \(u + v - w = (x + 2y) + (x - z) - (2y - z) = 2x\): \(x = \frac{u + v - w}{2}\). From \(u - v + w = (x + 2y) - (x - z) + (2y - z) = 4y\): \(y = \frac{u - v + w}{4}\). From \(u - v - w = (x + 2y) - (x - z) - (2y - z) = 2z\): \(z = \frac{u - v - w}{2}\).

    **Jacobian.** The inverse rule: the matrix of \(u, v, w\) with respect to \(x, y, z\) has determinant

    \[
    \frac{\partial(u, v, w)}{\partial(x, y, z)} = \begin{vmatrix} 1 & 2 & 0 \\ 1 & 0 & -1 \\ 0 & 2 & -1 \end{vmatrix} = 1\bigl(0 \cdot (-1) - (-1) \cdot 2\bigr) - 2\bigl(1 \cdot (-1) - (-1) \cdot 0\bigr) + 0 = 2 + 2 = 4 ,
    \]

    so \(J(u, v, w) = \frac14\). (It is not zero, so the transformation is one-to-one and Theorem 16.9 applies.)

    **Integrand.**

    \[
    yz = \frac{u - v + w}{4}\cdot\frac{u - v - w}{2} = \frac{(u - v)^2 - w^2}{8} .
    \]

    **Evaluate.**

    \[
    \iiint_D yz \dd V = \int_0^3 \int_0^2 \int_1^2 \frac{(u - v)^2 - w^2}{8}\cdot\frac14 \dd u \dd v \dd w = \frac{1}{32}\left(\iiint_S (u - v)^2 \dd V - \iiint_S w^2 \dd V\right) .
    \]

    *First part.* \(\int_0^2 (u - v)^2 \dd v = \left[-\frac{(u - v)^3}{3}\right]_0^2 = \frac{u^3 - (u - 2)^3}{3} = \frac{6u^2 - 12u + 8}{3}\). Then

    \[
    \int_1^2 \frac{6u^2 - 12u + 8}{3} \dd u = \frac13\bigl[2u^3 - 6u^2 + 8u\bigr]_1^2 = \frac13\bigl((16 - 24 + 16) - (2 - 6 + 8)\bigr) = \frac13(8 - 4) = \frac43 ,
    \]

    and the \(w\)-integral of \(1\) over \([0, 3]\) gives a factor \(3\): \(\iiint_S (u - v)^2 \dd V = 4\).

    *Second part.* \(\iiint_S w^2 \dd V = (2 - 1)(2 - 0)\int_0^3 w^2 \dd w = 2 \cdot 9 = 18\).

    So

    \[
    \boxed{\iiint_D yz \dd V = \frac{1}{32}(4 - 18) = -\frac{14}{32} = -\frac{7}{16}}
    \]

    *Check:* the check script also integrates \(yz\) over \(D\) numerically in \(x, y, z\) (the region is a parallelepiped) and gets \(-0.4375\).

### Exercise 82

**Task.** Use a change of variables to evaluate \(\iiint_D x \dd V\), where \(D\) is bounded by the planes \(y - 2x = 0\), \(y - 2x = 1\), \(z - 3y = 0\), \(z - 3y = 1\), \(z - 4x = 0\) and \(z - 4x = 3\).

??? success "Solution"
    **Choice.** Put

    \[
    u = y - 2x, \qquad v = z - 3y, \qquad w = z - 4x, \qquad S = \{0 \le u \le 1,\ 0 \le v \le 1,\ 0 \le w \le 3\} .
    \]

    **Solve for \(x\).** From the first two, \(y = u + 2x\) and \(z = v + 3y = v + 3u + 6x\). Put this into the third: \(w = z - 4x = v + 3u + 2x\), so

    \[
    x = \frac{w - v - 3u}{2} .
    \]

    (Check: \(w - v - 3u = (z - 4x) - (z - 3y) - 3(y - 2x) = 2x\).)

    **Jacobian** (inverse rule).

    \[
    \frac{\partial(u, v, w)}{\partial(x, y, z)} = \begin{vmatrix} -2 & 1 & 0 \\ 0 & -3 & 1 \\ -4 & 0 & 1 \end{vmatrix} = -2\bigl((-3)(1) - (1)(0)\bigr) - 1\bigl((0)(1) - (1)(-4)\bigr) + 0 = 6 - 4 = 2 ,
    \]

    so \(J(u, v, w) = \frac12\).

    **Evaluate** (Theorem 16.9):

    \[
    \iiint_D x \dd V = \int_0^3 \int_0^1 \int_0^1 \frac{w - v - 3u}{2}\cdot\frac12 \dd u \dd v \dd w = \frac14\iiint_S (w - v - 3u) \dd V .
    \]

    Over the box \(S\) (volume \(1 \cdot 1 \cdot 3 = 3\)): \(\iiint_S w \dd V = 1 \cdot 1 \cdot \frac{9}{2} = \frac92\), \(\iiint_S v \dd V = \frac12 \cdot 1 \cdot 3 = \frac32\), \(\iiint_S 3u \dd V = 3 \cdot \frac12 \cdot 1 \cdot 3 = \frac92\). So

    \[
    \iiint_S (w - v - 3u) \dd V = \frac92 - \frac32 - \frac92 = -\frac32 ,
    \]

    \[
    \boxed{\iiint_D x \dd V = \frac14\left(-\frac32\right) = -\frac38}
    \]

    *Check:* the check script integrates \(x\) over \(D\) numerically in \(x, y, z\) and gets \(-0.375\).
