# Chapter 15 Review Exercises

## Key formulas

!!! abstract "Domains, graphs and level curves"
    A function of two variables \(f\) assigns one number \(z = f(x, y)\) to each point \((x, y)\) of its **domain**, a set in the \(xy\)-plane. The **range** is the set of all values \(z\).

    *Finding a domain:* start with all of \(\R^2\) and remove the points where the formula is not a real number:

    - a denominator must not be \(0\);
    - an expression under an even root must be \(\ge 0\);
    - the argument of \(\ln\) must be \(> 0\);
    - the argument of \(\sin^{-1}\) or \(\cos^{-1}\) must lie in \([-1, 1]\).

    *Graph:* the surface \(z = f(x, y)\) in \(\R^3\). Every vertical line meets it at most once (vertical line test), because \(f\) has only one value at each point.

    *Level curve:* the set of points \((x, y)\) in the domain with \(f(x, y) = c\), drawn in the \(xy\)-plane; it is the trace of the graph in the horizontal plane \(z = c\), moved down to the \(xy\)-plane. Level curves for different values of \(c\) never meet. Where level curves (drawn for equally spaced \(c\)) crowd together, the surface is steep; closed level curves around a point surround a peak or a pit.

    *Standard surfaces used here:* \(z = -\sqrt{x^2 + y^2}\) is a cone opening downward; \(x^2 + y^2 - z^2 = 1\) is a hyperboloid of one sheet with the \(z\)-axis as its axis.

    *When to use:* Exercises 1(a), 1(b), 2–10.

!!! note "Limits and continuity"
    *Limit.* \(\lim_{(x, y) \to (a, b)} f(x, y) = L\) means that \(f(x, y)\) is as close to \(L\) as we like for all points \((x, y) \ne (a, b)\) of the domain that are close enough to \((a, b)\), whatever the direction or path of approach.

    *Substitution.* Polynomials are continuous on \(\R^2\), so their limits are found by putting in the point. A rational function (a quotient of polynomials) is continuous wherever its denominator is not \(0\). Compositions of continuous functions (\(\sqrt{\ }\), \(\ln\), \(\sin\), \(e^{u}\), ...) are continuous where they are defined.

    *The form 0/0.* When substitution gives \(\frac00\), factor and cancel, or multiply by a conjugate. Canceling is allowed because a limit only looks at points \(\ne (a, b)\) in the domain, where the canceled factor is not \(0\).

    *Limit by substitution of one variable.* If \(u = g(x, y) \to u_0\) as \((x, y) \to (a, b)\), and \(\lim_{u \to u_0} F(u) = L\), then \(\lim F(g(x, y)) = L\) (here \(g(x, y) \ne u_0\) near \((a, b)\) in the domain). Example: \(\lim_{u \to 0} \frac{\sin u}{u} = 1\).

    *Two-Path Test.* If \(f(x, y)\) approaches two different numbers along two different paths to \((a, b)\) (both lying in the domain), or becomes unbounded along one path, then \(\lim_{(x, y) \to (a, b)} f(x, y)\) does not exist.

    *Continuity.* \(f\) is continuous at \((a, b)\) when \(f(a, b)\) is defined, the limit exists, and the two are equal.

    *When to use:* Exercises 11–20.

!!! abstract "Partial derivatives"
    *Definition.* \(f_x(x, y) = \lim_{h \to 0} \frac{f(x + h, y) - f(x, y)}{h}\): differentiate with respect to \(x\) and treat \(y\) as a constant. In the same way \(f_y\) treats \(x\) as a constant. With three variables, two of them are held constant at a time.

    *Second partial derivatives.*

    \[
    f_{xx} = (f_x)_x, \qquad f_{xy} = (f_x)_y, \qquad f_{yx} = (f_y)_x, \qquad f_{yy} = (f_y)_y .
    \]

    The subscripts are read from left to right: \(f_{xxy}\) means differentiate with respect to \(x\), then \(x\) again, then \(y\).

    *Rules.* All one-variable rules (Power, Product, Quotient, Chain Rule) apply, with the other variables treated as constants.

    *Laplace's equation.* A function \(u(x, y)\) satisfies Laplace's equation when \(u_{xx} + u_{yy} = 0\).

    *When to use:* Exercises 1(c), 21–31.

!!! note "Equality of mixed partial derivatives (Clairaut, Theorem 15.4)"
    *Hypotheses.* \(f_{xy}\) and \(f_{yx}\) are continuous on an open disk \(D\).

    *Conclusion.* \(f_{xy}(a, b) = f_{yx}(a, b)\) at every point \((a, b)\) of \(D\).

    *Consequence for higher derivatives:* when all partial derivatives of \(f\) of the orders used are continuous, the order of differentiation does not matter, only **how many times** each variable is used. So \(f_{xxy} = f_{xyx} = f_{yxx}\), but \(f_{xxy}\) (two \(x\), one \(y\)) and \(f_{yyx}\) (one \(x\), two \(y\)) are different derivatives in general.

    *When to use:* Exercises 1(c), 27, 28.

!!! note "Chain Rule and implicit differentiation (Theorems 15.7, 15.8, 15.9)"
    *One independent variable (Theorem 15.7).* If \(w = f(x, y, z)\) is differentiable and \(x\), \(y\), \(z\) are differentiable functions of \(t\), then

    \[
    \frac{dw}{dt} = \frac{\partial w}{\partial x}\frac{dx}{dt} + \frac{\partial w}{\partial y}\frac{dy}{dt} + \frac{\partial w}{\partial z}\frac{dz}{dt} .
    \]

    (With only \(x\) and \(y\), drop the last term.)

    *Two independent variables (Theorem 15.8).* If \(w = f(x, y, z)\) is differentiable and \(x\), \(y\), \(z\) are functions of \(s\) and \(t\) with first partial derivatives, then

    \[
    \frac{\partial w}{\partial s} = \frac{\partial w}{\partial x}\frac{\partial x}{\partial s} + \frac{\partial w}{\partial y}\frac{\partial y}{\partial s} + \frac{\partial w}{\partial z}\frac{\partial z}{\partial s}, \qquad
    \frac{\partial w}{\partial t} = \frac{\partial w}{\partial x}\frac{\partial x}{\partial t} + \frac{\partial w}{\partial y}\frac{\partial y}{\partial t} + \frac{\partial w}{\partial z}\frac{\partial z}{\partial t} .
    \]

    *Implicit differentiation (Theorem 15.9).* If \(F\) is differentiable on its domain, the equation \(F(x, y) = 0\) defines \(y\) as a differentiable function of \(x\) near a point, and \(F_y \ne 0\) there, then

    \[
    \frac{dy}{dx} = -\frac{F_x}{F_y} .
    \]

    *Walking on a surface.* If \(z = f(x, y)\) and the point \((x(t), y(t))\) moves along a curve \(C\), then \(z'(t) = f_x x'(t) + f_y y'(t)\) (Theorem 15.7). You walk **uphill** when \(z'(t) > 0\) and downhill when \(z'(t) < 0\).

    *When to use:* Exercises 32–40.

!!! abstract "Gradient and directional derivatives (Theorems 15.10–15.13)"
    *Gradient.* \(\nabla f(x, y) = \ang{f_x, f_y}\) (in three variables \(\ang{f_x, f_y, f_z}\)).

    *Directional derivative (Theorem 15.10).* If \(f\) is differentiable at \((a, b)\) and \(\vb{u} = \ang{u_1, u_2}\) is a **unit** vector, then

    \[
    D_{\vb{u}} f(a, b) = \nabla f(a, b) \cdot \vb{u} = f_x(a, b)\, u_1 + f_y(a, b)\, u_2 ,
    \]

    the rate of change of \(f\) per unit distance moved from \((a, b)\) in the direction \(\vb{u}\). Theorem 15.13 gives the same formula in three variables.

    *Directions of change (Theorem 15.11).* With \(\nabla f(a, b) \ne \vb{0}\) and \(\theta\) the angle between \(\nabla f\) and \(\vb{u}\), \(D_{\vb{u}} f = \norm{\nabla f}\cos\theta\). So

    - \(f\) increases fastest in the direction \(\vb{u} = \nabla f / \norm{\nabla f}\) (steepest ascent), at the rate \(\norm{\nabla f}\);
    - \(f\) decreases fastest in the direction \(-\nabla f / \norm{\nabla f}\) (steepest descent), at the rate \(-\norm{\nabla f}\);
    - the change is zero in the directions orthogonal to \(\nabla f\). For \(\nabla f = \ang{p, q}\) these are \(\pm\ang{q, -p}/\norm{\nabla f}\).

    *Gradient and level curves (Theorem 15.12).* At a point where \(\nabla f \ne \vb{0}\), the gradient is orthogonal to the level curve of \(f\) through that point. The slope of the level curve is \(\frac{dy}{dx} = -\frac{f_x}{f_y}\) (when \(f_y \ne 0\)).

    *Differentiability (Theorem 15.5).* If \(f_x\) and \(f_y\) exist near \((a, b)\) and are continuous at \((a, b)\), then \(f\) is differentiable there. All the functions in Exercises 41–53 are built from polynomials, \(\sin\), \(\cos\), \(e^{u}\), \(\ln\) and roots, so their partial derivatives are continuous wherever they are defined.

    *When to use:* Exercises 1(d), 41–53, 82.

!!! abstract "Tangent planes, linear approximation and differentials"
    *Surface \(F(x, y, z) = 0\).* If \(F\) is differentiable at \(P_0(a, b, c)\) on the surface and \(\nabla F(a, b, c) \ne \vb{0}\), the tangent plane at \(P_0\) is

    \[
    F_x(P_0)(x - a) + F_y(P_0)(y - b) + F_z(P_0)(z - c) = 0 .
    \]

    *Graph \(z = f(x, y)\).* If \(f\) is differentiable at \((a, b)\), the tangent plane at \((a, b, f(a, b))\) is

    \[
    z = f(a, b) + f_x(a, b)(x - a) + f_y(a, b)(y - b) .
    \]

    *Linear approximation.* Near \((a, b)\), \(f(x, y) \approx L(x, y) = f(a, b) + f_x(a, b)(x - a) + f_y(a, b)(y - b)\).

    *Differential.* The change in \(f\) when \((x, y)\) moves by \((dx, dy)\) is approximately \(dz = f_x(a, b) \dd x + f_y(a, b) \dd y\).

    *Relative change.* For a product of powers \(V = C\, x^m y^n\), dividing \(dV = C m x^{m - 1} y^n \dd x + C n x^m y^{n - 1} \dd y\) by \(V\) gives

    \[
    \frac{dV}{V} = m\frac{dx}{x} + n\frac{dy}{y},
    \]

    so percent changes add up with the exponents as weights (and the same with three factors).

    *When to use:* Exercises 54–65.

!!! note "Local extrema (Theorems 15.14 and 15.15)"
    *Critical points (Theorem 15.14).* If \(f\) has a local maximum or minimum at \((a, b)\) and \(f_x\), \(f_y\) exist there, then \(f_x(a, b) = f_y(a, b) = 0\). A point where both partial derivatives are \(0\) (or one does not exist) is a **critical point**.

    *Second Derivative Test (Theorem 15.15).* Let the second partial derivatives of \(f\) be continuous on an open disk around a critical point \((a, b)\) with \(f_x(a, b) = f_y(a, b) = 0\), and let

    \[
    D(a, b) = f_{xx}(a, b)\, f_{yy}(a, b) - \bigl(f_{xy}(a, b)\bigr)^2 .
    \]

    - \(D > 0\) and \(f_{xx}(a, b) < 0\): local maximum;
    - \(D > 0\) and \(f_{xx}(a, b) > 0\): local minimum;
    - \(D < 0\): saddle point;
    - \(D = 0\): the test is inconclusive.

    *When to use:* Exercises 66–69 (and the interior points in 70–73).

!!! abstract "Absolute extrema on closed bounded sets"
    *Extreme Value Theorem.* A function continuous on a closed and bounded set \(R\) in \(\R^2\) has an absolute maximum and an absolute minimum value on \(R\).

    *Procedure.*

    - Find the critical points of \(f\) in the interior of \(R\) and the values of \(f\) there.
    - On each piece of the boundary, write \(f\) as a function of one variable and find its largest and smallest values (critical points of that function and the endpoints of the piece, which are the corners of \(R\)).
    - The largest of all these values is the absolute maximum; the smallest is the absolute minimum.

    *Unbounded sets.* On an unbounded set (such as a plane), an absolute minimum of a distance can be shown to exist because the distance grows without bound far away; then it is the smallest value among the critical points.

    *When to use:* Exercises 70–74.

!!! note "Lagrange multipliers (Theorem 15.16)"
    *Hypotheses.* \(f\) and \(g\) are differentiable on a region containing the constraint set \(g = 0\) (a curve in \(\R^2\) or a surface in \(\R^3\)), and \(\nabla g \ne \vb{0}\) on it.

    *Conclusion.* If \(f\) restricted to the constraint set has a local maximum or minimum at a point \(P\), then there is a number \(\lambda\) (a Lagrange multiplier) with

    \[
    \nabla f(P) = \lambda \nabla g(P) .
    \]

    *Lagrange equations.* Solve \(f_x = \lambda g_x\), \(f_y = \lambda g_y\) (and \(f_z = \lambda g_z\)), together with \(g = 0\). Then evaluate \(f\) at every solution.

    *Absolute extrema.* If the constraint set is closed and bounded (an ellipse, a sphere, an ellipsoid) and \(f\) is continuous, absolute extrema exist (Extreme Value Theorem), and they are the largest and smallest values of \(f\) at the Lagrange points. If the set is unbounded (a plane, a cone, a paraboloid), the existence of a minimum needs a separate argument, usually that \(f\) grows without bound far away.

    *Distance problems.* To minimize the distance from a fixed point \((x_0, y_0, z_0)\), minimize the **square** of the distance, \(f = (x - x_0)^2 + (y - y_0)^2 + (z - z_0)^2\): it has its minimum at the same points (the square root is increasing) and it has no square root to differentiate.

    *When to use:* Exercises 74–81, 83.

## Solutions

### Exercise 1

**Task.** True or false (give a reason or a counterexample): (a) the level curves of \(g(x, y) = e^{x + y}\) are lines; (b) the equation \(z^2 = 2x^2 - 6y^2\) defines \(z\) as one function of \(x\) and \(y\); (c) if \(f\) has continuous partial derivatives of all orders, then \(f_{xxy} = f_{yyx}\); (d) for the surface \(z = f(x, y)\), the gradient \(\nabla f(a, b)\) lies in the tangent plane at \((a, b, f(a, b))\).

??? success "Solution"
    **(a) True.** A level curve is the set of points with \(g(x, y) = c\) for a constant \(c\). Since \(e^{x + y} > 0\) for every \((x, y)\), only values \(c > 0\) give points. For \(c > 0\), take the natural logarithm of both sides (\(\ln\) is one-to-one, so no points are lost or gained):

    \[
    e^{x + y} = c \iff x + y = \ln c \iff y = -x + \ln c .
    \]

    This is a line of slope \(-1\) with \(y\)-intercept \(\ln c\). Every level curve is such a line (and for \(c \le 0\) the level set is empty).

    \[
    \boxed{\text{(a) True: the level curves are the lines } x + y = \ln c,\ c > 0}
    \]

    **(b) False.** A function gives one value of \(z\) for each \((x, y)\). Solving for \(z\):

    \[
    z^2 = 2x^2 - 6y^2 \iff z = \sqrt{2x^2 - 6y^2} \ \text{ or } \ z = -\sqrt{2x^2 - 6y^2} .
    \]

    Counterexample: at \((x, y) = (1, 0)\) the equation reads \(z^2 = 2\), and both \(z = \sqrt2\) and \(z = -\sqrt2\) satisfy it. Two values of \(z\) belong to the same point, so the equation does not define \(z\) as a single function (the surface fails the vertical line test). It defines two functions, the upper and the lower half.

    \[
    \boxed{\text{(b) False: at } (1, 0),\ z = \pm\sqrt2}
    \]

    **(c) False.** By Clairaut's Theorem (continuous derivatives), only the number of times each variable is used matters. \(f_{xxy}\) uses \(x\) twice and \(y\) once; \(f_{yyx}\) uses \(y\) twice and \(x\) once. These are different derivatives, so they need not be equal.

    Counterexample: \(f(x, y) = x^2 y\), a polynomial, so all its partial derivatives exist and are continuous.

    \[
    f_x = 2xy, \quad f_{xx} = 2y, \quad f_{xxy} = 2; \qquad f_y = x^2, \quad f_{yy} = 0, \quad f_{yyx} = 0 .
    \]

    So \(f_{xxy} = 2 \ne 0 = f_{yyx}\). (What is true: \(f_{xxy} = f_{xyx} = f_{yxx}\).)

    \[
    \boxed{\text{(c) False: for } f = x^2 y,\ f_{xxy} = 2,\ f_{yyx} = 0}
    \]

    **(d) False.** The gradient \(\nabla f(a, b) = \ang{f_x(a, b), f_y(a, b)}\) is a vector in the \(xy\)-plane (two components); it is not a vector of \(\R^3\) at all. Even if we place it in space as \(\vb{g} = \ang{f_x, f_y, 0}\), it is not parallel to the tangent plane in general. The tangent plane \(z = f(a, b) + f_x (x - a) + f_y (y - b)\) can be written \(f_x(x - a) + f_y(y - b) - (z - f(a, b)) = 0\), so its normal vector is \(\vb{n} = \ang{f_x, f_y, -1}\). A vector lies in (is parallel to) the plane exactly when it is orthogonal to \(\vb{n}\):

    \[
    \vb{g} \cdot \vb{n} = f_x \cdot f_x + f_y \cdot f_y + 0 \cdot (-1) = f_x^2 + f_y^2 = \norm{\nabla f}^2 ,
    \]

    which is \(0\) only when \(\nabla f(a, b) = \vb{0}\).

    Counterexample: \(f(x, y) = x^2 + y^2\) at \((1, 0)\). Here \(\nabla f = \ang{2x, 2y} = \ang{2, 0}\) and \(\vb{g} \cdot \vb{n} = 4 \ne 0\). (What is true: the gradient is orthogonal to the level curve of \(f\) through \((a, b)\), in the \(xy\)-plane.)

    \[
    \boxed{\text{(d) False: } \ang{f_x, f_y, 0} \cdot \ang{f_x, f_y, -1} = \norm{\nabla f}^2 \ne 0 \text{ unless } \nabla f = \vb{0}}
    \]

### Exercise 2

**Task.** Find and sketch the domain of \(f(x, y) = \sin^{-1}\!\left(\frac{x^2 + y^2}{4}\right)\).

??? success "Solution"
    **Condition.** The inverse sine \(\sin^{-1} u\) is defined only for \(-1 \le u \le 1\). Here \(u = \frac{x^2 + y^2}{4}\), so we need

    \[
    -1 \le \frac{x^2 + y^2}{4} \le 1 .
    \]

    **Solve.** The left inequality always holds, because \(\frac{x^2 + y^2}{4} \ge 0 > -1\). Multiply the right inequality by \(4 > 0\) (the direction stays):

    \[
    x^2 + y^2 \le 4 .
    \]

    **Describe.** \(x^2 + y^2\) is the square of the distance from \((x, y)\) to the origin, so the condition says that this distance is at most \(2\).

    \[
    \boxed{D = \{(x, y) : x^2 + y^2 \le 4\},\ \text{the closed disk of radius 2 centered at the origin}}
    \]

    The boundary circle \(x^2 + y^2 = 4\) is included (there \(u = 1\) and \(\sin^{-1} 1 = \frac{\pi}{2}\)).
    ![Domain of Exercise 2: the disk x^2 + y^2 <= 4, shaded, with its boundary circle drawn solid because it belongs to the domain.](../figures/15-review-ex02.svg){ .figure }

### Exercise 3

**Task.** Find and sketch the domain of \(f(x, y) = \sqrt{x - y^2}\).

??? success "Solution"
    **Condition.** A square root is a real number only when the expression under it is \(\ge 0\):

    \[
    x - y^2 \ge 0 \iff x \ge y^2 .
    \]

    **Describe.** The boundary is the curve \(x = y^2\), a parabola with vertex at the origin opening to the right (the \(x\)-axis is its axis). Test a point to see which side is in the domain: at \((1, 0)\), \(1 \ge 0\) is true, so the domain is the region to the right of (inside) the parabola. The parabola itself is included (there \(f = 0\)).

    \[
    \boxed{D = \{(x, y) : x \ge y^2\},\ \text{the parabola } x = y^2 \text{ and the region to its right}}
    \]
    ![Domain of Exercise 3: the region x >= y^2 to the right of the parabola x = y^2, shaded, with the parabola drawn solid (included).](../figures/15-review-ex03.svg){ .figure }

### Exercise 4

**Task.** Find and sketch the domain of \(f(x, y) = \ln xy\).

??? success "Solution"
    **Condition.** The natural logarithm is defined only for positive arguments:

    \[
    xy > 0 .
    \]

    **Solve.** A product of two numbers is positive exactly when both factors have the same sign and neither is \(0\):

    - \(x > 0\) and \(y > 0\) (first quadrant), or
    - \(x < 0\) and \(y < 0\) (third quadrant).

    Points on the axes have \(xy = 0\), so they are not in the domain.

    \[
    \boxed{D = \{(x, y) : xy > 0\},\ \text{the open first and third quadrants (axes excluded)}}
    \]
    ![Domain of Exercise 4: the first and third quadrants shaded; the coordinate axes are dashed because they are not in the domain.](../figures/15-review-ex04.svg){ .figure }

### Exercise 5

**Task.** Find and sketch the domain of \(f(x, y) = \sqrt{9x^2 + 4y^2 - 36}\).

??? success "Solution"
    **Condition.** The expression under the square root must be \(\ge 0\):

    \[
    9x^2 + 4y^2 - 36 \ge 0 \iff 9x^2 + 4y^2 \ge 36 .
    \]

    **Standard form.** Divide by \(36 > 0\):

    \[
    \frac{9x^2}{36} + \frac{4y^2}{36} \ge 1 \iff \frac{x^2}{4} + \frac{y^2}{9} \ge 1 .
    \]

    **Describe.** The boundary \(\frac{x^2}{4} + \frac{y^2}{9} = 1\) is an ellipse centered at the origin with \(x\)-intercepts \(\pm 2\) and \(y\)-intercepts \(\pm 3\). Test the origin: \(0 \ge 1\) is false, so the inside of the ellipse is **not** in the domain. The domain is the ellipse together with everything outside it.

    \[
    \boxed{D = \left\{(x, y) : \frac{x^2}{4} + \frac{y^2}{9} \ge 1\right\},\ \text{the ellipse and its outside}}
    \]
    ![Domain of Exercise 5: everything outside the ellipse x^2/4 + y^2/9 = 1 is shaded; the ellipse is solid (included) and its inside is white (excluded).](../figures/15-review-ex05.svg){ .figure }

### Exercise 6

**Task.** Describe the graph of \(f(x, y) = -\sqrt{x^2 + y^2}\) and give its domain and range.

??? success "Solution"
    **Domain.** \(x^2 + y^2 \ge 0\) for every point, so the square root is always defined.

    \[
    \text{Domain} = \R^2 .
    \]

    **Range.** \(\sqrt{x^2 + y^2}\) is the distance \(r\) from \((x, y)\) to the origin, so \(f = -r\). As \((x, y)\) ranges over the plane, \(r\) takes every value in \([0, \infty)\) (for example at the points \((r, 0)\)), so \(-r\) takes every value in \((-\infty, 0]\).

    **Graph.** Write \(z = -\sqrt{x^2 + y^2}\). Two observations:

    - \(z \le 0\) everywhere, and \(z = 0\) only at the origin;
    - squaring gives \(z^2 = x^2 + y^2\), the equation of a double cone with the \(z\)-axis as its axis. Our function keeps only the part with \(z \le 0\).

    The level curves \(f = c\) (for \(c < 0\)) are the circles \(x^2 + y^2 = c^2\) of radius \(\norm{c}\): the height drops by one unit for every unit of distance from the origin, so the sides are straight lines at \(45^\circ\).

    \[
    \boxed{\begin{gathered}\text{Lower half of the cone } z^2 = x^2 + y^2 \text{ (vertex at the origin, opening downward);} \\ \text{domain } \R^2,\ \text{range } (-\infty, 0]\end{gathered}}
    \]
    ![Graph of Exercise 6: the cone z = -sqrt(x^2 + y^2) opening downward from its vertex at the origin, drawn for x^2 + y^2 <= 4.](../figures/15-review-ex06.svg){ .figure }

### Exercise 7

**Task.** Describe the graph of \(g(x, y) = -\sqrt{x^2 + y^2 - 1}\) and give its domain and range.

??? success "Solution"
    **Domain.** The expression under the root must be \(\ge 0\):

    \[
    x^2 + y^2 - 1 \ge 0 \iff x^2 + y^2 \ge 1 ,
    \]

    the unit circle and everything outside it.

    **Range.** On the domain, \(x^2 + y^2 - 1\) takes every value in \([0, \infty)\) (at the points \((\sqrt{1 + s}, 0)\), \(s \ge 0\), it equals \(s\)). So \(\sqrt{x^2 + y^2 - 1}\) takes every value in \([0, \infty)\) and \(g\) takes every value in \((-\infty, 0]\).

    **Graph.** Put \(z = -\sqrt{x^2 + y^2 - 1}\). Then \(z \le 0\), and squaring gives

    \[
    z^2 = x^2 + y^2 - 1 \iff x^2 + y^2 - z^2 = 1 .
    \]

    This is a hyperboloid of one sheet with the \(z\)-axis as its axis; its trace in the plane \(z = 0\) is the unit circle (its narrowest part, the "waist"). The function keeps only the lower half \(z \le 0\). The level curves \(g = c\) (\(c \le 0\)) are the circles \(x^2 + y^2 = 1 + c^2\); far from the origin \(g \approx -\sqrt{x^2 + y^2}\), so the surface approaches the cone of Exercise 6.

    \[
    \boxed{\text{Lower half of the hyperboloid } x^2 + y^2 - z^2 = 1;\ \text{domain } x^2 + y^2 \ge 1,\ \text{range } (-\infty, 0]}
    \]
    ![Graph of Exercise 7: the lower half of the hyperboloid of one sheet x^2 + y^2 - z^2 = 1, starting at the unit circle in the xy-plane and opening downward, drawn for 1 <= x^2 + y^2 <= 4.](../figures/15-review-ex07.svg){ .figure }

### Exercise 8

**Task.** Sketch several level curves of \(f(x, y) = x^2 - y\), labeling at least two with their \(z\)-values.

??? success "Solution"
    **Level curves.** Set \(f(x, y) = c\) and solve for \(y\):

    \[
    x^2 - y = c \iff y = x^2 - c .
    \]

    Each level curve is the parabola \(y = x^2\) moved down by \(c\) units (up when \(c < 0\)). The vertex is at \((0, -c)\).

    **Some levels.**

    - \(c = 0\): \(y = x^2\), vertex \((0, 0)\);
    - \(c = 1\): \(y = x^2 - 1\), vertex \((0, -1)\);
    - \(c = 2\): \(y = x^2 - 2\), vertex \((0, -2)\);
    - \(c = -1\): \(y = x^2 + 1\), vertex \((0, 1)\);
    - \(c = -2\): \(y = x^2 + 2\), vertex \((0, 2)\).

    The value of \(f\) grows as we move down (decreasing \(y\)) with \(x\) fixed. All the parabolas are congruent; for equally spaced \(c\) they are equally spaced vertically.

    \[
    \boxed{\text{Level curves: the parabolas } y = x^2 - c \text{ with vertex } (0, -c)}
    \]
    ![Level curves of Exercise 8: the parabolas y = x^2 - c for c = -2, -1, 0, 1, 2 (red), each labeled with its value of z = c.](../figures/15-review-ex08.svg){ .figure }

### Exercise 9

**Task.** Sketch several level curves of \(f(x, y) = x^2 + 4y^2\), labeling at least two with their \(z\)-values.

??? success "Solution"
    **Level curves.** Set \(f(x, y) = c\):

    \[
    x^2 + 4y^2 = c .
    \]

    - \(c < 0\): no points, since \(x^2 + 4y^2 \ge 0\).
    - \(c = 0\): only the origin (\(x = 0\) and \(y = 0\)).
    - \(c > 0\): divide by \(c\):

    \[
    \frac{x^2}{c} + \frac{y^2}{c/4} = 1 ,
    \]

    an ellipse centered at the origin with \(x\)-intercepts \(\pm\sqrt{c}\) and \(y\)-intercepts \(\pm\frac{\sqrt{c}}{2}\). Each ellipse is twice as wide as it is tall.

    **Some levels.**

    - \(c = 1\): intercepts \((\pm 1, 0)\), \((0, \pm\frac12)\);
    - \(c = 4\): intercepts \((\pm 2, 0)\), \((0, \pm 1)\);
    - \(c = 9\): intercepts \((\pm 3, 0)\), \((0, \pm\frac32)\);
    - \(c = 16\): intercepts \((\pm 4, 0)\), \((0, \pm 2)\).

    For equally spaced values of \(c\), the ellipses get closer together farther out, because the surface (an elliptic paraboloid) gets steeper.

    \[
    \boxed{\text{Level curves: ellipses } \frac{x^2}{c} + \frac{y^2}{c/4} = 1\ (c > 0), \text{ and the origin for } c = 0}
    \]
    ![Level curves of Exercise 9: the ellipses x^2 + 4y^2 = c for c = 1, 4, 9, 16 (red), each labeled with its value of z = c.](../figures/15-review-ex09.svg){ .figure }

### Exercise 10

**Task.** Match the book's four level-curve plots (a)–(d) with its four surfaces (A)–(D). In words: plot (a) shows two families of ovals, one on each side of the \(y\)-axis, all squeezed together at the origin; plot (b) shows hyperbola-like curves in all four quadrants, bending around the axes, with no closed curves; plot (c) shows nested closed curves around the origin shaped like rounded squares; plot (d) shows closed teardrop-shaped loops in each of the four quadrants, pointing toward the origin. Surface (A) rises to a tall narrow peak at the origin over a nearly flat base; surface (B) is a single sheet with a high point at the center and "wings" sagging between the axes, without separate hills; surface (C) is wavy, with several hills and valleys; surface (D) is a bowl with flat bottom and a rounded-square rim.

??? success "Solution"
    A level-curve plot is the view from above of the horizontal slices of a surface. We use three features that can be read from both kinds of picture.

    **Closed level curves surround hills or pits.** A family of nested closed curves around a point means that the surface has a single high or low point there, with horizontal slices that are closed curves.

    **Crowded level curves mean steep parts.** Where many curves (for equally spaced heights) come close together, the height changes quickly.

    **Curves that are not closed mean no isolated peak there.** The slices run off to the edge of the picture.

    **(c) and (D).** Plot (c) is the only one with one family of nested closed curves around the origin, with no other features. The bowl (D) has horizontal slices that are closed curves around the \(z\)-axis, shaped like its rounded-square rim. So (c) matches (D).

    **(a) and (A).** In plot (a) all level curves are squeezed together near the origin, so the height changes very quickly there: the surface has a sharp spike at the origin and is flat farther away. Surface (A) has exactly that shape (a tall narrow peak over a nearly flat base). The two families of ovals on the two sides of the \(y\)-axis show that the slices through the peak are pinched along the \(y\)-axis, which is the crease visible at the top of (A). So (a) matches (A).

    **(d) and (C).** Plot (d) has a closed loop in each quadrant, so the surface has four separate hills or valleys, one over each quadrant. Of the two surfaces left, only (C) has several separate hills and valleys. So (d) matches (C).

    **(b) and (B).** Plot (b) has no closed curves: its curves run out to the edges in all four quadrants, bending around the axes. Surface (B) is a single sheet without separate hills, sagging between the axes. So (b) matches (B), which is also the only pair left.

    \[
    \boxed{\text{(a)–(A),\quad (b)–(B),\quad (c)–(D),\quad (d)–(C)}}
    \]

### Exercise 11

**Task.** Evaluate \(\lim_{(x, y) \to (4, -2)} (10x - 5y + 6xy)\).

??? success "Solution"
    **Method.** \(10x - 5y + 6xy\) is a polynomial in \(x\) and \(y\), so it is continuous on all of \(\R^2\), and its limit at any point is its value there (direct substitution).

    **Substitute** \(x = 4\), \(y = -2\):

    \[
    10(4) - 5(-2) + 6(4)(-2) = 40 + 10 - 48 = 2 .
    \]

    \[
    \boxed{\lim_{(x, y) \to (4, -2)} (10x - 5y + 6xy) = 2}
    \]

### Exercise 12

**Task.** Evaluate \(\lim_{(x, y) \to (1, 1)} \frac{xy}{x + y}\).

??? success "Solution"
    **Method.** \(\frac{xy}{x + y}\) is a rational function, continuous wherever its denominator is not \(0\). At \((1, 1)\) the denominator is \(1 + 1 = 2 \ne 0\), so the function is continuous at \((1, 1)\) and we may substitute.

    \[
    \frac{1 \cdot 1}{1 + 1} = \frac12 .
    \]

    \[
    \boxed{\lim_{(x, y) \to (1, 1)} \frac{xy}{x + y} = \frac12}
    \]

### Exercise 13

**Task.** Evaluate \(\lim_{(x, y) \to (0, 0)} \frac{x + y}{xy}\) or show that it does not exist.

??? success "Solution"
    **Substitution fails.** At \((0, 0)\) the denominator \(xy\) is \(0\), and so is the numerator: the form is \(\frac00\). The fraction does not factor in a way that cancels, so we test paths. The domain is \(xy \ne 0\) (no points on the axes), so each path must avoid the axes.

    **Path \(y = x\), \(x \ne 0\).** These points are in the domain since \(x \cdot x = x^2 \ne 0\). On this path

    \[
    \frac{x + y}{xy} = \frac{x + x}{x \cdot x} = \frac{2x}{x^2} = \frac{2}{x} .
    \]

    As \(x \to 0^+\), \(\frac{2}{x} \to +\infty\), and as \(x \to 0^-\), \(\frac{2}{x} \to -\infty\). The values are unbounded near the origin.

    **Conclusion.** A function that becomes unbounded along a path to \((0, 0)\) cannot approach a finite number \(L\) there, so the limit does not exist. (For a second view, on the path \(y = -x\), \(x \ne 0\), the values are \(\frac{0}{-x^2} = 0\); so the function takes the value \(0\) on one path and arbitrarily large values on another.)

    \[
    \boxed{\lim_{(x, y) \to (0, 0)} \frac{x + y}{xy} \text{ does not exist}}
    \]

### Exercise 14

**Task.** Evaluate \(\lim_{(x, y) \to (0, 0)} \frac{\sin xy}{x^2 + y^2}\) or show that it does not exist.

??? success "Solution"
    **Substitution fails.** At \((0, 0)\) we get \(\frac{\sin 0}{0} = \frac00\). The domain is every point except the origin, so every path through other points is allowed. We use the Two-Path Test.

    **Path 1: the \(x\)-axis, \(y = 0\), \(x \ne 0\).**

    \[
    \frac{\sin(x \cdot 0)}{x^2 + 0} = \frac{\sin 0}{x^2} = \frac{0}{x^2} = 0 \quad\Longrightarrow\quad \lim = 0 .
    \]

    **Path 2: the line \(y = x\), \(x \ne 0\).**

    \[
    \frac{\sin(x \cdot x)}{x^2 + x^2} = \frac{\sin x^2}{2x^2} = \frac12 \cdot \frac{\sin x^2}{x^2} .
    \]

    Put \(u = x^2\). As \(x \to 0\) with \(x \ne 0\), \(u \to 0\) with \(u > 0\), and \(\lim_{u \to 0} \frac{\sin u}{u} = 1\). So the limit along this path is \(\frac12 \cdot 1 = \frac12\).

    **Conclusion.** The two paths give \(0\) and \(\frac12\), two different numbers, so by the Two-Path Test the limit does not exist.

    \[
    \boxed{\lim_{(x, y) \to (0, 0)} \frac{\sin xy}{x^2 + y^2} \text{ does not exist}}
    \]

### Exercise 15

**Task.** Evaluate \(\lim_{(x, y) \to (-1, 1)} \frac{x^2 - y^2}{x^2 - xy - 2y^2}\).

??? success "Solution"
    **Substitution fails.** At \((-1, 1)\):

    \[
    x^2 - y^2 = 1 - 1 = 0, \qquad x^2 - xy - 2y^2 = 1 - (-1)(1) - 2 = 1 + 1 - 2 = 0 ,
    \]

    so the form is \(\frac00\). We factor.

    **Factor.** The numerator is a difference of squares: \(x^2 - y^2 = (x - y)(x + y)\). The denominator is a quadratic in \(x\) with \(y\) as a parameter; we need two numbers with product \(-2y^2\) and sum \(-y\), namely \(-2y\) and \(y\):

    \[
    x^2 - xy - 2y^2 = (x - 2y)(x + y) .
    \]

    Check: \((x - 2y)(x + y) = x^2 + xy - 2xy - 2y^2 = x^2 - xy - 2y^2\) \(\checkmark\).

    **Cancel.** At every point of the domain near \((-1, 1)\) the denominator is not \(0\), so \(x + y \ne 0\) there and we may cancel it:

    \[
    \frac{x^2 - y^2}{x^2 - xy - 2y^2} = \frac{(x - y)(x + y)}{(x - 2y)(x + y)} = \frac{x - y}{x - 2y} .
    \]

    **Substitute.** The new fraction is continuous at \((-1, 1)\) because \(x - 2y = -1 - 2 = -3 \ne 0\):

    \[
    \lim_{(x, y) \to (-1, 1)} \frac{x - y}{x - 2y} = \frac{-1 - 1}{-1 - 2} = \frac{-2}{-3} = \frac23 .
    \]

    \[
    \boxed{\lim_{(x, y) \to (-1, 1)} \frac{x^2 - y^2}{x^2 - xy - 2y^2} = \frac23}
    \]

### Exercise 16

**Task.** Evaluate \(\lim_{(x, y) \to (0, 0)} \frac{25x^6y^4}{\sin^2(x^3y^2)}\).

??? success "Solution"
    **Substitution fails:** both numerator and denominator are \(0\) at the origin. The domain is the set where \(\sin(x^3y^2) \ne 0\); near the origin this means \(x^3 y^2 \ne 0\), that is, \(x \ne 0\) and \(y \ne 0\).

    **Spot the single variable.** The numerator is \(25x^6y^4 = 25(x^3y^2)^2\). Put \(u = x^3y^2\):

    \[
    \frac{25x^6y^4}{\sin^2(x^3y^2)} = \frac{25u^2}{\sin^2 u} = 25\left(\frac{u}{\sin u}\right)^2 .
    \]

    **Limit of the new variable.** \(u = x^3y^2\) is a polynomial, so \(u \to 0^3 \cdot 0^2 = 0\) as \((x, y) \to (0, 0)\); and \(u \ne 0\) in the domain.

    **One-variable limit.** Since \(\lim_{u \to 0} \frac{\sin u}{u} = 1\), the reciprocal \(\frac{u}{\sin u} \to \frac11 = 1\), and

    \[
    \lim_{u \to 0} 25\left(\frac{u}{\sin u}\right)^2 = 25 \cdot 1^2 = 25 .
    \]

    By the rule for substitution of one variable, the two-variable limit has the same value.

    \[
    \boxed{\lim_{(x, y) \to (0, 0)} \frac{25x^6y^4}{\sin^2(x^3y^2)} = 25}
    \]

### Exercise 17

**Task.** Evaluate \(\lim_{(x, y, z) \to (2, 2, 3)} \frac{x^2z - 3x^2 - y^2z + 3y^2}{xz - 3x - yz + 3y}\).

??? success "Solution"
    **Substitution fails.** At \((2, 2, 3)\):

    \[
    \text{numerator} = 4 \cdot 3 - 12 - 4 \cdot 3 + 12 = 0, \qquad \text{denominator} = 6 - 6 - 6 + 6 = 0 .
    \]

    **Factor by grouping.** In the numerator, group the terms with \(x^2\) and with \(y^2\):

    \[
    x^2z - 3x^2 - y^2z + 3y^2 = x^2(z - 3) - y^2(z - 3) = (x^2 - y^2)(z - 3) = (x - y)(x + y)(z - 3) .
    \]

    In the denominator, group the terms with \(x\) and with \(y\):

    \[
    xz - 3x - yz + 3y = x(z - 3) - y(z - 3) = (x - y)(z - 3) .
    \]

    **Cancel.** In the domain the denominator \((x - y)(z - 3)\) is not \(0\), so both \(x - y \ne 0\) and \(z - 3 \ne 0\), and we may cancel both factors:

    \[
    \frac{(x - y)(x + y)(z - 3)}{(x - y)(z - 3)} = x + y .
    \]

    **Substitute.** \(x + y\) is a polynomial, continuous everywhere:

    \[
    \lim_{(x, y, z) \to (2, 2, 3)} (x + y) = 2 + 2 = 4 .
    \]

    \[
    \boxed{\lim_{(x, y, z) \to (2, 2, 3)} \frac{x^2z - 3x^2 - y^2z + 3y^2}{xz - 3x - yz + 3y} = 4}
    \]

### Exercise 18

**Task.** Evaluate \(\lim_{(x, y, z) \to (3, 4, 7)} \frac{\sqrt{x + y} - \sqrt{z}}{x + y - z}\).

??? success "Solution"
    **Substitution fails.** At \((3, 4, 7)\): \(\sqrt{3 + 4} - \sqrt7 = 0\) and \(3 + 4 - 7 = 0\). The domain is \(x + y \ge 0\), \(z \ge 0\), \(x + y \ne z\).

    **Factor the denominator as a difference of squares.** For \(x + y \ge 0\) and \(z \ge 0\),

    \[
    x + y - z = \left(\sqrt{x + y}\right)^2 - \left(\sqrt{z}\right)^2 = \left(\sqrt{x + y} - \sqrt{z}\right)\left(\sqrt{x + y} + \sqrt{z}\right) .
    \]

    (This is the same as multiplying numerator and denominator by the conjugate \(\sqrt{x + y} + \sqrt z\).)

    **Cancel.** In the domain \(x + y \ne z\), so \(\sqrt{x + y} \ne \sqrt z\), and the factor \(\sqrt{x + y} - \sqrt z\) is not \(0\):

    \[
    \frac{\sqrt{x + y} - \sqrt{z}}{x + y - z} = \frac{\sqrt{x + y} - \sqrt{z}}{\left(\sqrt{x + y} - \sqrt{z}\right)\left(\sqrt{x + y} + \sqrt{z}\right)} = \frac{1}{\sqrt{x + y} + \sqrt{z}} .
    \]

    **Substitute.** The new expression is continuous at \((3, 4, 7)\) (its denominator is \(\sqrt7 + \sqrt7 \ne 0\)):

    \[
    \lim_{(x, y, z) \to (3, 4, 7)} \frac{1}{\sqrt{x + y} + \sqrt{z}} = \frac{1}{\sqrt7 + \sqrt7} = \frac{1}{2\sqrt7} = \frac{\sqrt7}{14} \approx 0.189 .
    \]

    \[
    \boxed{\lim_{(x, y, z) \to (3, 4, 7)} \frac{\sqrt{x + y} - \sqrt{z}}{x + y - z} = \frac{1}{2\sqrt7} = \frac{\sqrt7}{14}}
    \]

### Exercise 19

**Task.** At what points of \(\R^2\) is \(f(x, y) = \ln(y - x^2 - 1)\) continuous?

??? success "Solution"
    **Pieces.** \(f\) is a composition: the inner function \(g(x, y) = y - x^2 - 1\) is a polynomial, continuous on \(\R^2\); the outer function \(\ln u\) is continuous for \(u > 0\). A composition of continuous functions is continuous wherever it is defined.

    **Where it is defined.**

    \[
    y - x^2 - 1 > 0 \iff y > x^2 + 1 .
    \]

    The boundary \(y = x^2 + 1\) is a parabola opening upward with vertex \((0, 1)\); the condition describes the points strictly above it (for example \((0, 2)\): \(2 > 1\) \(\checkmark\)). The parabola itself is excluded, because there \(\ln 0\) is undefined.

    \[
    \boxed{f \text{ is continuous on } \{(x, y) : y > x^2 + 1\},\ \text{the region above the parabola } y = x^2 + 1}
    \]
    ![Exercise 19: f is continuous on the shaded region above the parabola y = x^2 + 1; the parabola is dashed because it is excluded.](../figures/15-review-ex19.svg){ .figure }

### Exercise 20

**Task.** At what points of \(\R^2\) is \(g(x, y) = \frac{1}{x^2 + y^2}\) continuous?

??? success "Solution"
    **Method.** \(g\) is a rational function (a quotient of the polynomials \(1\) and \(x^2 + y^2\)), so it is continuous at every point where the denominator is not \(0\).

    **Zeros of the denominator.** \(x^2 + y^2 = 0\) holds only when \(x^2 = 0\) and \(y^2 = 0\) (a sum of two nonnegative numbers is \(0\) only if both are \(0\)), that is, only at \((0, 0)\).

    At the origin \(g\) is not defined (and it grows without bound nearby), so it is not continuous there.

    \[
    \boxed{g \text{ is continuous at every point of } \R^2 \text{ except } (0, 0)}
    \]

### Exercise 21

**Task.** Find the first partial derivatives of \(f(x, y) = 3x^2y^5\).

??? success "Solution"
    **\(f_x\):** treat \(y\) (and so \(y^5\)) as a constant and use the Power Rule on \(x^2\):

    \[
    f_x = 3y^5 \cdot \frac{\partial}{\partial x}\left(x^2\right) = 3y^5 \cdot 2x = 6xy^5 .
    \]

    **\(f_y\):** treat \(x\) (and so \(3x^2\)) as a constant and use the Power Rule on \(y^5\):

    \[
    f_y = 3x^2 \cdot \frac{\partial}{\partial y}\left(y^5\right) = 3x^2 \cdot 5y^4 = 15x^2y^4 .
    \]

    \[
    \boxed{f_x = 6xy^5, \qquad f_y = 15x^2y^4}
    \]

### Exercise 22

**Task.** Find the first partial derivatives of \(g(x, y, z) = 4xyz^2 - \frac{3x}{y}\).

??? success "Solution"
    The domain is \(y \ne 0\). Write \(\frac{3x}{y} = 3x\,y^{-1}\).

    **\(g_x\)** (\(y\), \(z\) constant): \(4yz^2\) and \(\frac{3}{y}\) are constant factors.

    \[
    g_x = 4yz^2 \cdot 1 - \frac{3}{y} \cdot 1 = 4yz^2 - \frac{3}{y} .
    \]

    **\(g_y\)** (\(x\), \(z\) constant): use \(\frac{d}{dy} y^{-1} = -y^{-2}\).

    \[
    g_y = 4xz^2 \cdot 1 - 3x \cdot \left(-y^{-2}\right) = 4xz^2 + \frac{3x}{y^2} .
    \]

    **\(g_z\)** (\(x\), \(y\) constant): the term \(\frac{3x}{y}\) does not contain \(z\), so its derivative is \(0\).

    \[
    g_z = 4xy \cdot 2z - 0 = 8xyz .
    \]

    \[
    \boxed{g_x = 4yz^2 - \frac{3}{y}, \qquad g_y = 4xz^2 + \frac{3x}{y^2}, \qquad g_z = 8xyz}
    \]

### Exercise 23

**Task.** Find the first partial derivatives of \(f(x, y) = \frac{x^2}{x^2 + y^2}\).

??? success "Solution"
    The domain is \((x, y) \ne (0, 0)\). We use the Quotient Rule \(\left(\frac{N}{D}\right)' = \frac{N'D - ND'}{D^2}\) with \(N = x^2\), \(D = x^2 + y^2\).

    **\(f_x\)** (\(y\) constant): \(N_x = 2x\), \(D_x = 2x\).

    \[
    f_x = \frac{2x(x^2 + y^2) - x^2 \cdot 2x}{(x^2 + y^2)^2} = \frac{2x^3 + 2xy^2 - 2x^3}{(x^2 + y^2)^2} = \frac{2xy^2}{(x^2 + y^2)^2} .
    \]

    **\(f_y\)** (\(x\) constant): \(N_y = 0\), \(D_y = 2y\).

    \[
    f_y = \frac{0 \cdot (x^2 + y^2) - x^2 \cdot 2y}{(x^2 + y^2)^2} = -\frac{2x^2y}{(x^2 + y^2)^2} .
    \]

    \[
    \boxed{f_x = \frac{2xy^2}{(x^2 + y^2)^2}, \qquad f_y = -\frac{2x^2y}{(x^2 + y^2)^2}}
    \]

    **Check.** \(x f_x + y f_y = \frac{2x^2y^2 - 2x^2y^2}{(x^2 + y^2)^2} = 0\), as it must be: \(f\) does not change when \(x\) and \(y\) are multiplied by the same number (it has the same value on each line through the origin), so its rate of change along the radial direction \(\ang{x, y}\) is \(0\).

### Exercise 24

**Task.** Find the first partial derivatives of \(g(x, y, z) = \frac{xyz}{x + y}\).

??? success "Solution"
    The domain is \(x + y \ne 0\).

    **\(g_x\)** (\(y\), \(z\) constant): Quotient Rule with \(N = xyz\), \(N_x = yz\), \(D = x + y\), \(D_x = 1\).

    \[
    g_x = \frac{yz(x + y) - xyz \cdot 1}{(x + y)^2} = \frac{xyz + y^2z - xyz}{(x + y)^2} = \frac{y^2z}{(x + y)^2} .
    \]

    **\(g_y\)** (\(x\), \(z\) constant): \(N_y = xz\), \(D_y = 1\).

    \[
    g_y = \frac{xz(x + y) - xyz \cdot 1}{(x + y)^2} = \frac{x^2z + xyz - xyz}{(x + y)^2} = \frac{x^2z}{(x + y)^2} .
    \]

    **\(g_z\)** (\(x\), \(y\) constant): the factor \(\frac{xy}{x + y}\) is a constant, and \(\frac{d}{dz} z = 1\).

    \[
    g_z = \frac{xy}{x + y} .
    \]

    \[
    \boxed{g_x = \frac{y^2z}{(x + y)^2}, \qquad g_y = \frac{x^2z}{(x + y)^2}, \qquad g_z = \frac{xy}{x + y}}
    \]

### Exercise 25

**Task.** Find the first partial derivatives of \(f(x, y) = xye^{xy}\).

??? success "Solution"
    **\(f_x\)** (\(y\) constant): Product Rule on \(x \cdot e^{xy}\) with the constant factor \(y\); by the Chain Rule \(\frac{\partial}{\partial x} e^{xy} = e^{xy} \cdot y\).

    \[
    f_x = y\left[1 \cdot e^{xy} + x \cdot y e^{xy}\right] = ye^{xy} + xy^2e^{xy} = ye^{xy}(1 + xy) .
    \]

    **\(f_y\)** (\(x\) constant): in the same way, \(\frac{\partial}{\partial y} e^{xy} = x e^{xy}\).

    \[
    f_y = x\left[1 \cdot e^{xy} + y \cdot x e^{xy}\right] = xe^{xy} + x^2ye^{xy} = xe^{xy}(1 + xy) .
    \]

    \[
    \boxed{f_x = y(1 + xy)e^{xy}, \qquad f_y = x(1 + xy)e^{xy}}
    \]

### Exercise 26

**Task.** Find the first partial derivatives of \(g(u, v) = u\cos v - v\sin u\).

??? success "Solution"
    **\(g_u\)** (\(v\) constant): \(\cos v\) and \(v\) are constant factors.

    \[
    g_u = \cos v \cdot 1 - v \cdot \cos u = \cos v - v\cos u .
    \]

    **\(g_v\)** (\(u\) constant): \(u\) and \(\sin u\) are constant factors.

    \[
    g_v = u \cdot (-\sin v) - 1 \cdot \sin u = -u\sin v - \sin u .
    \]

    \[
    \boxed{g_u = \cos v - v\cos u, \qquad g_v = -u\sin v - \sin u}
    \]

### Exercise 27

**Task.** Find the four second partial derivatives of \(f(x, y) = e^{2xy}\).

??? success "Solution"
    **First derivatives** (Chain Rule, the inner function is \(2xy\)):

    \[
    f_x = e^{2xy} \cdot 2y = 2ye^{2xy}, \qquad f_y = e^{2xy} \cdot 2x = 2xe^{2xy} .
    \]

    **\(f_{xx} = (f_x)_x\)** (\(y\) constant, so \(2y\) is a constant factor):

    \[
    f_{xx} = 2y \cdot e^{2xy} \cdot 2y = 4y^2e^{2xy} .
    \]

    **\(f_{yy} = (f_y)_y\)** (\(x\) constant):

    \[
    f_{yy} = 2x \cdot e^{2xy} \cdot 2x = 4x^2e^{2xy} .
    \]

    **\(f_{xy} = (f_x)_y\)**: Product Rule on \(2y \cdot e^{2xy}\) with respect to \(y\):

    \[
    f_{xy} = 2 \cdot e^{2xy} + 2y \cdot 2xe^{2xy} = 2e^{2xy} + 4xye^{2xy} = 2(1 + 2xy)e^{2xy} .
    \]

    **\(f_{yx} = (f_y)_x\)**: Product Rule on \(2x \cdot e^{2xy}\) with respect to \(x\):

    \[
    f_{yx} = 2 \cdot e^{2xy} + 2x \cdot 2ye^{2xy} = 2(1 + 2xy)e^{2xy} .
    \]

    The mixed derivatives agree, as Clairaut's Theorem predicts (they are continuous everywhere).

    \[
    \boxed{f_{xx} = 4y^2e^{2xy}, \quad f_{yy} = 4x^2e^{2xy}, \quad f_{xy} = f_{yx} = 2(1 + 2xy)e^{2xy}}
    \]

### Exercise 28

**Task.** Find the four second partial derivatives of \(H(p, r) = p^2\sqrt{p + 2r}\).

??? success "Solution"
    The domain is \(p + 2r \ge 0\); the derivatives below are for \(p + 2r > 0\), where the square root can be differentiated. Write \(S = p + 2r\), so \(H = p^2 S^{1/2}\), with \(S_p = 1\) and \(S_r = 2\).

    **First derivatives.**

    \(H_p\): Product Rule, and \(\frac{\partial}{\partial p} S^{1/2} = \frac12 S^{-1/2} \cdot 1\):

    \[
    H_p = 2pS^{1/2} + p^2 \cdot \frac12 S^{-1/2} = 2p\sqrt{p + 2r} + \frac{p^2}{2\sqrt{p + 2r}} .
    \]

    Over the common denominator \(2\sqrt S\): \(H_p = \frac{4pS + p^2}{2\sqrt S} = \frac{4p(p + 2r) + p^2}{2\sqrt{p + 2r}} = \frac{5p^2 + 8pr}{2\sqrt{p + 2r}}\).

    \(H_r\): \(p^2\) is a constant factor, and \(\frac{\partial}{\partial r} S^{1/2} = \frac12 S^{-1/2} \cdot 2 = S^{-1/2}\):

    \[
    H_r = p^2 (p + 2r)^{-1/2} = \frac{p^2}{\sqrt{p + 2r}} .
    \]

    **\(H_{pp}\).** Differentiate \(H_p = 2pS^{1/2} + \frac12 p^2 S^{-1/2}\) with respect to \(p\), using the Product Rule on each term:

    \[
    H_{pp} = 2S^{1/2} + 2p \cdot \frac12 S^{-1/2} + p S^{-1/2} + \frac12 p^2 \cdot \left(-\frac12\right) S^{-3/2} = 2S^{1/2} + 2pS^{-1/2} - \frac14 p^2 S^{-3/2} .
    \]

    Over the common denominator \(4S^{3/2}\):

    \[
    H_{pp} = \frac{8S^2 + 8pS - p^2}{4S^{3/2}} .
    \]

    With \(S = p + 2r\): \(8S^2 = 8p^2 + 32pr + 32r^2\) and \(8pS = 8p^2 + 16pr\), so the numerator is \(8p^2 + 32pr + 32r^2 + 8p^2 + 16pr - p^2 = 15p^2 + 48pr + 32r^2\).

    **\(H_{rr}\).** Differentiate \(H_r = p^2 S^{-1/2}\) with respect to \(r\):

    \[
    H_{rr} = p^2 \cdot \left(-\frac12\right) S^{-3/2} \cdot 2 = -p^2 (p + 2r)^{-3/2} = -\frac{p^2}{(p + 2r)^{3/2}} .
    \]

    **\(H_{pr} = (H_p)_r\).** Differentiate \(H_p = 2pS^{1/2} + \frac12 p^2 S^{-1/2}\) with respect to \(r\) (\(p\) constant):

    \[
    H_{pr} = 2p \cdot \frac12 S^{-1/2} \cdot 2 + \frac12 p^2 \cdot \left(-\frac12\right) S^{-3/2} \cdot 2 = 2pS^{-1/2} - \frac12 p^2 S^{-3/2} = \frac{4pS - p^2}{2S^{3/2}} = \frac{3p^2 + 8pr}{2(p + 2r)^{3/2}} .
    \]

    **\(H_{rp} = (H_r)_p\).** Differentiate \(H_r = p^2 S^{-1/2}\) with respect to \(p\) (Product Rule):

    \[
    H_{rp} = 2pS^{-1/2} + p^2 \cdot \left(-\frac12\right) S^{-3/2} \cdot 1 = 2pS^{-1/2} - \frac12 p^2 S^{-3/2} ,
    \]

    the same expression as \(H_{pr}\), as Clairaut's Theorem predicts.

    \[
    \boxed{\begin{gathered}
    H_{pp} = \frac{15p^2 + 48pr + 32r^2}{4(p + 2r)^{3/2}}, \qquad H_{rr} = -\frac{p^2}{(p + 2r)^{3/2}}, \\
    H_{pr} = H_{rp} = \frac{3p^2 + 8pr}{2(p + 2r)^{3/2}}
    \end{gathered}}
    \]

### Exercise 29

**Task.** Verify that \(u(x, y) = y(3x^2 - y^2)\) satisfies Laplace's equation \(u_{xx} + u_{yy} = 0\).

??? success "Solution"
    **Expand.** \(u = 3x^2y - y^3\).

    **Derivatives in \(x\)** (\(y\) constant):

    \[
    u_x = 6xy, \qquad u_{xx} = 6y .
    \]

    **Derivatives in \(y\)** (\(x\) constant):

    \[
    u_y = 3x^2 - 3y^2, \qquad u_{yy} = -6y .
    \]

    **Add.**

    \[
    u_{xx} + u_{yy} = 6y + (-6y) = 0 \quad\text{for all } (x, y) .
    \]

    \[
    \boxed{u_{xx} + u_{yy} = 6y - 6y = 0,\ \text{so } u \text{ satisfies Laplace's equation on } \R^2}
    \]

### Exercise 30

**Task.** Verify that \(u(x, y) = \ln(x^2 + y^2)\) satisfies Laplace's equation \(u_{xx} + u_{yy} = 0\).

??? success "Solution"
    The domain is \((x, y) \ne (0, 0)\). Write \(Q = x^2 + y^2\).

    **Derivatives in \(x\).** Chain Rule: \(u_x = \frac{1}{Q} \cdot 2x = \frac{2x}{x^2 + y^2}\). Quotient Rule for \(u_{xx}\) (\(N = 2x\), \(N_x = 2\), \(D = Q\), \(D_x = 2x\)):

    \[
    u_{xx} = \frac{2(x^2 + y^2) - 2x \cdot 2x}{(x^2 + y^2)^2} = \frac{2x^2 + 2y^2 - 4x^2}{(x^2 + y^2)^2} = \frac{2y^2 - 2x^2}{(x^2 + y^2)^2} .
    \]

    **Derivatives in \(y\).** In the same way \(u_y = \frac{2y}{x^2 + y^2}\), and with \(N = 2y\), \(N_y = 2\), \(D_y = 2y\):

    \[
    u_{yy} = \frac{2(x^2 + y^2) - 2y \cdot 2y}{(x^2 + y^2)^2} = \frac{2x^2 - 2y^2}{(x^2 + y^2)^2} .
    \]

    **Add.**

    \[
    u_{xx} + u_{yy} = \frac{(2y^2 - 2x^2) + (2x^2 - 2y^2)}{(x^2 + y^2)^2} = \frac{0}{(x^2 + y^2)^2} = 0 .
    \]

    \[
    \boxed{u_{xx} + u_{yy} = 0 \text{ for all } (x, y) \ne (0, 0)}
    \]

### Exercise 31

**Task.** Two spheres with the same center have radii \(r < R\); the region between them has volume \(V(r, R) = \frac{4\pi}{3}(R^3 - r^3)\). (a) Predict the signs of \(V_R\) and \(V_r\). (b) Compute \(V_r\) and \(V_R\) and compare. (c) With \(R = 3\) and \(r = 1\), does \(V\) change more when \(R\) increases by \(0.1\) or when \(r\) decreases by \(0.1\)?

??? success "Solution"
    **(a) Intuition.** With \(r\) fixed, making the outer sphere larger adds a layer to the shell, so \(V\) increases as \(R\) increases: \(V_R > 0\). With \(R\) fixed, making the inner sphere larger removes material from the inside of the shell, so \(V\) decreases as \(r\) increases (up to \(r = R\), where \(V = 0\)): \(V_r < 0\).

    \[
    \boxed{\text{(a) } V_R > 0,\quad V_r < 0}
    \]

    **(b) Compute.** \(V = \frac{4\pi}{3}R^3 - \frac{4\pi}{3}r^3\).

    \[
    V_R = \frac{4\pi}{3} \cdot 3R^2 - 0 = 4\pi R^2, \qquad V_r = 0 - \frac{4\pi}{3} \cdot 3r^2 = -4\pi r^2 .
    \]

    For \(R > 0\), \(V_R = 4\pi R^2 > 0\), and for \(r > 0\), \(V_r = -4\pi r^2 < 0\). Both agree with part (a). (\(4\pi R^2\) is the area of the outer sphere: adding a thin layer of thickness \(dR\) adds about area times thickness.)

    \[
    \boxed{\text{(b) } V_R = 4\pi R^2 > 0,\quad V_r = -4\pi r^2 < 0 \text{ (consistent with (a))}}
    \]

    **(c) Compare with differentials.** The change is approximately \(dV = V_R \dd R + V_r \dd r\). At \(R = 3\), \(r = 1\):

    \[
    V_R(1, 3) = 4\pi \cdot 9 = 36\pi, \qquad V_r(1, 3) = -4\pi \cdot 1 = -4\pi .
    \]

    - Increase \(R\) by \(0.1\) (\(dR = 0.1\), \(dr = 0\)): \(dV = 36\pi \cdot 0.1 = 3.6\pi \approx 11.31\).
    - Decrease \(r\) by \(0.1\) (\(dr = -0.1\), \(dR = 0\)): \(dV = -4\pi \cdot (-0.1) = 0.4\pi \approx 1.26\).

    The first change is \(9\) times the second, because the outer sphere has \(9\) times the area of the inner one.

    **Exact values (check).** \(V(1, 3.1) - V(1, 3) = \frac{4\pi}{3}(3.1^3 - 3^3) = \frac{4\pi}{3}(2.791) \approx 11.69\); \(V(0.9, 3) - V(1, 3) = \frac{4\pi}{3}(1 - 0.729) = \frac{4\pi}{3}(0.271) \approx 1.14\). Same conclusion.

    \[
    \boxed{\text{(c) Increasing } R \text{ by } 0.1 \text{ changes } V \text{ more: } \approx 3.6\pi \approx 11.3 \text{ versus } \approx 0.4\pi \approx 1.3}
    \]

### Exercise 32

**Task.** Use the Chain Rule to find \(w'(t)\) for \(w = x\cos yz\), \(x = t^2 + 1\), \(y = t\), \(z = t^3\).

??? success "Solution"
    **Theorem.** \(w = x\cos(yz)\) is built from polynomials and cosine, so its partial derivatives are continuous and \(w\) is differentiable; \(x\), \(y\), \(z\) are differentiable functions of \(t\). Theorem 15.7 gives

    \[
    w'(t) = w_x\, x'(t) + w_y\, y'(t) + w_z\, z'(t) .
    \]

    **Pieces.**

    \[
    w_x = \cos(yz), \qquad w_y = x \cdot (-\sin(yz)) \cdot z = -xz\sin(yz), \qquad w_z = x \cdot (-\sin(yz)) \cdot y = -xy\sin(yz),
    \]

    \[
    x'(t) = 2t, \qquad y'(t) = 1, \qquad z'(t) = 3t^2 .
    \]

    **Chain Rule.**

    \[
    w'(t) = 2t\cos(yz) - xz\sin(yz) - 3t^2 xy\sin(yz) .
    \]

    **Substitute** \(x = t^2 + 1\), \(y = t\), \(z = t^3\), so \(yz = t^4\):

    \[
    \begin{aligned}
    w'(t) &= 2t\cos t^4 - (t^2 + 1)t^3\sin t^4 - 3t^2(t^2 + 1)t\sin t^4 \\
    &= 2t\cos t^4 - (t^2 + 1)\left(t^3 + 3t^3\right)\sin t^4 \\
    &= 2t\cos t^4 - 4t^3(t^2 + 1)\sin t^4 .
    \end{aligned}
    \]

    \[
    \boxed{w'(t) = 2t\cos t^4 - 4t^3(t^2 + 1)\sin t^4}
    \]

    **Check.** Substituting first, \(w = (t^2 + 1)\cos t^4\); the Product Rule gives \(w' = 2t\cos t^4 + (t^2 + 1)(-\sin t^4)(4t^3)\), the same \(\checkmark\).

### Exercise 33

**Task.** Use the Chain Rule to find \(w'(t)\) for \(w = z\ln(x^2 + y^2)\), \(x = 3e^t\), \(y = 4e^t\), \(z = t\).

??? success "Solution"
    **Theorem.** \(w\) is differentiable where \(x^2 + y^2 > 0\), which holds on the path because \(x = 3e^t > 0\). Theorem 15.7 gives \(w' = w_x x' + w_y y' + w_z z'\).

    **Pieces.**

    \[
    w_x = z \cdot \frac{2x}{x^2 + y^2}, \qquad w_y = z \cdot \frac{2y}{x^2 + y^2}, \qquad w_z = \ln(x^2 + y^2),
    \]

    \[
    x' = 3e^t, \qquad y' = 4e^t, \qquad z' = 1 .
    \]

    **On the path.** \(x^2 + y^2 = 9e^{2t} + 16e^{2t} = 25e^{2t}\).

    **Chain Rule.**

    \[
    w'(t) = \frac{2z\left(x \cdot 3e^t + y \cdot 4e^t\right)}{x^2 + y^2} + \ln(x^2 + y^2) \cdot 1 = \frac{2t\left(9e^{2t} + 16e^{2t}\right)}{25e^{2t}} + \ln\left(25e^{2t}\right) .
    \]

    Simplify: the fraction is \(\frac{2t \cdot 25e^{2t}}{25e^{2t}} = 2t\), and \(\ln(25e^{2t}) = \ln 25 + \ln e^{2t} = \ln 25 + 2t\). So

    \[
    w'(t) = 2t + \ln 25 + 2t = 4t + \ln 25 .
    \]

    \[
    \boxed{w'(t) = 4t + \ln 25 = 4t + 2\ln 5}
    \]

    **Check.** Substituting first, \(w = t\ln(25e^{2t}) = t\ln 25 + 2t^2\), so \(w' = \ln 25 + 4t\) \(\checkmark\).

### Exercise 34

**Task.** Use the Chain Rule to find \(w_s\), \(w_t\), \(w_{ss}\), \(w_{tt}\) and \(w_{st}\) for \(w = xyz\), \(x = 2st\), \(y = st^2\), \(z = s^2t\).

??? success "Solution"
    **Theorem.** \(w = xyz\) is a polynomial (differentiable), and \(x\), \(y\), \(z\) are polynomials in \(s\) and \(t\). Theorem 15.8 gives

    \[
    w_s = w_x x_s + w_y y_s + w_z z_s, \qquad w_t = w_x x_t + w_y y_t + w_z z_t .
    \]

    **Pieces.**

    \[
    w_x = yz, \quad w_y = xz, \quad w_z = xy; \qquad x_s = 2t,\ y_s = t^2,\ z_s = 2st; \qquad x_t = 2s,\ y_t = 2st,\ z_t = s^2 .
    \]

    In terms of \(s\) and \(t\):

    \[
    yz = st^2 \cdot s^2t = s^3t^3, \qquad xz = 2st \cdot s^2t = 2s^3t^2, \qquad xy = 2st \cdot st^2 = 2s^2t^3 .
    \]

    **\(w_s\).**

    \[
    w_s = s^3t^3 \cdot 2t + 2s^3t^2 \cdot t^2 + 2s^2t^3 \cdot 2st = 2s^3t^4 + 2s^3t^4 + 4s^3t^4 = 8s^3t^4 .
    \]

    **\(w_t\).**

    \[
    w_t = s^3t^3 \cdot 2s + 2s^3t^2 \cdot 2st + 2s^2t^3 \cdot s^2 = 2s^4t^3 + 4s^4t^3 + 2s^4t^3 = 8s^4t^3 .
    \]

    **Second derivatives.** \(w_s\) and \(w_t\) are now written in \(s\) and \(t\) only, so we differentiate them directly.

    \[
    w_{ss} = \frac{\partial}{\partial s}\left(8s^3t^4\right) = 24s^2t^4, \qquad w_{tt} = \frac{\partial}{\partial t}\left(8s^4t^3\right) = 24s^4t^2,
    \]

    \[
    w_{st} = \frac{\partial}{\partial t}\left(w_s\right) = \frac{\partial}{\partial t}\left(8s^3t^4\right) = 32s^3t^3 .
    \]

    (Also \(w_{ts} = \frac{\partial}{\partial s}(8s^4t^3) = 32s^3t^3\), the same, as Clairaut's Theorem predicts.)

    \[
    \boxed{w_s = 8s^3t^4,\quad w_t = 8s^4t^3,\quad w_{ss} = 24s^2t^4,\quad w_{tt} = 24s^4t^2,\quad w_{st} = 32s^3t^3}
    \]

    **Check.** Substituting first, \(w = (2st)(st^2)(s^2t) = 2s^4t^4\); then \(w_s = 8s^3t^4\) and \(w_t = 8s^4t^3\) \(\checkmark\).

### Exercise 35

**Task.** Use the Chain Rule to find \(w_r\), \(w_s\) and \(w_t\) for \(w = \ln(xy^2)\), \(x = rst\), \(y = r + s\).

??? success "Solution"
    **Domain and a simpler form.** \(w\) needs \(xy^2 > 0\), that is, \(x > 0\) and \(y \ne 0\). There \(\ln(xy^2) = \ln x + \ln y^2 = \ln x + 2\ln\norm{y}\), and since \(\frac{d}{dy}\ln\norm{y} = \frac1y\) for \(y \ne 0\):

    \[
    w_x = \frac{1}{x}, \qquad w_y = \frac{2}{y} .
    \]

    (Directly: \(w_x = \frac{y^2}{xy^2} = \frac1x\) and \(w_y = \frac{2xy}{xy^2} = \frac2y\).)

    **Inner derivatives.**

    \[
    x_r = st, \quad x_s = rt, \quad x_t = rs; \qquad y_r = 1, \quad y_s = 1, \quad y_t = 0 .
    \]

    **Theorem 15.8** (now with three independent variables \(r\), \(s\), \(t\), one formula for each):

    \[
    w_r = w_x x_r + w_y y_r = \frac{st}{rst} + \frac{2}{r + s} \cdot 1 = \frac1r + \frac{2}{r + s},
    \]

    \[
    w_s = w_x x_s + w_y y_s = \frac{rt}{rst} + \frac{2}{r + s} \cdot 1 = \frac1s + \frac{2}{r + s},
    \]

    \[
    w_t = w_x x_t + w_y y_t = \frac{rs}{rst} + \frac{2}{r + s} \cdot 0 = \frac1t .
    \]

    \[
    \boxed{w_r = \frac1r + \frac{2}{r + s}, \qquad w_s = \frac1s + \frac{2}{r + s}, \qquad w_t = \frac1t}
    \]

    (valid where \(rst > 0\) and \(r + s \ne 0\)).

### Exercise 36

**Task.** Use Theorem 15.9 to find \(\frac{dy}{dx}\) for \(2x^2 + 3xy - 3y^4 = 2\).

??? success "Solution"
    **Write as \(F(x, y) = 0\).**

    \[
    F(x, y) = 2x^2 + 3xy - 3y^4 - 2 .
    \]

    \(F\) is a polynomial, so it is differentiable.

    **Partial derivatives.**

    \[
    F_x = 4x + 3y, \qquad F_y = 3x - 12y^3 .
    \]

    **Theorem 15.9** (where \(F_y \ne 0\)):

    \[
    \frac{dy}{dx} = -\frac{F_x}{F_y} = -\frac{4x + 3y}{3x - 12y^3} .
    \]

    \[
    \boxed{\frac{dy}{dx} = -\frac{4x + 3y}{3x - 12y^3} = \frac{4x + 3y}{12y^3 - 3x} \quad (3x - 12y^3 \ne 0)}
    \]

    **Check by ordinary implicit differentiation.** Differentiate both sides with respect to \(x\), with \(y = y(x)\): \(4x + 3y + 3xy' - 12y^3y' = 0\), so \(y'(3x - 12y^3) = -(4x + 3y)\), the same \(\checkmark\).

### Exercise 37

**Task.** Use Theorem 15.9 to find \(\frac{dy}{dx}\) for \(y\ln(x^2 + y^2) = 4\).

??? success "Solution"
    **Write as \(F(x, y) = 0\).**

    \[
    F(x, y) = y\ln(x^2 + y^2) - 4, \qquad (x, y) \ne (0, 0) .
    \]

    **Partial derivatives.**

    \(F_x\) (\(y\) constant, Chain Rule):

    \[
    F_x = y \cdot \frac{2x}{x^2 + y^2} = \frac{2xy}{x^2 + y^2} .
    \]

    \(F_y\) (\(x\) constant, Product Rule):

    \[
    F_y = 1 \cdot \ln(x^2 + y^2) + y \cdot \frac{2y}{x^2 + y^2} = \ln(x^2 + y^2) + \frac{2y^2}{x^2 + y^2} .
    \]

    **Theorem 15.9.** Multiply the numerator and denominator by \(x^2 + y^2\) to clear the small fractions:

    \[
    \frac{dy}{dx} = -\frac{F_x}{F_y} = -\frac{\dfrac{2xy}{x^2 + y^2}}{\ln(x^2 + y^2) + \dfrac{2y^2}{x^2 + y^2}} = -\frac{2xy}{(x^2 + y^2)\ln(x^2 + y^2) + 2y^2} .
    \]

    \[
    \boxed{\frac{dy}{dx} = -\frac{2xy}{(x^2 + y^2)\ln(x^2 + y^2) + 2y^2}}
    \]

    (where the denominator is not \(0\)).

### Exercise 38

**Task.** For \(z = 4x^2 + y^2 - 2\) above the curve \(C\): \(x = \cos t\), \(y = \sin t\), \(0 \le t \le 2\pi\): (a) find \(z'(t)\); (b) find the values of \(t\) for which you walk uphill.

??? success "Solution"
    **(a) Chain Rule (Theorem 15.7).** \(z = f(x, y) = 4x^2 + y^2 - 2\) is a polynomial, so it is differentiable.

    \[
    f_x = 8x, \qquad f_y = 2y, \qquad x'(t) = -\sin t, \qquad y'(t) = \cos t .
    \]

    \[
    z'(t) = f_x x'(t) + f_y y'(t) = 8\cos t \cdot (-\sin t) + 2\sin t \cdot \cos t = -6\sin t\cos t .
    \]

    Using \(2\sin t\cos t = \sin 2t\): \(z'(t) = -3\sin 2t\).

    \[
    \boxed{\text{(a) } z'(t) = -6\sin t\cos t = -3\sin 2t}
    \]

    **(b) Uphill means \(z'(t) > 0\):**

    \[
    -3\sin 2t > 0 \iff \sin 2t < 0 .
    \]

    For \(0 \le t \le 2\pi\), the angle \(2t\) runs over \([0, 4\pi]\), and \(\sin 2t < 0\) when \(\pi < 2t < 2\pi\) or \(3\pi < 2t < 4\pi\). Dividing by \(2\):

    \[
    \frac{\pi}{2} < t < \pi \quad\text{or}\quad \frac{3\pi}{2} < t < 2\pi .
    \]

    These are the second and fourth quadrants of the circle: walking counterclockwise there, you move toward the \(x\)-axis, where the surface is higher (\(z = 2\) at \((\pm 1, 0)\)) than over the \(y\)-axis (\(z = -1\) at \((0, \pm 1)\)).

    \[
    \boxed{\text{(b) Uphill for } \frac{\pi}{2} < t < \pi \text{ and } \frac{3\pi}{2} < t < 2\pi}
    \]
    ![Exercise 38: height z(t) = 4cos^2 t + sin^2 t - 2 above the circle, uphill parts red and downhill parts blue.](../figures/15-review-ex38.svg){ .figure }

### Exercise 39

**Task.** For \(z = x^2 - 2y^2 + 4\) above the curve \(C\): \(x = 2\cos t\), \(y = 2\sin t\), \(0 \le t \le 2\pi\): (a) find \(z'(t)\); (b) find the values of \(t\) for which you walk uphill.

??? success "Solution"
    **(a) Chain Rule (Theorem 15.7).** \(z = f(x, y) = x^2 - 2y^2 + 4\) is a polynomial (differentiable).

    \[
    f_x = 2x, \qquad f_y = -4y, \qquad x'(t) = -2\sin t, \qquad y'(t) = 2\cos t .
    \]

    \[
    z'(t) = 2(2\cos t)(-2\sin t) + (-4)(2\sin t)(2\cos t) = -8\sin t\cos t - 16\sin t\cos t = -24\sin t\cos t .
    \]

    With \(2\sin t\cos t = \sin 2t\): \(z'(t) = -12\sin 2t\).

    \[
    \boxed{\text{(a) } z'(t) = -24\sin t\cos t = -12\sin 2t}
    \]

    **(b) Uphill:**

    \[
    -12\sin 2t > 0 \iff \sin 2t < 0 \iff \pi < 2t < 2\pi \ \text{ or } \ 3\pi < 2t < 4\pi ,
    \]

    so, dividing by \(2\),

    \[
    \boxed{\text{(b) Uphill for } \frac{\pi}{2} < t < \pi \text{ and } \frac{3\pi}{2} < t < 2\pi}
    \]

    On the circle, \(z = 4\cos^2 t - 8\sin^2 t + 4\): highest (\(z = 8\)) above the \(x\)-axis and lowest (\(z = -4\)) above the \(y\)-axis, so again you climb in the second and fourth quadrants.
    ![Exercise 39: height z(t) = 4cos^2 t - 8sin^2 t + 4 above the circle of radius 2, uphill parts red and downhill parts blue.](../figures/15-review-ex39.svg){ .figure }

### Exercise 40

**Task.** A cone has radius \(r(t) = t^a\) and height \(h(t) = t^{-b}\) for \(t \ge 1\), with constants \(a, b > 0\). How must \(a\) and \(b\) be related so that its volume \(V = \frac{\pi}{3}r^2h\) stays constant (\(V'(t) = 0\))?

??? success "Solution"
    **Chain Rule (Theorem 15.7).** \(V(r, h) = \frac{\pi}{3}r^2h\) is a polynomial in \(r\), \(h\).

    \[
    V_r = \frac{2\pi}{3}rh, \qquad V_h = \frac{\pi}{3}r^2, \qquad r'(t) = a t^{a - 1}, \qquad h'(t) = -b t^{-b - 1} .
    \]

    \[
    V'(t) = V_r r' + V_h h' = \frac{2\pi}{3}t^a t^{-b} \cdot a t^{a - 1} + \frac{\pi}{3}t^{2a} \cdot \left(-b t^{-b - 1}\right) .
    \]

    **Collect powers.** In the first term \(t^a \cdot t^{-b} \cdot t^{a - 1} = t^{2a - b - 1}\); in the second \(t^{2a} \cdot t^{-b - 1} = t^{2a - b - 1}\). So

    \[
    V'(t) = \frac{\pi}{3}t^{2a - b - 1}\left(2a - b\right) .
    \]

    **Condition.** For \(t \ge 1\), \(\frac{\pi}{3}t^{2a - b - 1} > 0\), so \(V'(t) = 0\) for all \(t\) exactly when \(2a - b = 0\).

    \[
    \boxed{b = 2a}
    \]

    **Check.** Substituting first, \(V = \frac{\pi}{3}t^{2a}t^{-b} = \frac{\pi}{3}t^{2a - b}\), which is the constant \(\frac{\pi}{3}\) exactly when \(2a - b = 0\) \(\checkmark\).

### Exercise 41

**Task.** For \(f(x, y) = 2x^2 - 4y^2 + 10\) (a saddle-shaped surface): (a) find the directional derivatives at \((a, b) = (0, 0)\), \((2, 0)\) and \((1, 1)\) in the directions \(\vb{u} = \ang{\frac{\sqrt2}{2}, \frac{\sqrt2}{2}}\), \(\vb{v} = \ang{-\frac{\sqrt2}{2}, \frac{\sqrt2}{2}}\), \(\vb{w} = \ang{-\frac{\sqrt2}{2}, -\frac{\sqrt2}{2}}\); (b) interpret the three values at \((2, 0)\).

??? success "Solution"
    **Theorem 15.10.** \(f\) is a polynomial, so it is differentiable, and \(\vb{u}\), \(\vb{v}\), \(\vb{w}\) are unit vectors (each has length \(\sqrt{\frac12 + \frac12} = 1\)). So \(D_{\vb{u}} f(a, b) = \nabla f(a, b) \cdot \vb{u}\).

    **Gradient.**

    \[
    \nabla f(x, y) = \ang{4x, -8y} .
    \]

    **(a) At \((0, 0)\):** \(\nabla f(0, 0) = \ang{0, 0}\), so every directional derivative is \(0\).

    **At \((2, 0)\):** \(\nabla f(2, 0) = \ang{8, 0}\).

    \[
    D_{\vb{u}} f = 8 \cdot \frac{\sqrt2}{2} + 0 = 4\sqrt2, \qquad D_{\vb{v}} f = 8 \cdot \left(-\frac{\sqrt2}{2}\right) + 0 = -4\sqrt2, \qquad D_{\vb{w}} f = 8 \cdot \left(-\frac{\sqrt2}{2}\right) + 0 = -4\sqrt2 .
    \]

    **At \((1, 1)\):** \(\nabla f(1, 1) = \ang{4, -8}\).

    \[
    D_{\vb{u}} f = \frac{\sqrt2}{2}(4 - 8) = -2\sqrt2, \qquad D_{\vb{v}} f = \frac{\sqrt2}{2}(-4 - 8) = -6\sqrt2, \qquad D_{\vb{w}} f = \frac{\sqrt2}{2}(-4 + 8) = 2\sqrt2 .
    \]

    \[
    \boxed{\begin{array}{c|ccc}
     & (0, 0) & (2, 0) & (1, 1) \\ \hline
    \vb{u} & 0 & 4\sqrt2 & -2\sqrt2 \\
    \vb{v} & 0 & -4\sqrt2 & -6\sqrt2 \\
    \vb{w} & 0 & -4\sqrt2 & 2\sqrt2
    \end{array}}
    \]

    **(b) Meaning at \((2, 0)\).** A directional derivative is the rate of change of \(f\) (the height of the surface) per unit of horizontal distance moved in that direction.

    - In the direction \(\vb{u}\) (toward the upper right, \(45^\circ\)), the surface rises at the rate \(4\sqrt2 \approx 5.66\) units of height per unit distance.
    - In the direction \(\vb{v}\) (toward the upper left, \(135^\circ\)), it falls at the rate \(4\sqrt2\): \(D_{\vb{v}} f = -4\sqrt2\).
    - In the direction \(\vb{w}\) (toward the lower left, \(225^\circ\)), it also falls at the rate \(4\sqrt2\).

    The gradient \(\ang{8, 0}\) points in the positive \(x\)-direction; \(\vb{u}\) makes an acute angle with it (uphill), while \(\vb{v}\) and \(\vb{w}\) make obtuse angles (downhill), each at \(45^\circ\) from \(-\nabla f\).
    ![Exercise 41(b): level curves of f = 2x^2 - 4y^2 + 10 (gray), the gradient (8, 0) at (2, 0) (green, drawn at 1/8 of its length), and the unit directions u (red, uphill), v and w (blue, downhill).](../figures/15-review-ex41.svg){ .figure }

### Exercise 42

**Task.** Find \(\nabla f\), its value at \(P(1, 2)\), and \(D_{\vb{u}} f(P)\) for \(f(x, y) = x^2\), \(\vb{u} = \ang{\frac{1}{\sqrt2}, -\frac{1}{\sqrt2}}\).

??? success "Solution"
    **Differentiability.** \(f\) is a polynomial. \(\norm{\vb{u}} = \sqrt{\frac12 + \frac12} = 1\), so \(\vb{u}\) is a unit vector and Theorem 15.10 applies.

    **Gradient.** \(f_x = 2x\), \(f_y = 0\) (\(f\) does not contain \(y\)):

    \[
    \nabla f(x, y) = \ang{2x, 0}, \qquad \nabla f(1, 2) = \ang{2, 0} .
    \]

    **Directional derivative.**

    \[
    D_{\vb{u}} f(1, 2) = \ang{2, 0} \cdot \ang{\frac{1}{\sqrt2}, -\frac{1}{\sqrt2}} = \frac{2}{\sqrt2} + 0 = \sqrt2 .
    \]

    \[
    \boxed{\nabla f = \ang{2x, 0},\quad \nabla f(1, 2) = \ang{2, 0},\quad D_{\vb{u}} f(1, 2) = \sqrt2 \approx 1.41}
    \]

### Exercise 43

**Task.** Find \(\nabla g\), its value at \(P(-1, 1)\), and \(D_{\vb{u}} g(P)\) for \(g(x, y) = x^2y^3\), \(\vb{u} = \ang{\frac{5}{13}, \frac{12}{13}}\).

??? success "Solution"
    **Differentiability.** \(g\) is a polynomial. \(\norm{\vb{u}} = \frac{\sqrt{25 + 144}}{13} = \frac{13}{13} = 1\).

    **Gradient.**

    \[
    g_x = 2xy^3, \qquad g_y = 3x^2y^2, \qquad \nabla g(-1, 1) = \ang{2(-1)(1), 3(1)(1)} = \ang{-2, 3} .
    \]

    **Directional derivative.**

    \[
    D_{\vb{u}} g(-1, 1) = (-2)\frac{5}{13} + 3 \cdot \frac{12}{13} = \frac{-10 + 36}{13} = \frac{26}{13} = 2 .
    \]

    \[
    \boxed{\nabla g = \ang{2xy^3, 3x^2y^2},\quad \nabla g(-1, 1) = \ang{-2, 3},\quad D_{\vb{u}} g(-1, 1) = 2}
    \]

### Exercise 44

**Task.** Find \(\nabla f\), its value at \(P(0, 3)\), and \(D_{\vb{u}} f(P)\) for \(f(x, y) = \frac{x}{y^2}\), \(\vb{u} = \ang{\frac{\sqrt3}{2}, \frac12}\).

??? success "Solution"
    **Differentiability.** \(f = x y^{-2}\) has continuous partial derivatives for \(y \ne 0\), which includes \(P(0, 3)\). \(\norm{\vb{u}} = \sqrt{\frac34 + \frac14} = 1\).

    **Gradient.**

    \[
    f_x = \frac{1}{y^2}, \qquad f_y = x \cdot (-2)y^{-3} = -\frac{2x}{y^3}, \qquad \nabla f(0, 3) = \ang{\frac19, 0} .
    \]

    **Directional derivative.**

    \[
    D_{\vb{u}} f(0, 3) = \frac19 \cdot \frac{\sqrt3}{2} + 0 \cdot \frac12 = \frac{\sqrt3}{18} .
    \]

    \[
    \boxed{\nabla f = \ang{\frac{1}{y^2}, -\frac{2x}{y^3}},\quad \nabla f(0, 3) = \ang{\frac19, 0},\quad D_{\vb{u}} f(0, 3) = \frac{\sqrt3}{18} \approx 0.096}
    \]

### Exercise 45

**Task.** Find \(\nabla h\), its value at \(P(2, 1)\), and \(D_{\vb{u}} h(P)\) for \(h(x, y) = \sqrt{2 + x^2 + 2y^2}\), \(\vb{u} = \ang{\frac35, \frac45}\).

??? success "Solution"
    **Differentiability.** \(2 + x^2 + 2y^2 \ge 2 > 0\), so the square root is differentiable everywhere. \(\norm{\vb{u}} = \sqrt{\frac{9}{25} + \frac{16}{25}} = 1\).

    **Gradient** (Chain Rule, \(\frac{d}{dq}\sqrt q = \frac{1}{2\sqrt q}\)):

    \[
    h_x = \frac{2x}{2\sqrt{2 + x^2 + 2y^2}} = \frac{x}{\sqrt{2 + x^2 + 2y^2}}, \qquad h_y = \frac{4y}{2\sqrt{2 + x^2 + 2y^2}} = \frac{2y}{\sqrt{2 + x^2 + 2y^2}} .
    \]

    At \((2, 1)\): \(\sqrt{2 + 4 + 2} = \sqrt8 = 2\sqrt2\), so

    \[
    \nabla h(2, 1) = \ang{\frac{2}{2\sqrt2}, \frac{2}{2\sqrt2}} = \ang{\frac{1}{\sqrt2}, \frac{1}{\sqrt2}} .
    \]

    **Directional derivative.**

    \[
    D_{\vb{u}} h(2, 1) = \frac{1}{\sqrt2} \cdot \frac35 + \frac{1}{\sqrt2} \cdot \frac45 = \frac{7}{5\sqrt2} = \frac{7\sqrt2}{10} .
    \]

    \[
    \boxed{\nabla h = \frac{\ang{x, 2y}}{\sqrt{2 + x^2 + 2y^2}},\quad \nabla h(2, 1) = \ang{\frac{1}{\sqrt2}, \frac{1}{\sqrt2}},\quad D_{\vb{u}} h(2, 1) = \frac{7\sqrt2}{10} \approx 0.99}
    \]

### Exercise 46

**Task.** Find \(\nabla f\), its value at \(P(0, 1, -2)\), and \(D_{\vb{u}} f(P)\) for \(f(x, y, z) = xe^{1 + y^2 + z^2}\), \(\vb{u} = \ang{\frac49, \frac19, \frac89}\).

??? success "Solution"
    **Differentiability.** \(f\) is a product of a polynomial and an exponential of a polynomial, so its partial derivatives are continuous on \(\R^3\). \(\norm{\vb{u}} = \frac{\sqrt{16 + 1 + 64}}{9} = \frac{\sqrt{81}}{9} = 1\). Theorem 15.13 applies.

    **Gradient.** Write \(E = e^{1 + y^2 + z^2}\). By the Chain Rule \(E_y = 2yE\) and \(E_z = 2zE\).

    \[
    f_x = E, \qquad f_y = x \cdot 2yE = 2xyE, \qquad f_z = x \cdot 2zE = 2xzE .
    \]

    At \((0, 1, -2)\): \(E = e^{1 + 1 + 4} = e^6\), and \(x = 0\) makes the last two components \(0\):

    \[
    \nabla f(0, 1, -2) = \ang{e^6, 0, 0} .
    \]

    **Directional derivative.**

    \[
    D_{\vb{u}} f(0, 1, -2) = e^6 \cdot \frac49 + 0 \cdot \frac19 + 0 \cdot \frac89 = \frac{4e^6}{9} .
    \]

    \[
    \boxed{\nabla f = e^{1 + y^2 + z^2}\ang{1, 2xy, 2xz},\quad \nabla f(0, 1, -2) = \ang{e^6, 0, 0},\quad D_{\vb{u}} f = \frac{4e^6}{9} \approx 179.3}
    \]

### Exercise 47

**Task.** Find \(\nabla f\), its value at \(P(1, \pi, 0)\), and \(D_{\vb{u}} f(P)\) for \(f(x, y, z) = \sin xy + \cos z\), \(\vb{u} = \ang{\frac27, \frac37, -\frac67}\).

??? success "Solution"
    **Differentiability.** \(f\) is built from sine, cosine and a polynomial, so its partial derivatives are continuous on \(\R^3\). \(\norm{\vb{u}} = \frac{\sqrt{4 + 9 + 36}}{7} = \frac{7}{7} = 1\).

    **Gradient** (Chain Rule on \(\sin xy\)):

    \[
    f_x = y\cos xy, \qquad f_y = x\cos xy, \qquad f_z = -\sin z .
    \]

    At \((1, \pi, 0)\): \(\cos(1 \cdot \pi) = \cos\pi = -1\) and \(\sin 0 = 0\):

    \[
    \nabla f(1, \pi, 0) = \ang{\pi(-1), 1(-1), 0} = \ang{-\pi, -1, 0} .
    \]

    **Directional derivative.**

    \[
    D_{\vb{u}} f(1, \pi, 0) = -\pi \cdot \frac27 + (-1) \cdot \frac37 + 0 \cdot \left(-\frac67\right) = -\frac{2\pi + 3}{7} .
    \]

    \[
    \boxed{\nabla f = \ang{y\cos xy, x\cos xy, -\sin z},\quad \nabla f(1, \pi, 0) = \ang{-\pi, -1, 0},\quad D_{\vb{u}} f = -\frac{2\pi + 3}{7} \approx -1.326}
    \]

### Exercise 48

**Task.** For \(f(x, y) = \ln(1 + xy)\) at \(P(2, 3)\): (a) find the unit vectors of steepest ascent and steepest descent; (b) find a unit vector in a direction of no change.

??? success "Solution"
    **Differentiability.** Near \(P\), \(1 + xy > 0\) (at \(P\) it is \(7\)), and \(f\) has continuous partial derivatives there.

    **Gradient.**

    \[
    f_x = \frac{y}{1 + xy}, \qquad f_y = \frac{x}{1 + xy}, \qquad \nabla f(2, 3) = \ang{\frac37, \frac27} .
    \]

    Its length is \(\norm{\nabla f(2, 3)} = \frac17\sqrt{9 + 4} = \frac{\sqrt{13}}{7}\).

    **(a) Theorem 15.11.** Steepest ascent is in the direction of \(\nabla f\), steepest descent in the direction of \(-\nabla f\). Dividing by the length (the factor \(\frac17\) cancels):

    \[
    \boxed{\text{ascent: } \vb{u} = \frac{1}{\sqrt{13}}\ang{3, 2}, \qquad \text{descent: } -\vb{u} = -\frac{1}{\sqrt{13}}\ang{3, 2}}
    \]

    **(b) No change.** A direction of no change is orthogonal to \(\nabla f\). For \(\ang{3, 2}\) such a vector is \(\ang{2, -3}\) (dot product \(6 - 6 = 0\)), and its length is \(\sqrt{13}\).

    \[
    \boxed{\text{no change: } \pm\frac{1}{\sqrt{13}}\ang{2, -3}}
    \]

    The rate of steepest ascent is \(\norm{\nabla f(2, 3)} = \frac{\sqrt{13}}{7} \approx 0.515\).

### Exercise 49

**Task.** For \(f(x, y) = \sqrt{4 - x^2 - y^2}\) at \(P(-1, 1)\): (a) find the unit vectors of steepest ascent and steepest descent; (b) find a unit vector in a direction of no change.

??? success "Solution"
    **Differentiability.** The partial derivatives are continuous where \(4 - x^2 - y^2 > 0\); at \(P\) this is \(4 - 1 - 1 = 2 > 0\).

    **Gradient** (Chain Rule):

    \[
    f_x = \frac{-2x}{2\sqrt{4 - x^2 - y^2}} = -\frac{x}{\sqrt{4 - x^2 - y^2}}, \qquad f_y = -\frac{y}{\sqrt{4 - x^2 - y^2}} .
    \]

    At \((-1, 1)\): \(\sqrt2\) in the denominator, so

    \[
    \nabla f(-1, 1) = \ang{\frac{1}{\sqrt2}, -\frac{1}{\sqrt2}}, \qquad \norm{\nabla f(-1, 1)} = \sqrt{\frac12 + \frac12} = 1 .
    \]

    **(a)** The gradient already has length \(1\):

    \[
    \boxed{\text{ascent: } \frac{1}{\sqrt2}\ang{1, -1}, \qquad \text{descent: } \frac{1}{\sqrt2}\ang{-1, 1}}
    \]

    The graph is the upper half of the sphere of radius \(2\); steepest ascent points from \(P\) toward the origin, where the top of the hemisphere is, which agrees with \(\ang{1, -1}\) from \((-1, 1)\).

    **(b) No change:** orthogonal to \(\ang{1, -1}\), for example \(\ang{1, 1}\) (dot product \(1 - 1 = 0\)), of length \(\sqrt2\):

    \[
    \boxed{\text{no change: } \pm\frac{1}{\sqrt2}\ang{1, 1}}
    \]

    These directions are tangent to the level curve through \(P\), the circle \(x^2 + y^2 = 2\).
    ![Exercise 49: the level curve x^2 + y^2 = 2 through P(-1, 1) (red), steepest ascent (green, toward the origin), steepest descent (blue) and the two directions of no change (black, tangent to the circle).](../figures/15-review-ex49.svg){ .figure }

### Exercise 50

**Task.** For \(f(x, y) = 8 - 2x^2 - y^2\), the level curve \(f = 5\) and the point \((1, 1)\): find the slope of the tangent line to the level curve and check that the tangent line is orthogonal to the gradient.

??? success "Solution"
    **Point on the curve.** \(f(1, 1) = 8 - 2 - 1 = 5\) \(\checkmark\). The level curve is \(2x^2 + y^2 = 3\), an ellipse.

    **Partial derivatives.** \(f_x = -4x\), \(f_y = -2y\); at \((1, 1)\): \(f_x = -4\), \(f_y = -2 \ne 0\).

    **Slope** (implicit differentiation, Theorem 15.9, with \(F = f - 5\)):

    \[
    \frac{dy}{dx} = -\frac{f_x}{f_y} = -\frac{-4}{-2} = -2 .
    \]

    **Orthogonality.** A direction vector of the tangent line with slope \(-2\) is \(\vb{t} = \ang{1, -2}\). The gradient is \(\nabla f(1, 1) = \ang{-4, -2}\), and

    \[
    \nabla f(1, 1) \cdot \vb{t} = (-4)(1) + (-2)(-2) = -4 + 4 = 0 ,
    \]

    so the tangent line is orthogonal to the gradient (Theorem 15.12).

    \[
    \boxed{\text{slope} = -2;\quad \ang{-4, -2} \cdot \ang{1, -2} = 0}
    \]

    Tangent line: \(y - 1 = -2(x - 1)\), that is, \(y = -2x + 3\).
    ![Exercise 50: the level curve 2x^2 + y^2 = 3 (red), its tangent line y = -2x + 3 at (1, 1) (dashed), and the gradient (-4, -2) (green, drawn at 1/4 of its length), orthogonal to the tangent line.](../figures/15-review-ex50.svg){ .figure }

### Exercise 51

**Task.** For \(f(x, y) = 8 - 2x^2 - y^2\), the level curve \(f = 0\) and the point \((2, 0)\): find the slope of the tangent line to the level curve and check that the tangent line is orthogonal to the gradient.

??? success "Solution"
    **Point on the curve.** \(f(2, 0) = 8 - 8 - 0 = 0\) \(\checkmark\). The level curve is \(2x^2 + y^2 = 8\), that is, \(\frac{x^2}{4} + \frac{y^2}{8} = 1\), an ellipse; \((2, 0)\) is its right-hand vertex.

    **Partial derivatives.** At \((2, 0)\): \(f_x = -4x = -8\), \(f_y = -2y = 0\).

    **Slope.** The formula \(-\frac{f_x}{f_y}\) cannot be used because \(f_y = 0\). The gradient \(\nabla f(2, 0) = \ang{-8, 0}\) is horizontal, so the tangent line (orthogonal to it) is vertical. At the right-hand vertex of the ellipse, the tangent line is the vertical line \(x = 2\).

    **Orthogonality.** A direction vector of the vertical line is \(\vb{t} = \ang{0, 1}\), and

    \[
    \nabla f(2, 0) \cdot \vb{t} = (-8)(0) + (0)(1) = 0 .
    \]

    \[
    \boxed{\text{the tangent line is vertical, } x = 2 \text{ (slope undefined)};\quad \ang{-8, 0} \cdot \ang{0, 1} = 0}
    \]

    (Solving the curve for \(x\) near \((2, 0)\), \(x = \sqrt{4 - y^2/2}\), gives \(\frac{dx}{dy} = -\frac{f_y}{f_x} = 0\) there, which also says the tangent is vertical.)
    ![Exercise 51: the level curve 2x^2 + y^2 = 8 (red), its vertical tangent line x = 2 at (2, 0) (dashed), and the gradient (-8, 0) (green, drawn at 1/8 of its length).](../figures/15-review-ex51.svg){ .figure }

### Exercise 52

**Task.** Find the directions (unit vectors) in which \(f(x, y) = 4x^2 - y^2\) has zero change at the point \((1, 1, 3)\) of its graph.

??? success "Solution"
    **The point.** \((1, 1, 3)\) is on the graph: \(f(1, 1) = 4 - 1 = 3\) \(\checkmark\). The directions are taken at \((x, y) = (1, 1)\).

    **Gradient.** \(f\) is a polynomial (differentiable).

    \[
    \nabla f(x, y) = \ang{8x, -2y}, \qquad \nabla f(1, 1) = \ang{8, -2} .
    \]

    **Zero change (Theorem 15.11):** \(D_{\vb{u}} f = \nabla f \cdot \vb{u} = 0\) exactly when \(\vb{u}\) is orthogonal to \(\ang{8, -2}\). Write \(\vb{u} = \ang{u_1, u_2}\):

    \[
    8u_1 - 2u_2 = 0 \iff u_2 = 4u_1 ,
    \]

    so \(\vb{u}\) is a multiple of \(\ang{1, 4}\), whose length is \(\sqrt{17}\).

    \[
    \boxed{\vb{u} = \pm\frac{1}{\sqrt{17}}\ang{1, 4}}
    \]

    Check: \(\ang{8, -2} \cdot \ang{1, 4} = 8 - 8 = 0\) \(\checkmark\).

### Exercise 53

**Task.** An infinitely long charged cylinder of radius \(R\) along the \(z\)-axis has potential \(V = k\ln\frac{R}{r}\), where \(r = \sqrt{x^2 + y^2}\) and \(k\) is a constant. Find the electric field \(\vb{E} = -\nabla V\) at a point \((x, y)\) with \(r > R\).

??? success "Solution"
    **Rewrite.** With \(\ln\frac{R}{r} = \ln R - \ln r\) and \(\ln r = \frac12\ln(x^2 + y^2)\):

    \[
    V(x, y) = k\ln R - \frac{k}{2}\ln(x^2 + y^2) .
    \]

    (\(k\ln R\) is a constant.) \(V\) is differentiable wherever \((x, y) \ne (0, 0)\), in particular for \(r > R\).

    **Partial derivatives** (Chain Rule):

    \[
    V_x = -\frac{k}{2} \cdot \frac{2x}{x^2 + y^2} = -\frac{kx}{x^2 + y^2}, \qquad V_y = -\frac{k}{2} \cdot \frac{2y}{x^2 + y^2} = -\frac{ky}{x^2 + y^2} .
    \]

    **Electric field.**

    \[
    \vb{E} = -\nabla V = -\ang{-\frac{kx}{x^2 + y^2}, -\frac{ky}{x^2 + y^2}} = \frac{k}{x^2 + y^2}\ang{x, y} .
    \]

    \[
    \boxed{\vb{E}(x, y) = \frac{k\ang{x, y}}{x^2 + y^2} = \frac{k\,\vb{r}}{r^2}, \qquad \norm{\vb{E}} = \frac{\norm{k}}{r}}
    \]

    **Meaning.** For \(k > 0\) the field points directly away from the axis of the cylinder (along \(\ang{x, y}\)), and its strength \(\frac{k}{r}\) decreases like \(1/r\) with the distance from the axis.

### Exercise 54

**Task.** Find the tangent planes to \(z = 2x^2 + y^2\) at \((1, 1, 3)\) and at \((0, 2, 4)\).

??? success "Solution"
    **Form.** The surface is a graph \(z = f(x, y)\) with \(f = 2x^2 + y^2\), a polynomial (differentiable). Both points are on it: \(2 + 1 = 3\) and \(0 + 4 = 4\) \(\checkmark\).

    **Partial derivatives.** \(f_x = 4x\), \(f_y = 2y\).

    **At \((1, 1, 3)\):** \(f_x = 4\), \(f_y = 2\).

    \[
    z = 3 + 4(x - 1) + 2(y - 1) = 4x + 2y - 3 .
    \]

    **At \((0, 2, 4)\):** \(f_x = 0\), \(f_y = 4\).

    \[
    z = 4 + 0(x - 0) + 4(y - 2) = 4y - 4 .
    \]

    \[
    \boxed{\text{at } (1, 1, 3):\ z = 4x + 2y - 3; \qquad \text{at } (0, 2, 4):\ z = 4y - 4}
    \]

    Check: the first plane gives \(4 + 2 - 3 = 3\) at \((1, 1)\), the second \(8 - 4 = 4\) at \((0, 2)\) \(\checkmark\).

### Exercise 55

**Task.** Find the tangent planes to \(x^2 + \frac{y^2}{4} - \frac{z^2}{9} = 1\) at \((0, 2, 0)\) and at \((1, 1, \frac32)\).

??? success "Solution"
    **Form.** \(F(x, y, z) = x^2 + \frac{y^2}{4} - \frac{z^2}{9} - 1 = 0\). Points: \(0 + 1 - 0 = 1\) \(\checkmark\); \(1 + \frac14 - \frac{9/4}{9} = 1 + \frac14 - \frac14 = 1\) \(\checkmark\).

    **Gradient** (\(F\) is a polynomial):

    \[
    \nabla F = \ang{2x, \frac{y}{2}, -\frac{2z}{9}} .
    \]

    **At \((0, 2, 0)\):** \(\nabla F = \ang{0, 1, 0} \ne \vb{0}\).

    \[
    0(x - 0) + 1(y - 2) + 0(z - 0) = 0 \iff y = 2 .
    \]

    **At \((1, 1, \frac32)\):** \(\nabla F = \ang{2, \frac12, -\frac13}\).

    \[
    2(x - 1) + \frac12(y - 1) - \frac13\left(z - \frac32\right) = 0 .
    \]

    Multiply by \(6\): \(12(x - 1) + 3(y - 1) - 2\left(z - \frac32\right) = 0\), so \(12x - 12 + 3y - 3 - 2z + 3 = 0\), that is, \(12x + 3y - 2z = 12\).

    \[
    \boxed{\text{at } (0, 2, 0):\ y = 2; \qquad \text{at } \left(1, 1, \tfrac32\right):\ 12x + 3y - 2z = 12}
    \]

    Check: \(12 + 3 - 3 = 12\) \(\checkmark\). (The surface is a hyperboloid of one sheet; \((0, 2, 0)\) is the end of its waist ellipse on the \(y\)-axis, where the tangent plane is vertical.)

### Exercise 56

**Task.** Find the tangent planes to \(x^2 - 2x + y^2 + 4y + 3z^2 = 2\) at \((3, -2, 1)\) and at \((-1, -2, 1)\).

??? success "Solution"
    **Form.** \(F(x, y, z) = x^2 - 2x + y^2 + 4y + 3z^2 - 2 = 0\). Points: \(9 - 6 + 4 - 8 + 3 = 2\) \(\checkmark\); \(1 + 2 + 4 - 8 + 3 = 2\) \(\checkmark\).

    **Gradient.**

    \[
    \nabla F = \ang{2x - 2, 2y + 4, 6z} .
    \]

    **At \((3, -2, 1)\):** \(\nabla F = \ang{4, 0, 6}\).

    \[
    4(x - 3) + 0(y + 2) + 6(z - 1) = 0 \iff 4x + 6z = 18 \iff 2x + 3z = 9 .
    \]

    **At \((-1, -2, 1)\):** \(\nabla F = \ang{-4, 0, 6}\).

    \[
    -4(x + 1) + 0(y + 2) + 6(z - 1) = 0 \iff -4x + 6z = 10 \iff -2x + 3z = 5 .
    \]

    \[
    \boxed{\text{at } (3, -2, 1):\ 2x + 3z = 9; \qquad \text{at } (-1, -2, 1):\ 2x - 3z = -5}
    \]

    Check: \(6 + 3 = 9\) and \(-2 - 3 = -5\) \(\checkmark\). (Completing squares, the surface is the ellipsoid \((x - 1)^2 + (y + 2)^2 + 3z^2 = 7\); both points are on its circle \(y = -2\), \(z = 1\), symmetric about \(x = 1\), so the two planes are mirror images.)

### Exercise 57

**Task.** Find the tangent planes to \(e^{xy^2z^3 - 1} = 1\) at \((1, 1, 1)\) and at \((1, -1, 1)\).

??? success "Solution"
    **Simplify the surface.** \(e^u = 1\) exactly when \(u = 0\) (the exponential is one-to-one), so the surface is

    \[
    xy^2z^3 - 1 = 0 .
    \]

    We use \(F(x, y, z) = xy^2z^3 - 1\), a polynomial. (Using \(e^{xy^2z^3 - 1} - 1\) instead gives the same gradient times \(e^0 = 1\) on the surface.) Points: \(1 \cdot 1 \cdot 1 = 1\) \(\checkmark\); \(1 \cdot (-1)^2 \cdot 1 = 1\) \(\checkmark\).

    **Gradient.**

    \[
    \nabla F = \ang{y^2z^3, 2xyz^3, 3xy^2z^2} .
    \]

    **At \((1, 1, 1)\):** \(\nabla F = \ang{1, 2, 3}\).

    \[
    (x - 1) + 2(y - 1) + 3(z - 1) = 0 \iff x + 2y + 3z = 6 .
    \]

    **At \((1, -1, 1)\):** \(\nabla F = \ang{1, -2, 3}\).

    \[
    (x - 1) - 2(y + 1) + 3(z - 1) = 0 \iff x - 2y + 3z = 6 .
    \]

    \[
    \boxed{\text{at } (1, 1, 1):\ x + 2y + 3z = 6; \qquad \text{at } (1, -1, 1):\ x - 2y + 3z = 6}
    \]

    Check: \(1 + 2 + 3 = 6\) and \(1 + 2 + 3 = 6\) \(\checkmark\).

### Exercise 58

**Task.** Find the tangent planes to \(z - \tan^{-1} xy = 0\) at \((1, 1, \frac{\pi}{4})\) and at \((1, \sqrt3, \frac{\pi}{3})\).

??? success "Solution"
    **Form.** The surface is the graph of \(f(x, y) = \tan^{-1}(xy)\), differentiable on \(\R^2\). Points: \(\tan^{-1} 1 = \frac{\pi}{4}\) \(\checkmark\); \(\tan^{-1}\sqrt3 = \frac{\pi}{3}\) \(\checkmark\).

    **Partial derivatives** (Chain Rule, \(\frac{d}{du}\tan^{-1} u = \frac{1}{1 + u^2}\)):

    \[
    f_x = \frac{y}{1 + x^2y^2}, \qquad f_y = \frac{x}{1 + x^2y^2} .
    \]

    **At \((1, 1)\):** \(1 + 1 = 2\), so \(f_x = f_y = \frac12\).

    \[
    z = \frac{\pi}{4} + \frac12(x - 1) + \frac12(y - 1) = \frac12 x + \frac12 y + \frac{\pi}{4} - 1 .
    \]

    **At \((1, \sqrt3)\):** \(1 + 3 = 4\), so \(f_x = \frac{\sqrt3}{4}\), \(f_y = \frac14\).

    \[
    z = \frac{\pi}{3} + \frac{\sqrt3}{4}(x - 1) + \frac14\left(y - \sqrt3\right) .
    \]

    Collecting the constants, \(-\frac{\sqrt3}{4} - \frac{\sqrt3}{4} = -\frac{\sqrt3}{2}\): \(z = \frac{\sqrt3}{4}x + \frac14 y + \frac{\pi}{3} - \frac{\sqrt3}{2}\).

    \[
    \boxed{\begin{gathered}
    \text{at } \left(1, 1, \tfrac{\pi}{4}\right):\ z = \tfrac12(x - 1) + \tfrac12(y - 1) + \tfrac{\pi}{4}, \\
    \text{at } \left(1, \sqrt3, \tfrac{\pi}{3}\right):\ z = \tfrac{\sqrt3}{4}(x - 1) + \tfrac14\left(y - \sqrt3\right) + \tfrac{\pi}{3}
    \end{gathered}}
    \]

### Exercise 59

**Task.** Find the tangent planes to \(\sqrt{\frac{x + y}{z}} = 1\) at \((2, 2, 4)\) and at \((10, -1, 9)\).

??? success "Solution"
    **Simplify the surface.** Squaring, \(\sqrt{q} = 1 \iff q = 1\) (for \(q \ge 0\)), so the surface is

    \[
    \frac{x + y}{z} = 1, \ z \ne 0 \iff x + y = z, \ z \ne 0 .
    \]

    (Points with \(x + y = z\) automatically have \(\frac{x + y}{z} = 1 \ge 0\).) The surface is the plane \(x + y - z = 0\) with the line \(z = 0\) removed. Points: \(2 + 2 = 4\) \(\checkmark\); \(10 - 1 = 9\) \(\checkmark\).

    **Gradient check.** With \(F(x, y, z) = \sqrt{\frac{x + y}{z}} - 1\) and \(q = \frac{x + y}{z}\), the Chain Rule gives

    \[
    \nabla F = \frac{1}{2\sqrt q}\ang{\frac1z, \frac1z, -\frac{x + y}{z^2}} .
    \]

    On the surface \(q = 1\) and \(x + y = z\), so \(\nabla F = \frac{1}{2z}\ang{1, 1, -1}\), a nonzero multiple of \(\ang{1, 1, -1}\) at both points.

    **Planes.** At \((2, 2, 4)\): \(1(x - 2) + 1(y - 2) - 1(z - 4) = 0 \iff x + y - z = 0\). At \((10, -1, 9)\): \((x - 10) + (y + 1) - (z - 9) = 0 \iff x + y - z = 0\).

    \[
    \boxed{\text{at both points the tangent plane is } x + y - z = 0}
    \]

    This is expected: the surface is (part of) a plane, and a plane is its own tangent plane.

### Exercise 60

**Task.** For \(f(x, y) = 4\cos(2x - y)\) and \((a, b) = (\frac{\pi}{4}, \frac{\pi}{4})\): (a) find the linear approximation; (b) use it to estimate \(f(0.8, 0.8)\).

??? success "Solution"
    **(a) Values at the point.** \(2a - b = \frac{\pi}{2} - \frac{\pi}{4} = \frac{\pi}{4}\), so

    \[
    f\left(\tfrac{\pi}{4}, \tfrac{\pi}{4}\right) = 4\cos\frac{\pi}{4} = 4 \cdot \frac{\sqrt2}{2} = 2\sqrt2 .
    \]

    **Partial derivatives** (Chain Rule, inner function \(2x - y\)):

    \[
    f_x = -4\sin(2x - y) \cdot 2 = -8\sin(2x - y), \qquad f_y = -4\sin(2x - y) \cdot (-1) = 4\sin(2x - y) .
    \]

    At the point, \(\sin\frac{\pi}{4} = \frac{\sqrt2}{2}\): \(f_x = -4\sqrt2\), \(f_y = 2\sqrt2\). \(f\) is differentiable (continuous partial derivatives everywhere).

    **Linear approximation.**

    \[
    \boxed{L(x, y) = 2\sqrt2 - 4\sqrt2\left(x - \frac{\pi}{4}\right) + 2\sqrt2\left(y - \frac{\pi}{4}\right)}
    \]

    **(b) Estimate.** At \((0.8, 0.8)\) both differences are \(0.8 - \frac{\pi}{4} \approx 0.8 - 0.785398 = 0.014602\):

    \[
    \begin{aligned}
    L(0.8, 0.8) &= 2\sqrt2 + (-4\sqrt2 + 2\sqrt2)\left(0.8 - \frac{\pi}{4}\right) = 2\sqrt2\left(1 - 0.8 + \frac{\pi}{4}\right) \\
    &= 2\sqrt2\left(0.2 + \frac{\pi}{4}\right) \approx 2.8284 \cdot 0.98540 \approx 2.787 .
    \end{aligned}
    \]

    \[
    \boxed{f(0.8, 0.8) \approx 2\sqrt2\left(0.2 + \tfrac{\pi}{4}\right) \approx 2.787}
    \]

    **Check.** The exact value is \(4\cos(1.6 - 0.8) = 4\cos 0.8 \approx 2.7868\); the estimate differs by about \(0.0003\).

### Exercise 61

**Task.** For \(f(x, y) = (x + y)e^{xy}\) and \((a, b) = (2, 0)\): (a) find the linear approximation; (b) use it to estimate \(f(1.95, 0.05)\).

??? success "Solution"
    **(a) Value at the point.** \(f(2, 0) = (2 + 0)e^0 = 2\).

    **Partial derivatives** (Product Rule and Chain Rule):

    \[
    f_x = 1 \cdot e^{xy} + (x + y) \cdot ye^{xy} = e^{xy}\bigl(1 + y(x + y)\bigr), \qquad f_y = e^{xy}\bigl(1 + x(x + y)\bigr) .
    \]

    At \((2, 0)\): \(e^0 = 1\), so \(f_x = 1 + 0 = 1\) and \(f_y = 1 + 2 \cdot 2 = 5\). \(f\) has continuous partial derivatives, so it is differentiable.

    \[
    \boxed{L(x, y) = 2 + (x - 2) + 5y}
    \]

    **(b) Estimate.** \(x - 2 = -0.05\), \(y = 0.05\):

    \[
    L(1.95, 0.05) = 2 - 0.05 + 5(0.05) = 2 - 0.05 + 0.25 = 2.2 .
    \]

    \[
    \boxed{f(1.95, 0.05) \approx 2.2}
    \]

    **Check.** Exact: \(f(1.95, 0.05) = 2e^{0.0975} \approx 2.2048\).

### Exercise 62

**Task.** Estimate the change in \(f(x, y) = -2y^2 + 3x^2 + xy\) when \((x, y)\) changes from \((1, -2)\) to \((1.05, -1.9)\).

??? success "Solution"
    **Differential.** \(f\) is a polynomial (differentiable), so \(\Delta f \approx df = f_x \dd x + f_y \dd y\).

    **Partial derivatives at \((1, -2)\).**

    \[
    f_x = 6x + y = 6 - 2 = 4, \qquad f_y = -4y + x = 8 + 1 = 9 .
    \]

    **Changes.** \(dx = 1.05 - 1 = 0.05\), \(dy = -1.9 - (-2) = 0.1\).

    \[
    df = 4(0.05) + 9(0.1) = 0.2 + 0.9 = 1.1 .
    \]

    \[
    \boxed{\Delta f \approx 1.1}
    \]

    **Check.** \(f(1, -2) = -8 + 3 - 2 = -7\) and \(f(1.05, -1.9) = -7.22 + 3.3075 - 1.995 = -5.9075\), so the exact change is \(1.0925\).

### Exercise 63

**Task.** The volume of a cylinder is \(V = \pi r^2h\). Find the approximate percentage change in \(V\) when \(r\) decreases by \(3\%\) and \(h\) increases by \(2\%\).

??? success "Solution"
    **Differential.** \(V_r = 2\pi rh\), \(V_h = \pi r^2\), so

    \[
    dV = 2\pi rh \dd r + \pi r^2 \dd h .
    \]

    **Relative change.** Divide by \(V = \pi r^2h\):

    \[
    \frac{dV}{V} = \frac{2\pi rh \dd r}{\pi r^2h} + \frac{\pi r^2 \dd h}{\pi r^2h} = 2\frac{dr}{r} + \frac{dh}{h} .
    \]

    **Substitute** \(\frac{dr}{r} = -0.03\), \(\frac{dh}{h} = 0.02\):

    \[
    \frac{dV}{V} = 2(-0.03) + 0.02 = -0.06 + 0.02 = -0.04 .
    \]

    \[
    \boxed{V \text{ decreases by about } 4\%}
    \]

    **Check.** Exactly, the new volume is \(\pi(0.97r)^2(1.02h) = 0.959718\,\pi r^2h\), a decrease of about \(4.03\%\).

### Exercise 64

**Task.** The volume of an ellipsoid with axes \(2a\), \(2b\), \(2c\) is \(V = \frac43\pi abc\) (the book writes the formula as \(V = \pi abc\); the constant factor does not affect percentage changes). Find the percentage change in \(V\) when \(a\) increases by \(2\%\), \(b\) increases by \(1.5\%\) and \(c\) decreases by \(2.5\%\).

??? success "Solution"
    **Differential.** For \(V = Kabc\) with a constant \(K\) (either \(\pi\) or \(\frac43\pi\)):

    \[
    dV = Kbc \dd a + Kac \dd b + Kab \dd c .
    \]

    **Relative change.** Divide by \(V = Kabc\); the constant \(K\) cancels:

    \[
    \frac{dV}{V} = \frac{da}{a} + \frac{db}{b} + \frac{dc}{c} .
    \]

    **Substitute.**

    \[
    \frac{dV}{V} = 0.02 + 0.015 - 0.025 = 0.01 .
    \]

    \[
    \boxed{V \text{ increases by about } 1\%}
    \]

    **Check.** Exactly, \(1.02 \cdot 1.015 \cdot 0.975 = 1.0094175\), an increase of about \(0.94\%\).

### Exercise 65

**Task.** A hemispherical tank of radius \(1.5\) m holds water to a depth of \(1\) m. The level drops by \(0.05\) m (to \(0.95\) m). (a) Approximate the change in the volume of water, using the volume of a spherical cap \(V = \frac13\pi h^2(3r - h)\) (sphere radius \(r\), cap thickness \(h\)). (b) Approximate the change in the area of the water surface.

??? success "Solution"
    **Setup.** The water is a cap of the sphere of radius \(r = 1.5\), with thickness \(h\) = the depth. Only \(h\) changes: \(h = 1\), \(dh = -0.05\).

    **(a) Volume.** Expand: \(V = \frac{\pi}{3}(3rh^2 - h^3)\). With \(r\) fixed,

    \[
    \frac{dV}{dh} = \frac{\pi}{3}(6rh - 3h^2) = \pi(2rh - h^2) .
    \]

    At \(r = 1.5\), \(h = 1\): \(\frac{dV}{dh} = \pi(3 - 1) = 2\pi\). So

    \[
    dV = 2\pi \cdot (-0.05) = -0.1\pi \approx -0.314 .
    \]

    \[
    \boxed{\text{(a) } \Delta V \approx -0.1\pi \approx -0.314 \text{ m}^3 \text{ (about 314 liters leave the tank)}}
    \]

    **(b) Surface area.** The water surface is a disk. Its radius \(\rho\) comes from the right triangle formed by the center of the sphere, the center of the disk and the edge of the disk: the hypotenuse is \(r\), and the center of the disk is at distance \(r - h\) below the center of the sphere, so

    \[
    \rho^2 = r^2 - (r - h)^2 = r^2 - r^2 + 2rh - h^2 = 2rh - h^2, \qquad A = \pi\rho^2 = \pi(2rh - h^2) .
    \]

    (At \(h = 1\): \(\rho^2 = 3 - 1 = 2\), so \(\rho = \sqrt2 \approx 1.41\) m.) With \(r\) fixed,

    \[
    \frac{dA}{dh} = \pi(2r - 2h) = \pi(3 - 2) = \pi, \qquad dA = \pi \cdot (-0.05) = -0.05\pi \approx -0.157 .
    \]

    \[
    \boxed{\text{(b) } \Delta A \approx -0.05\pi \approx -0.157 \text{ m}^2}
    \]

    **Checks.** Notice \(\frac{dV}{dh} = \pi(2rh - h^2) = A\): lowering the level by \(dh\) removes a thin slab of about area times thickness, as expected. Exact changes: \(V(0.95) - V(1) \approx -0.310\) m\(^3\) and \(A(0.95) - A(1) \approx -0.165\) m\(^2\).
    ![Exercise 65 (my own drawing): cross-section of the hemispherical tank of radius r = 1.5, water depth h, and the right triangle with sides r - h and rho (radius of the water surface) and hypotenuse r.](../figures/15-review-ex65.svg){ .figure }

### Method for Exercises 66–69

Each solution follows the same steps.

- **Partial derivatives** \(f_x\), \(f_y\) (polynomials here, so they exist everywhere and the only critical points are where both are \(0\)).
- **Critical points:** solve \(f_x = 0\) and \(f_y = 0\) together, keeping every case.
- **Second derivatives** \(f_{xx}\), \(f_{yy}\), \(f_{xy}\) (polynomials, so continuous, and the Second Derivative Test applies) and \(D = f_{xx}f_{yy} - f_{xy}^2\).
- **Classify** each point by the sign of \(D\) (and of \(f_{xx}\) when \(D > 0\)).

The book also asks to confirm with a graphing utility; here the classification was confirmed numerically by the check script (values of \(f\) at nearby points).

### Exercise 66

**Task.** Find the critical points of \(f(x, y) = x^4 + y^4 - 16xy\) and classify them (local maximum, local minimum, saddle point, or test inconclusive).

??? success "Solution"
    **Partial derivatives.**

    \[
    f_x = 4x^3 - 16y, \qquad f_y = 4y^3 - 16x .
    \]

    **Critical points.** From \(f_x = 0\): \(y = \frac{x^3}{4}\). Substitute into \(f_y = 0\):

    \[
    4\left(\frac{x^3}{4}\right)^3 - 16x = 0 \iff \frac{4x^9}{64} - 16x = 0 \iff \frac{x^9}{16} - 16x = 0 \iff x\left(x^8 - 256\right) = 0 .
    \]

    So \(x = 0\) or \(x^8 = 256 = 2^8\), that is, \(x = 2\) or \(x = -2\). Then \(y = \frac{x^3}{4}\) gives \(y = 0\), \(y = 2\), \(y = -2\):

    \[
    (0, 0), \qquad (2, 2), \qquad (-2, -2) .
    \]

    **Second derivatives.**

    \[
    f_{xx} = 12x^2, \qquad f_{yy} = 12y^2, \qquad f_{xy} = -16, \qquad D = 144x^2y^2 - 256 .
    \]

    **Classify.**

    - \((0, 0)\): \(D = 0 - 256 = -256 < 0\): **saddle point**, \(f(0, 0) = 0\).
    - \((2, 2)\): \(D = 144 \cdot 16 - 256 = 2048 > 0\) and \(f_{xx} = 48 > 0\): **local minimum**, \(f(2, 2) = 16 + 16 - 64 = -32\).
    - \((-2, -2)\): \(D = 2048 > 0\), \(f_{xx} = 48 > 0\): **local minimum**, \(f(-2, -2) = 16 + 16 - 64 = -32\).

    \[
    \boxed{\text{saddle point at } (0, 0);\ \text{local minima at } (2, 2) \text{ and } (-2, -2) \text{ with value } -32}
    \]

### Exercise 67

**Task.** Find the critical points of \(f(x, y) = \frac{x^3}{3} - \frac{y^3}{3} + 2xy\) and classify them.

??? success "Solution"
    **Partial derivatives.**

    \[
    f_x = x^2 + 2y, \qquad f_y = -y^2 + 2x .
    \]

    **Critical points.** From \(f_x = 0\): \(y = -\frac{x^2}{2}\). Substitute into \(f_y = 0\):

    \[
    -\left(-\frac{x^2}{2}\right)^2 + 2x = 0 \iff -\frac{x^4}{4} + 2x = 0 \iff -\frac{x}{4}\left(x^3 - 8\right) = 0 .
    \]

    So \(x = 0\) or \(x^3 = 8\), \(x = 2\). Then \(y = -\frac{x^2}{2}\) gives \(y = 0\) or \(y = -2\):

    \[
    (0, 0), \qquad (2, -2) .
    \]

    **Second derivatives.**

    \[
    f_{xx} = 2x, \qquad f_{yy} = -2y, \qquad f_{xy} = 2, \qquad D = (2x)(-2y) - 4 = -4xy - 4 .
    \]

    **Classify.**

    - \((0, 0)\): \(D = -4 < 0\): **saddle point**, \(f(0, 0) = 0\).
    - \((2, -2)\): \(D = -4(2)(-2) - 4 = 16 - 4 = 12 > 0\) and \(f_{xx} = 4 > 0\): **local minimum**, with

    \[
    f(2, -2) = \frac83 - \frac{-8}{3} + 2(2)(-2) = \frac83 + \frac83 - 8 = -\frac83 .
    \]

    \[
    \boxed{\text{saddle point at } (0, 0);\ \text{local minimum at } (2, -2) \text{ with value } -\tfrac83}
    \]

### Exercise 68

**Task.** Find the critical points of \(f(x, y) = xy(2 + x)(y - 3)\) and classify them.

??? success "Solution"
    **Write \(f\) as a product of two one-variable factors.** \(f = \bigl[x(2 + x)\bigr]\bigl[y(y - 3)\bigr] = (x^2 + 2x)(y^2 - 3y)\).

    **Partial derivatives.**

    \[
    f_x = (2x + 2)(y^2 - 3y) = 2(x + 1)\,y(y - 3), \qquad f_y = (x^2 + 2x)(2y - 3) = x(x + 2)(2y - 3) .
    \]

    **Critical points.** \(f_x = 0\) when \(x = -1\) or \(y = 0\) or \(y = 3\). Combine each case with \(f_y = 0\) (\(x = 0\), \(x = -2\) or \(y = \frac32\)):

    - \(x = -1\): then \(x(x + 2) = -1 \ne 0\), so \(f_y = 0\) needs \(y = \frac32\): the point \(\left(-1, \frac32\right)\).
    - \(y = 0\): then \(2y - 3 = -3 \ne 0\), so \(f_y = 0\) needs \(x = 0\) or \(x = -2\): the points \((0, 0)\), \((-2, 0)\).
    - \(y = 3\): then \(2y - 3 = 3 \ne 0\), so \(x = 0\) or \(x = -2\): the points \((0, 3)\), \((-2, 3)\).

    **Second derivatives.**

    \[
    f_{xx} = 2(y^2 - 3y), \qquad f_{yy} = 2(x^2 + 2x), \qquad f_{xy} = (2x + 2)(2y - 3) .
    \]

    **Classify.**

    - \((0, 0)\): \(f_{xx} = 0\), \(f_{yy} = 0\), \(f_{xy} = (2)(-3) = -6\); \(D = 0 - 36 < 0\): saddle point.
    - \((-2, 0)\): \(f_{xx} = 0\), \(f_{yy} = 2(4 - 4) = 0\), \(f_{xy} = (-2)(-3) = 6\); \(D = -36 < 0\): saddle point.
    - \((0, 3)\): \(f_{xx} = 2(9 - 9) = 0\), \(f_{yy} = 0\), \(f_{xy} = (2)(3) = 6\); \(D = -36 < 0\): saddle point.
    - \((-2, 3)\): \(f_{xx} = 0\), \(f_{yy} = 0\), \(f_{xy} = (-2)(3) = -6\); \(D = -36 < 0\): saddle point.
    - \(\left(-1, \frac32\right)\): \(f_{xx} = 2\left(\frac94 - \frac92\right) = -\frac92\), \(f_{yy} = 2(1 - 2) = -2\), \(f_{xy} = 0 \cdot 0 = 0\); \(D = \left(-\frac92\right)(-2) - 0 = 9 > 0\) and \(f_{xx} < 0\): **local maximum**, with

    \[
    f\left(-1, \tfrac32\right) = (1 - 2)\left(\tfrac94 - \tfrac92\right) = (-1)\left(-\tfrac94\right) = \tfrac94 .
    \]

    \[
    \boxed{\text{saddle points at } (0, 0), (-2, 0), (0, 3), (-2, 3);\ \text{local maximum at } \left(-1, \tfrac32\right) \text{ with value } \tfrac94}
    \]

    The four saddle points are where the zero set of \(f\), the four lines \(x = 0\), \(x = -2\), \(y = 0\), \(y = 3\), cross; between them \(f\) has a single hill.

### Exercise 69

**Task.** Find the critical points of \(f(x, y) = 10 - x^3 - y^3 - 3x^2 + 3y^2\) and classify them.

??? success "Solution"
    **Partial derivatives.**

    \[
    f_x = -3x^2 - 6x = -3x(x + 2), \qquad f_y = -3y^2 + 6y = -3y(y - 2) .
    \]

    **Critical points.** Each equation involves one variable only: \(f_x = 0 \iff x = 0\) or \(x = -2\); \(f_y = 0 \iff y = 0\) or \(y = 2\). All four combinations:

    \[
    (0, 0), \qquad (0, 2), \qquad (-2, 0), \qquad (-2, 2) .
    \]

    **Second derivatives.**

    \[
    f_{xx} = -6x - 6, \qquad f_{yy} = -6y + 6, \qquad f_{xy} = 0, \qquad D = (-6x - 6)(-6y + 6) .
    \]

    **Classify.**

    - \((0, 0)\): \(f_{xx} = -6\), \(f_{yy} = 6\), \(D = -36 < 0\): **saddle point**, \(f = 10\).
    - \((0, 2)\): \(f_{xx} = -6\), \(f_{yy} = -6\), \(D = 36 > 0\), \(f_{xx} < 0\): **local maximum**, \(f = 10 - 8 + 12 = 14\).
    - \((-2, 0)\): \(f_{xx} = 6\), \(f_{yy} = 6\), \(D = 36 > 0\), \(f_{xx} > 0\): **local minimum**, \(f = 10 + 8 - 12 = 6\).
    - \((-2, 2)\): \(f_{xx} = 6\), \(f_{yy} = -6\), \(D = -36 < 0\): **saddle point**, \(f = 10 + 8 - 8 - 12 + 12 = 10\).

    \[
    \boxed{\text{local max } f(0, 2) = 14;\ \text{local min } f(-2, 0) = 6;\ \text{saddle points at } (0, 0) \text{ and } (-2, 2)}
    \]

### Exercise 70

**Task.** Find the absolute maximum and minimum values of \(f(x, y) = \frac{x^3}{3} - \frac{y^3}{3} + 2xy\) on the rectangle \(R = \{(x, y) : 0 \le x \le 3,\ -1 \le y \le 1\}\).

??? success "Solution"
    **Existence.** \(f\) is a polynomial (continuous) and \(R\) is closed and bounded, so the absolute maximum and minimum exist (Extreme Value Theorem).

    **Interior.** From Exercise 67 (same function) the critical points are \((0, 0)\) and \((2, -2)\). Neither is in the interior \(0 < x < 3\), \(-1 < y < 1\): \((0, 0)\) is on the edge \(x = 0\), and \((2, -2)\) is outside \(R\). So the extreme values occur on the boundary.

    **Edge \(x = 0\), \(-1 \le y \le 1\):** \(f = -\frac{y^3}{3}\), decreasing in \(y\) (its derivative \(-y^2 \le 0\)). Values from \(f(0, -1) = \frac13\) down to \(f(0, 1) = -\frac13\).

    **Edge \(x = 3\), \(-1 \le y \le 1\):** \(f = 9 - \frac{y^3}{3} + 6y\). Derivative \(-y^2 + 6 > 0\) for \(\norm{y} \le 1\), so it is increasing: from \(f(3, -1) = 9 + \frac13 - 6 = \frac{10}{3}\) to \(f(3, 1) = 9 - \frac13 + 6 = \frac{44}{3}\).

    **Edge \(y = 1\), \(0 \le x \le 3\):** \(f = \frac{x^3}{3} - \frac13 + 2x\). Derivative \(x^2 + 2 > 0\): increasing, from \(-\frac13\) to \(\frac{44}{3}\).

    **Edge \(y = -1\), \(0 \le x \le 3\):** \(f = \frac{x^3}{3} + \frac13 - 2x\). Derivative \(x^2 - 2 = 0\) at \(x = \sqrt2\) (inside \([0, 3]\); \(x = -\sqrt2\) is not). Values:

    \[
    f(\sqrt2, -1) = \frac{2\sqrt2}{3} + \frac13 - 2\sqrt2 = \frac{1 - 4\sqrt2}{3} \approx -1.552, \qquad f(0, -1) = \frac13, \qquad f(3, -1) = \frac{10}{3} .
    \]

    **Compare all candidates.**

    \[
    \frac13,\ -\frac13,\ \frac{10}{3},\ \frac{44}{3} \approx 14.67,\ \frac{1 - 4\sqrt2}{3} \approx -1.552 .
    \]

    \[
    \boxed{\text{absolute max } f(3, 1) = \tfrac{44}{3};\quad \text{absolute min } f\left(\sqrt2, -1\right) = \tfrac{1 - 4\sqrt2}{3} \approx -1.55}
    \]
    ![Exercise 70: the rectangle R (shaded), the absolute maximum at (3, 1) (red), the absolute minimum at (sqrt 2, -1) (blue), and the other candidates (black).](../figures/15-review-ex70.svg){ .figure }

### Exercise 71

**Task.** Find the absolute maximum and minimum values of \(f(x, y) = x^4 + y^4 - 4xy + 1\) on the square \(R = \{(x, y) : -2 \le x \le 2,\ -2 \le y \le 2\}\).

??? success "Solution"
    **Existence.** \(f\) is continuous and \(R\) is closed and bounded.

    **Interior critical points.** \(f_x = 4x^3 - 4y\), \(f_y = 4y^3 - 4x\). From \(f_x = 0\), \(y = x^3\); then \(f_y = 0\) gives

    \[
    4x^9 - 4x = 0 \iff 4x(x^8 - 1) = 0 \iff x = 0,\ 1,\ -1 .
    \]

    The points are \((0, 0)\), \((1, 1)\), \((-1, -1)\), all in the interior.

    \[
    f(0, 0) = 1, \qquad f(1, 1) = 1 + 1 - 4 + 1 = -1, \qquad f(-1, -1) = 1 + 1 - 4 + 1 = -1 .
    \]

    **Edge \(x = 2\):** \(h(y) = 16 + y^4 - 8y + 1 = y^4 - 8y + 17\), \(-2 \le y \le 2\). \(h'(y) = 4y^3 - 8 = 0 \iff y^3 = 2 \iff y = \sqrt[3]{2} \approx 1.26\).

    \[
    \begin{gathered}
    h\left(\sqrt[3]2\right) = 2\sqrt[3]2 - 8\sqrt[3]2 + 17 = 17 - 6\sqrt[3]2 \approx 9.44, \\
    h(-2) = 16 + 16 + 17 = 49, \qquad h(2) = 16 - 16 + 17 = 17 .
    \end{gathered}
    \]

    (Here \(y^4 = y \cdot y^3 = 2\sqrt[3]2\).)

    **Edge \(x = -2\):** \(f = y^4 + 8y + 17\). Replacing \(y\) by \(-y\) turns it into the previous edge, so the values are the same: \(17 - 6\sqrt[3]2\) at \(y = -\sqrt[3]2\), \(49\) at \(y = 2\), \(17\) at \(y = -2\).

    **Edges \(y = \pm 2\):** \(f\) is symmetric in \(x\) and \(y\) (\(f(x, y) = f(y, x)\)), so these edges give the same values: \(49\) at \((-2, 2)\) and \((2, -2)\), \(17\) at \((2, 2)\) and \((-2, -2)\), \(17 - 6\sqrt[3]2\) at \((\sqrt[3]2, 2)\) and \((-\sqrt[3]2, -2)\).

    **Compare.** The candidates are \(1\), \(-1\), \(17 - 6\sqrt[3]2 \approx 9.44\), \(17\), \(49\).

    \[
    \boxed{\text{absolute max } 49 \text{ at } (2, -2) \text{ and } (-2, 2);\quad \text{absolute min } -1 \text{ at } (1, 1) \text{ and } (-1, -1)}
    \]
    ![Exercise 71: the square R (shaded), the absolute maxima at (2, -2) and (-2, 2) (red), the absolute minima at (1, 1) and (-1, -1) (blue), and the saddle point (0, 0) (black).](../figures/15-review-ex71.svg){ .figure }

### Exercise 72

**Task.** Find the absolute maximum and minimum values of \(f(x, y) = x^2y - y^3\) on the triangle \(R = \{(x, y) : 0 \le x \le 2,\ 0 \le y \le 2 - x\}\).

??? success "Solution"
    **Existence.** \(f\) is continuous and the closed triangle with vertices \((0, 0)\), \((2, 0)\), \((0, 2)\) is closed and bounded.

    **Interior critical points.** \(f_x = 2xy\), \(f_y = x^2 - 3y^2\). \(f_x = 0\) means \(x = 0\) or \(y = 0\).

    - \(x = 0\): \(f_y = -3y^2 = 0\) gives \(y = 0\).
    - \(y = 0\): \(f_y = x^2 = 0\) gives \(x = 0\).

    The only critical point is \((0, 0)\), a corner of \(R\), not an interior point. So the extremes are on the boundary.

    **Edge \(y = 0\), \(0 \le x \le 2\):** \(f = 0\).

    **Edge \(x = 0\), \(0 \le y \le 2\):** \(f = -y^3\), decreasing, from \(0\) at \((0, 0)\) to \(-8\) at \((0, 2)\).

    **Edge \(y = 2 - x\), \(0 \le x \le 2\):** factor first:

    \[
    f = y(x^2 - y^2) = y(x - y)(x + y) = (2 - x)\bigl(x - (2 - x)\bigr)(2) = 2(2 - x)(2x - 2) = 4(2 - x)(x - 1) .
    \]

    Call this \(k(x) = 4(-x^2 + 3x - 2)\). \(k'(x) = 4(-2x + 3) = 0 \iff x = \frac32\), with \(y = 2 - \frac32 = \frac12\):

    \[
    k\left(\tfrac32\right) = 4\left(\tfrac12\right)\left(\tfrac12\right) = 1; \qquad k(0) = 4(2)(-1) = -8, \qquad k(2) = 0 .
    \]

    **Compare.** Candidates: \(0\), \(-8\), \(1\).

    \[
    \boxed{\text{absolute max } f\left(\tfrac32, \tfrac12\right) = 1;\quad \text{absolute min } f(0, 2) = -8}
    \]
    ![Exercise 72: the triangle R (shaded), the absolute maximum at (3/2, 1/2) (red), the absolute minimum at (0, 2) (blue), and the other candidates (black).](../figures/15-review-ex72.svg){ .figure }

### Exercise 73

**Task.** Find the absolute maximum and minimum values of \(f(x, y) = xy\) on the half-disk \(R = \{(x, y) : -1 \le x \le 1,\ 0 \le y \le \sqrt{1 - x^2}\}\).

??? success "Solution"
    **Existence.** \(f\) is continuous and \(R\) (the upper half of the unit disk with its boundary) is closed and bounded.

    **Interior critical points.** \(f_x = y\), \(f_y = x\); both are \(0\) only at \((0, 0)\), which lies on the boundary (the diameter), not in the interior.

    **Diameter \(y = 0\), \(-1 \le x \le 1\):** \(f = 0\).

    **Semicircle \(x = \cos t\), \(y = \sin t\), \(0 \le t \le \pi\):**

    \[
    f = \cos t\sin t = \frac12\sin 2t .
    \]

    For \(0 \le t \le \pi\), \(2t\) runs over \([0, 2\pi]\), so \(\frac12\sin 2t\) has its largest value \(\frac12\) at \(2t = \frac{\pi}{2}\) (\(t = \frac{\pi}{4}\)) and its smallest value \(-\frac12\) at \(2t = \frac{3\pi}{2}\) (\(t = \frac{3\pi}{4}\)). The endpoints \(t = 0\), \(t = \pi\) give \(0\).

    The points are \(t = \frac{\pi}{4}\): \(\left(\frac{\sqrt2}{2}, \frac{\sqrt2}{2}\right)\) and \(t = \frac{3\pi}{4}\): \(\left(-\frac{\sqrt2}{2}, \frac{\sqrt2}{2}\right)\).

    **Compare.** Candidates: \(0\), \(\frac12\), \(-\frac12\).

    \[
    \boxed{\text{absolute max } \tfrac12 \text{ at } \left(\tfrac{\sqrt2}{2}, \tfrac{\sqrt2}{2}\right);\quad \text{absolute min } -\tfrac12 \text{ at } \left(-\tfrac{\sqrt2}{2}, \tfrac{\sqrt2}{2}\right)}
    \]
    ![Exercise 73: the half-disk R (shaded) with level curves xy = c (gray), the absolute maximum (red) and absolute minimum (blue) on the semicircle.](../figures/15-review-ex73.svg){ .figure }

### Exercise 74

**Task.** Find the point on the plane \(x + y + 4z = 8\) closest to the origin, and argue that it gives an absolute minimum of the distance.

??? success "Solution"
    **Function to minimize.** Minimize the squared distance \(f(x, y, z) = x^2 + y^2 + z^2\) on the plane; the distance \(\sqrt f\) is smallest where \(f\) is. Solve the plane for \(x = 8 - y - 4z\) and put

    \[
    F(y, z) = (8 - y - 4z)^2 + y^2 + z^2, \qquad (y, z) \in \R^2 .
    \]

    **Critical points.**

    \[
    F_y = 2(8 - y - 4z)(-1) + 2y = -16 + 4y + 8z, \qquad F_z = 2(8 - y - 4z)(-4) + 2z = -64 + 8y + 34z .
    \]

    Setting both to \(0\): \(4y + 8z = 16\), that is, \(y = 4 - 2z\); and \(8y + 34z = 64\). Substitute: \(8(4 - 2z) + 34z = 64 \iff 32 + 18z = 64 \iff z = \frac{32}{18} = \frac{16}{9}\). Then \(y = 4 - \frac{32}{9} = \frac49\) and \(x = 8 - \frac49 - \frac{64}{9} = \frac{72 - 68}{9} = \frac49\).

    **Second Derivative Test.** \(F_{yy} = 4\), \(F_{zz} = 34\), \(F_{yz} = 8\); \(D = 4 \cdot 34 - 64 = 72 > 0\) and \(F_{yy} > 0\): a local minimum.

    **Why it is the absolute minimum.** \(F(y, z) \ge y^2 + z^2\), which grows without bound as \((y, z)\) moves away from the origin. So outside a large disk \(F\) is larger than \(F\left(\frac49, \frac{16}{9}\right)\); inside the closed disk \(F\) has an absolute minimum (Extreme Value Theorem), which must be at a critical point because it is smaller than the values on the edge of the disk. The only critical point is \(\left(\frac49, \frac{16}{9}\right)\). So it is the absolute minimum on the whole plane.

    \[
    \boxed{\text{closest point } \left(\tfrac49, \tfrac49, \tfrac{16}{9}\right),\quad \text{distance } \sqrt{\tfrac{16 + 16 + 256}{81}} = \tfrac{\sqrt{288}}{9} = \tfrac{4\sqrt2}{3} \approx 1.886}
    \]

    **Check with geometry.** The closest point lies on the normal line through the origin, \(t\ang{1, 1, 4}\); putting it in the plane, \(t + t + 16t = 8\) gives \(t = \frac49\), the same point. The distance formula from a point to a plane gives \(\frac{\norm{0 + 0 + 0 - 8}}{\sqrt{1 + 1 + 16}} = \frac{8}{\sqrt{18}} = \frac{4\sqrt2}{3}\) \(\checkmark\).

### Exercise 75

**Task.** Use Lagrange multipliers to find the absolute maximum and minimum values of \(f(x, y) = 2x + y + 10\) subject to \(2(x - 1)^2 + 4(y - 1)^2 = 1\).

??? success "Solution"
    **Hypotheses.** \(g(x, y) = 2(x - 1)^2 + 4(y - 1)^2 - 1\). Both \(f\) and \(g\) are polynomials. \(\nabla g = \ang{4(x - 1), 8(y - 1)}\) is \(\vb{0}\) only at \((1, 1)\), which is not on the constraint (\(g(1, 1) = -1\)). The constraint is an ellipse, closed and bounded, so the absolute extrema exist and occur at Lagrange points.

    **Lagrange equations.** \(\nabla f = \ang{2, 1}\).

    \[
    2 = 4\lambda(x - 1), \qquad 1 = 8\lambda(y - 1), \qquad 2(x - 1)^2 + 4(y - 1)^2 = 1 .
    \]

    \(\lambda \ne 0\) (otherwise the first equation reads \(2 = 0\)). So \(x - 1 = \frac{1}{2\lambda}\) and \(y - 1 = \frac{1}{8\lambda}\).

    **Substitute into the constraint.**

    \[
    2 \cdot \frac{1}{4\lambda^2} + 4 \cdot \frac{1}{64\lambda^2} = 1 \iff \frac{1}{2\lambda^2} + \frac{1}{16\lambda^2} = 1 \iff \frac{8 + 1}{16\lambda^2} = 1 \iff \lambda^2 = \frac{9}{16} \iff \lambda = \pm\frac34 .
    \]

    - \(\lambda = \frac34\): \(x = 1 + \frac23 = \frac53\), \(y = 1 + \frac16 = \frac76\); \(f = \frac{10}{3} + \frac76 + 10 = \frac{20 + 7 + 60}{6} = \frac{87}{6} = \frac{29}{2}\).
    - \(\lambda = -\frac34\): \(x = 1 - \frac23 = \frac13\), \(y = 1 - \frac16 = \frac56\); \(f = \frac23 + \frac56 + 10 = \frac{4 + 5 + 60}{6} = \frac{69}{6} = \frac{23}{2}\).

    Check on the constraint: \(2\left(\frac23\right)^2 + 4\left(\frac16\right)^2 = \frac89 + \frac19 = 1\) \(\checkmark\) (both points).

    \[
    \boxed{\text{absolute max } \tfrac{29}{2} \text{ at } \left(\tfrac53, \tfrac76\right);\quad \text{absolute min } \tfrac{23}{2} \text{ at } \left(\tfrac13, \tfrac56\right)}
    \]

### Exercise 76

**Task.** Use Lagrange multipliers to find the absolute maximum and minimum values of \(f(x, y) = xy\) subject to \(3x^2 - 2xy + 3y^2 = 4\).

??? success "Solution"
    **Hypotheses.** \(g = 3x^2 - 2xy + 3y^2 - 4\), \(\nabla g = \ang{6x - 2y, 6y - 2x}\). It is \(\vb{0}\) only when \(6x = 2y\) and \(6y = 2x\), that is \(y = 3x\) and \(x = 3y = 9x\), so \(x = y = 0\), which is not on the constraint. The constraint is an ellipse (the quadratic form \(3x^2 - 2xy + 3y^2 \ge 3x^2 + 3y^2 - (x^2 + y^2) = 2(x^2 + y^2)\) because \(2\norm{xy} \le x^2 + y^2\), so the curve lies in the disk \(x^2 + y^2 \le 2\)): closed and bounded.

    **Lagrange equations.** \(\nabla f = \ang{y, x}\).

    \[
    y = \lambda(6x - 2y), \qquad x = \lambda(6y - 2x), \qquad 3x^2 - 2xy + 3y^2 = 4 .
    \]

    **Eliminate \(\lambda\).** Subtract the second equation from the first:

    \[
    y - x = \lambda(6x - 2y - 6y + 2x) = \lambda(8x - 8y) = -8\lambda(y - x) \iff (y - x)(1 + 8\lambda) = 0 .
    \]

    **Case 1: \(y = x\).** Constraint: \(3x^2 - 2x^2 + 3x^2 = 4x^2 = 4\), so \(x = \pm 1\): points \((1, 1)\) and \((-1, -1)\), with \(f = 1\).

    **Case 2: \(\lambda = -\frac18\).** Then the first equation is \(y = -\frac18(6x - 2y) = -\frac34 x + \frac14 y\), so \(\frac34 y = -\frac34 x\), \(y = -x\). Constraint: \(3x^2 + 2x^2 + 3x^2 = 8x^2 = 4\), so \(x = \pm\frac{1}{\sqrt2}\): points \(\left(\frac{\sqrt2}{2}, -\frac{\sqrt2}{2}\right)\) and \(\left(-\frac{\sqrt2}{2}, \frac{\sqrt2}{2}\right)\), with \(f = -\frac12\).

    \[
    \boxed{\text{absolute max } 1 \text{ at } (1, 1), (-1, -1);\quad \text{absolute min } -\tfrac12 \text{ at } \pm\left(\tfrac{\sqrt2}{2}, -\tfrac{\sqrt2}{2}\right)}
    \]

### Exercise 77

**Task.** Use Lagrange multipliers to find the absolute maximum and minimum values of \(f(x, y, z) = x + 2y - z\) subject to \(x^2 + y^2 + z^2 = 1\).

??? success "Solution"
    **Hypotheses.** \(g = x^2 + y^2 + z^2 - 1\), \(\nabla g = \ang{2x, 2y, 2z} \ne \vb{0}\) on the unit sphere (the origin is not on it). The sphere is closed and bounded, so the extrema exist.

    **Lagrange equations.** \(\nabla f = \ang{1, 2, -1}\):

    \[
    1 = 2\lambda x, \qquad 2 = 2\lambda y, \qquad -1 = 2\lambda z, \qquad x^2 + y^2 + z^2 = 1 .
    \]

    \(\lambda \ne 0\), so \(x = \frac{1}{2\lambda}\), \(y = \frac{1}{\lambda}\), \(z = -\frac{1}{2\lambda}\).

    **Constraint.**

    \[
    \frac{1}{4\lambda^2} + \frac{1}{\lambda^2} + \frac{1}{4\lambda^2} = 1 \iff \frac{6}{4\lambda^2} = 1 \iff \lambda^2 = \frac32 \iff \lambda = \pm\sqrt{\tfrac32} = \pm\frac{\sqrt6}{2} .
    \]

    For \(\lambda = \frac{\sqrt6}{2}\): \(x = \frac{1}{\sqrt6}\), \(y = \frac{2}{\sqrt6}\), \(z = -\frac{1}{\sqrt6}\), and \(f = \frac{1 + 4 + 1}{\sqrt6} = \frac{6}{\sqrt6} = \sqrt6\). For \(\lambda = -\frac{\sqrt6}{2}\) all signs change and \(f = -\sqrt6\).

    \[
    \boxed{\text{absolute max } \sqrt6 \text{ at } \tfrac{1}{\sqrt6}\ang{1, 2, -1};\quad \text{absolute min } -\sqrt6 \text{ at } -\tfrac{1}{\sqrt6}\ang{1, 2, -1}}
    \]

    **Check.** \(f = \ang{1, 2, -1} \cdot \ang{x, y, z}\), and by the Cauchy–Schwarz inequality \(\norm{f} \le \norm{\ang{1, 2, -1}} \cdot 1 = \sqrt6\), with equality for \(\ang{x, y, z}\) parallel to \(\ang{1, 2, -1}\) \(\checkmark\).

### Exercise 78

**Task.** Use Lagrange multipliers to find the absolute maximum and minimum values of \(f(x, y, z) = x^2y^2z\) subject to \(2x^2 + y^2 + z^2 = 25\).

??? success "Solution"
    **Hypotheses.** \(g = 2x^2 + y^2 + z^2 - 25\), \(\nabla g = \ang{4x, 2y, 2z} \ne \vb{0}\) on the constraint (an ellipsoid, closed and bounded). So the extrema exist and are among the Lagrange points.

    **Lagrange equations.** \(\nabla f = \ang{2xy^2z, 2x^2yz, x^2y^2}\):

    \[
    2xy^2z = 4\lambda x, \qquad 2x^2yz = 2\lambda y, \qquad x^2y^2 = 2\lambda z, \qquad 2x^2 + y^2 + z^2 = 25 .
    \]

    **Case A: \(x = 0\) or \(y = 0\).** Then \(f = 0\). (Such points exist on the ellipsoid, for example \((0, 0, 5)\).)

    **Case B: \(x \ne 0\) and \(y \ne 0\).** Divide the first equation by \(2x\) and the second by \(2y\):

    \[
    y^2z = 2\lambda, \qquad x^2z = \lambda .
    \]

    So \(y^2z = 2x^2z\). If \(z = 0\), then \(f = 0\) (already in the list). If \(z \ne 0\): \(y^2 = 2x^2\). The third equation, with \(\lambda = x^2z\), gives \(x^2y^2 = 2x^2z \cdot z\), so \(y^2 = 2z^2\) (dividing by \(x^2 \ne 0\)). Then \(2x^2 = y^2 = 2z^2\), so \(x^2 = z^2\) and \(y^2 = 2x^2\).

    **Constraint.**

    \[
    2x^2 + 2x^2 + x^2 = 5x^2 = 25 \iff x^2 = 5, \quad y^2 = 10, \quad z^2 = 5 .
    \]

    So \(x = \pm\sqrt5\), \(y = \pm\sqrt{10}\), \(z = \pm\sqrt5\), and

    \[
    f = x^2y^2z = 5 \cdot 10 \cdot z = 50z = \pm 50\sqrt5 .
    \]

    **Compare.** The candidate values are \(0\), \(50\sqrt5\), \(-50\sqrt5\).

    \[
    \boxed{\begin{gathered}\text{absolute max } 50\sqrt5 \approx 111.8 \text{ at } \left(\pm\sqrt5, \pm\sqrt{10}, \sqrt5\right); \\ \text{absolute min } -50\sqrt5 \text{ at } \left(\pm\sqrt5, \pm\sqrt{10}, -\sqrt5\right)\end{gathered}}
    \]

    (all four sign choices of \(x\) and \(y\) in each case). Check: \(2 \cdot 5 + 10 + 5 = 25\) \(\checkmark\).

### Exercise 79

**Task.** Use Lagrange multipliers to find the dimensions of the rectangle of largest perimeter, with sides parallel to the axes, inscribed in the ellipse \(\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1\).

??? success "Solution"
    **Setup.** By symmetry the rectangle has vertices \((\pm x, \pm y)\) with \((x, y)\) on the ellipse, \(x \ge 0\), \(y \ge 0\). Its sides are \(2x\) and \(2y\), so the perimeter is

    \[
    P(x, y) = 4x + 4y, \qquad \text{constraint } g(x, y) = \frac{x^2}{a^2} + \frac{y^2}{b^2} - 1 = 0 .
    \]

    **Hypotheses.** \(\nabla g = \ang{\frac{2x}{a^2}, \frac{2y}{b^2}} \ne \vb{0}\) on the ellipse. The quarter ellipse with \(x, y \ge 0\) is closed and bounded, so the maximum exists; at its endpoints \((a, 0)\) and \((0, b)\) the rectangle is flat, with \(P = 4a\) or \(4b\).

    **Lagrange equations.**

    \[
    4 = \lambda\frac{2x}{a^2}, \qquad 4 = \lambda\frac{2y}{b^2} .
    \]

    \(\lambda \ne 0\), and \(x = \frac{2a^2}{\lambda}\), \(y = \frac{2b^2}{\lambda}\) (positive, so \(\lambda > 0\)).

    **Constraint.**

    \[
    \frac{4a^4}{\lambda^2 a^2} + \frac{4b^4}{\lambda^2 b^2} = 1 \iff \frac{4(a^2 + b^2)}{\lambda^2} = 1 \iff \lambda = 2\sqrt{a^2 + b^2} .
    \]

    So

    \[
    x = \frac{a^2}{\sqrt{a^2 + b^2}}, \qquad y = \frac{b^2}{\sqrt{a^2 + b^2}}, \qquad P = \frac{4(a^2 + b^2)}{\sqrt{a^2 + b^2}} = 4\sqrt{a^2 + b^2} .
    \]

    **Compare with the endpoints.** \(4\sqrt{a^2 + b^2} > 4a\) and \(> 4b\), so the Lagrange point gives the maximum.

    \[
    \boxed{\text{dimensions } \frac{2a^2}{\sqrt{a^2 + b^2}} \times \frac{2b^2}{\sqrt{a^2 + b^2}},\quad \text{maximum perimeter } 4\sqrt{a^2 + b^2}}
    \]

    **Check.** For a circle (\(a = b\)) this is the square of side \(\frac{2a^2}{a\sqrt2} = \sqrt2\,a\), as expected.
    ![Exercise 79: the ellipse x^2/a^2 + y^2/b^2 = 1 drawn for a = 3, b = 2 (red), with the inscribed rectangle of largest perimeter (blue) and its corner (a^2, b^2)/sqrt(a^2 + b^2).](../figures/15-review-ex79.svg){ .figure }

### Exercise 80

**Task.** Use Lagrange multipliers to find the dimensions of the closed right circular cylinder (with both ends) of minimum surface area with volume \(32\pi\) in\(^3\), and argue that it is an absolute minimum.

??? success "Solution"
    **Setup.** Radius \(r > 0\), height \(h > 0\).

    \[
    S(r, h) = 2\pi r^2 + 2\pi rh \ \text{(two ends plus the side)}, \qquad g(r, h) = \pi r^2h - 32\pi = 0 .
    \]

    **Hypotheses.** \(\nabla g = \ang{2\pi rh, \pi r^2} \ne \vb{0}\) for \(r > 0\).

    **Lagrange equations.**

    \[
    4\pi r + 2\pi h = \lambda \cdot 2\pi rh, \qquad 2\pi r = \lambda\pi r^2 .
    \]

    From the second (\(r > 0\)): \(\lambda = \frac{2}{r}\). Substitute in the first:

    \[
    4\pi r + 2\pi h = \frac{2}{r} \cdot 2\pi rh = 4\pi h \iff 4\pi r = 2\pi h \iff h = 2r .
    \]

    **Constraint.** \(\pi r^2(2r) = 32\pi \iff r^3 = 16 \iff r = \sqrt[3]{16} = 2\sqrt[3]2 \approx 2.52\), and \(h = 2r = 4\sqrt[3]2 \approx 5.04\).

    **Why this is the absolute minimum.** On the constraint \(h = \frac{32}{r^2}\), so the area is a function of \(r\) alone:

    \[
    A(r) = 2\pi r^2 + 2\pi r \cdot \frac{32}{r^2} = 2\pi r^2 + \frac{64\pi}{r}, \qquad r > 0 .
    \]

    \(A'(r) = 4\pi r - \frac{64\pi}{r^2} = \frac{4\pi(r^3 - 16)}{r^2}\) is negative for \(r < \sqrt[3]{16}\) and positive for \(r > \sqrt[3]{16}\). So \(A\) decreases and then increases: \(r = \sqrt[3]{16}\) gives the absolute minimum. The value is \(A = 2\pi r^2 + 2\pi r \cdot 2r = 6\pi r^2 = 6\pi \cdot 16^{2/3} = 24\pi\sqrt[3]4 \approx 119.7\) in\(^2\).

    \[
    \boxed{r = 2\sqrt[3]2 \approx 2.52 \text{ in},\quad h = 4\sqrt[3]2 \approx 5.04 \text{ in} \ (h = 2r),\quad S_{\min} = 24\pi\sqrt[3]4 \approx 119.7 \text{ in}^2}
    \]

### Exercise 81

**Task.** Find the point(s) on the cone \(z^2 - x^2 - y^2 = 0\) closest to the point \((1, 3, 1)\), and argue that you have an absolute minimum of the distance.

??? success "Solution"
    **Function to minimize.** The squared distance \(f = (x - 1)^2 + (y - 3)^2 + (z - 1)^2\) on \(g = z^2 - x^2 - y^2 = 0\).

    **Hypotheses.** \(\nabla g = \ang{-2x, -2y, 2z}\) is \(\vb{0}\) only at the vertex \((0, 0, 0)\), where the cone is not smooth. Theorem 15.16 does not cover that point, so we add it to the list of candidates: \(f(0, 0, 0) = 1 + 9 + 1 = 11\).

    **Lagrange equations.**

    \[
    2(x - 1) = -2\lambda x, \qquad 2(y - 3) = -2\lambda y, \qquad 2(z - 1) = 2\lambda z, \qquad z^2 = x^2 + y^2 .
    \]

    From the first two: \(x(1 + \lambda) = 1\) and \(y(1 + \lambda) = 3\), so \(\lambda \ne -1\), \(x = \frac{1}{1 + \lambda}\), \(y = \frac{3}{1 + \lambda}\), and \(y = 3x\). From the third: \(z(1 - \lambda) = 1\), so \(\lambda \ne 1\) and \(z = \frac{1}{1 - \lambda}\).

    **A relation between \(x\) and \(z\).** The first and third equations say \(\lambda x = 1 - x\) and \(\lambda z = z - 1\). Compute \(\lambda xz\) in two ways: multiplying the first by \(z\) gives \(\lambda xz = z - xz\), and multiplying the second by \(x\) gives \(\lambda xz = xz - x\). So \(z - xz = xz - x\), that is

    \[
    2xz = x + z .
    \]

    **Constraint.** With \(y = 3x\): \(z^2 = x^2 + 9x^2 = 10x^2\), so \(z = \sqrt{10}\,x\) or \(z = -\sqrt{10}\,x\). Also \(x \ne 0\), because \(x(1 + \lambda) = 1\).

    - \(z = \sqrt{10}\,x\): \(2\sqrt{10}\,x^2 = (1 + \sqrt{10})x\); divide by \(2\sqrt{10}\,x\) (allowed, \(x \ne 0\)): \(x = \frac{1 + \sqrt{10}}{2\sqrt{10}} = \frac12 + \frac{\sqrt{10}}{20}\), \(y = 3x\), \(z = \sqrt{10}\,x = \frac{\sqrt{10} + 1}{2}\).
    - \(z = -\sqrt{10}\,x\): \(-2\sqrt{10}\,x^2 = (1 - \sqrt{10})x\); divide by \(-2\sqrt{10}\,x\): \(x = \frac{\sqrt{10} - 1}{2\sqrt{10}} = \frac12 - \frac{\sqrt{10}}{20}\), \(y = 3x\), \(z = -\sqrt{10}\,x = \frac{1 - \sqrt{10}}{2}\).

    **Values.** Use the half-plane picture: a point of the cone with \(y = 3x\), \(x > 0\) is at distance \(\rho = \sqrt{x^2 + y^2} = \sqrt{10}\,x\) from the \(z\)-axis, and \((1, 3, 1)\) is at distance \(\sqrt{10}\) from the axis at height \(1\). In the first case \(\rho = z = \frac{\sqrt{10} + 1}{2}\):

    \[
    f = \left(\sqrt{10} - \rho\right)^2 + (1 - z)^2 = \left(\frac{\sqrt{10} - 1}{2}\right)^2 + \left(\frac{1 - \sqrt{10}}{2}\right)^2 = \frac{(\sqrt{10} - 1)^2}{2} = \frac{11 - 2\sqrt{10}}{2} \approx 2.338 .
    \]

    In the second case \(\rho = -z = \frac{\sqrt{10} - 1}{2}\) and \(z = -\rho\):

    \[
    f = \left(\sqrt{10} - \rho\right)^2 + (1 + \rho)^2 = \left(\frac{\sqrt{10} + 1}{2}\right)^2 + \left(\frac{\sqrt{10} + 1}{2}\right)^2 = \frac{11 + 2\sqrt{10}}{2} \approx 8.662 .
    \]

    **Why the minimum exists.** By the triangle inequality, the distance from \(P(x, y, z)\) to \(Q(1, 3, 1)\) is at least \(\norm{\overrightarrow{OP}} - \norm{\overrightarrow{OQ}} = \sqrt{x^2 + y^2 + z^2} - \sqrt{11}\), which grows without bound as \(P\) moves far out on the cone. So, as in Exercise 74, the minimum over the cone exists (compare with a large closed bounded piece of the cone). It is at a Lagrange point or at the vertex. Comparing \(2.338\), \(8.662\) and \(11\), the minimum is at the first point.

    \[
    \boxed{\text{closest point } \left(\tfrac12 + \tfrac{\sqrt{10}}{20},\ \tfrac32 + \tfrac{3\sqrt{10}}{20},\ \tfrac{1 + \sqrt{10}}{2}\right) \approx (0.658, 1.974, 2.081),\quad \text{distance } \tfrac{\sqrt{10} - 1}{\sqrt2} \approx 1.529}
    \]

    **Check with geometry.** In the half-plane through the \(z\)-axis and \((1, 3, 1)\), with coordinates \((\rho, z)\), the cone is the line \(z = \rho\) and the point is \((\sqrt{10}, 1)\). The closest point of a line is the foot of the perpendicular: \(\left(\frac{\sqrt{10} + 1}{2}, \frac{\sqrt{10} + 1}{2}\right)\), at distance \(\frac{\norm{\sqrt{10} - 1}}{\sqrt2}\) \(\checkmark\).
    ![Exercise 81: the half-plane through the z-axis and (1, 3, 1), with distance rho from the axis across and z up. The cone is the line z = rho (red); the given point (sqrt 10, 1), its closest point on the cone (blue) and the perpendicular between them (dashed).](../figures/15-review-ex81.svg){ .figure }

### Exercise 82

**Task.** Let \(P_0(a, b, c)\) be fixed and \(d(x, y, z)\) the distance from \(P_0\) to \(P(x, y, z)\). (a) Find \(\nabla d\). (b) Show that \(\nabla d\) points from \(P_0\) to \(P\) and has length \(1\). (c) Describe the level surfaces of \(d\) and the direction of \(\nabla d\) relative to them. (d) Discuss \(\lim_{P \to P_0} \nabla d(x, y, z)\).

??? success "Solution"
    **(a)** \(d = \sqrt{(x - a)^2 + (y - b)^2 + (z - c)^2}\), differentiable for \(P \ne P_0\). Chain Rule:

    \[
    d_x = \frac{2(x - a)}{2\sqrt{(x - a)^2 + (y - b)^2 + (z - c)^2}} = \frac{x - a}{d}, \qquad d_y = \frac{y - b}{d}, \qquad d_z = \frac{z - c}{d} .
    \]

    \[
    \boxed{\nabla d = \frac{\ang{x - a, y - b, z - c}}{d} = \frac{\overrightarrow{P_0P}}{\norm{\overrightarrow{P_0P}}} \quad (P \ne P_0)}
    \]

    **(b)** \(\overrightarrow{P_0P} = \ang{x - a, y - b, z - c}\) points from \(P_0\) to \(P\), and \(\nabla d\) is this vector divided by the positive number \(d\), so it has the same direction. Its length:

    \[
    \norm{\nabla d} = \frac{\sqrt{(x - a)^2 + (y - b)^2 + (z - c)^2}}{d} = \frac{d}{d} = 1 .
    \]

    \[
    \boxed{\nabla d \text{ is the unit vector from } P_0 \text{ toward } P}
    \]

    (This makes sense: moving directly away from \(P_0\), the distance grows at exactly one unit per unit moved, and that is the fastest possible rate.)

    **(c)** The level surface \(d = k\) is the set of points at distance \(k\) from \(P_0\): for \(k > 0\) the sphere of radius \(k\) centered at \(P_0\) (for \(k = 0\) the single point \(P_0\)). The gradient is orthogonal to the level surface and points toward larger values of \(d\):

    \[
    \boxed{\text{level surfaces: spheres centered at } P_0;\ \nabla d \text{ is the outward unit normal of the sphere through } P}
    \]

    **(d)** The limit **does not exist**. \(\nabla d\) has length \(1\) everywhere, but its direction depends only on the direction from \(P_0\) to \(P\), however close \(P\) is. Approaching along the line \(P = P_0 + t\ang{1, 0, 0}\), \(t \to 0^+\), gives \(\nabla d = \ang{1, 0, 0}\) at every point; approaching along \(P = P_0 - t\ang{1, 0, 0}\) gives \(\ang{-1, 0, 0}\). Two different limits along two paths, so no limit. (\(d\) itself is continuous at \(P_0\) but not differentiable there: its graph has a cone-shaped point.)

    \[
    \boxed{\lim_{P \to P_0} \nabla d \text{ does not exist (different unit vectors along different lines)}}
    \]

### Exercise 83

**Task.** Use Lagrange multipliers to find the point on the paraboloid \(z = x^2 + y^2\) closest to \((5, 10, 3)\), and argue that it gives an absolute minimum of the distance.

??? success "Solution"
    **Function to minimize.** \(f = (x - 5)^2 + (y - 10)^2 + (z - 3)^2\) on \(g = x^2 + y^2 - z = 0\).

    **Hypotheses.** \(\nabla g = \ang{2x, 2y, -1} \ne \vb{0}\) everywhere (third component \(-1\)).

    **Lagrange equations.**

    \[
    2(x - 5) = 2\lambda x, \qquad 2(y - 10) = 2\lambda y, \qquad 2(z - 3) = -\lambda, \qquad z = x^2 + y^2 .
    \]

    From the first two: \(x(1 - \lambda) = 5\) and \(y(1 - \lambda) = 10\), so \(\lambda \ne 1\) and \(y = 2x\). From the third: \(\lambda = 6 - 2z\), so \(1 - \lambda = 2z - 5\) and

    \[
    x(2z - 5) = 5, \qquad z = x^2 + y^2 = x^2 + 4x^2 = 5x^2 .
    \]

    Substitute: \(x(10x^2 - 5) = 5 \iff 10x^3 - 5x - 5 = 0 \iff 2x^3 - x - 1 = 0\). \(x = 1\) is a root (\(2 - 1 - 1 = 0\)); dividing,

    \[
    2x^3 - x - 1 = (x - 1)(2x^2 + 2x + 1) .
    \]

    The quadratic \(2x^2 + 2x + 1\) has discriminant \(4 - 8 = -4 < 0\), so it has no real roots. Hence \(x = 1\), \(y = 2\), \(z = 5\).

    **Why it is the absolute minimum.** \(f \ge (x - 5)^2 + (y - 10)^2\), which grows without bound as \((x, y)\) moves away, and the paraboloid is the graph of a continuous function over the \(xy\)-plane. So (as in Exercise 74) \(f\) has an absolute minimum on the paraboloid, and since \(\nabla g\) is never \(\vb{0}\), it is at a Lagrange point. There is only one Lagrange point.

    \[
    \boxed{\text{closest point } (1, 2, 5),\quad \text{distance } \sqrt{16 + 64 + 4} = \sqrt{84} = 2\sqrt{21} \approx 9.17}
    \]

    **Check.** \(\nabla f(1, 2, 5) = \ang{-8, -16, 4}\) and \(\nabla g(1, 2, 5) = \ang{2, 4, -1}\): \(\nabla f = -4\nabla g\), so they are parallel (\(\lambda = -4\), and indeed \(6 - 2 \cdot 5 = -4\)) \(\checkmark\).
