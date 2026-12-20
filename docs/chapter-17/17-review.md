# Chapter 17 Review Exercises

## Key formulas

!!! abstract "Vector fields, gradient fields and radial fields"
    A **vector field** in \(\R^2\) is \(\vb{F}(x, y) = \ang{f(x, y), g(x, y)}\); in \(\R^3\) it is \(\vb{F}(x, y, z) = \ang{f, g, h}\). At each point it gives one vector, drawn with its tail at the point.

    *Gradient field:* for a function \(\varphi\) with first partial derivatives, \(\vb{F} = \nabla \varphi = \ang{\varphi_x, \varphi_y}\) (or \(\ang{\varphi_x, \varphi_y, \varphi_z}\)). The function \(\varphi\) is called a **potential function** of \(\vb{F}\). At every point where \(\nabla\varphi \neq \vb{0}\), the vector \(\nabla\varphi\) is orthogonal to the level curve (or level surface) of \(\varphi\) through that point and points in the direction in which \(\varphi\) increases.

    *Radial fields:* with \(\vb{r} = \ang{x, y}\) or \(\ang{x, y, z}\) and \(\norm{\vb{r}}\) its length, a field \(\vb{F} = \vb{r}/\norm{\vb{r}}^p\) points directly away from the origin and has length \(\norm{\vb{r}}^{1 - p}\). Two derivatives used again and again (Chain Rule, with \(\norm{\vb{r}}^2 = x^2 + y^2 + z^2\)):

    \[
    \frac{\partial}{\partial x}\norm{\vb{r}} = \frac{x}{\norm{\vb{r}}}, \qquad \frac{\partial}{\partial x}\norm{\vb{r}}^q = q\norm{\vb{r}}^{q - 1}\cdot\frac{x}{\norm{\vb{r}}} = q\, x \norm{\vb{r}}^{q - 2} \quad (\vb{r} \neq \vb{0}),
    \]

    and the same with \(y\) or \(z\) in place of \(x\). Hence \(\nabla \norm{\vb{r}}^q = q\norm{\vb{r}}^{q - 2}\,\vb{r}\).

    *Unit normal to a curve in the plane:* if \(C\) is traced counterclockwise with unit tangent \(\vb{T} = \ang{T_1, T_2}\), the outward unit normal is \(\vb{n} = \vb{T} \times \vb{k} = \ang{T_2, -T_1}\).

    *When to use:* Exercises 2–7, 28, 42.

!!! abstract "Line integrals"
    Let \(C\) be a smooth curve \(\vb{r}(t)\), \(a \le t \le b\), traced once, and let the integrand be continuous on \(C\).

    - **Scalar line integral** (does not depend on the direction of travel): \(\displaystyle \int_C f \dd s = \int_a^b f(\vb{r}(t))\,\norm{\vb{r}'(t)} \dd t\).
    - **Line integral of a vector field** (work, circulation): \(\displaystyle \int_C \vb{F} \cdot d\vb{r} = \int_a^b \vb{F}(\vb{r}(t)) \cdot \vb{r}'(t) \dd t = \int_C f \dd x + g \dd y + h \dd z\). Reversing the direction changes the sign.
    - **Circulation and flux in the plane** for \(\vb{F} = \ang{f, g}\) and \(C\) closed, counterclockwise, \(\vb{r}(t) = \ang{x(t), y(t)}\):

    \[
    \begin{gathered}
    \text{circulation} = \oint_C f \dd x + g \dd y = \int_a^b \bigl(f\,x' + g\,y'\bigr) \dd t, \\
    \text{outward flux} = \oint_C f \dd y - g \dd x = \int_a^b \bigl(f\,y' - g\,x'\bigr) \dd t .
    \end{gathered}
    \]

    - **Segments:** the segment from \(P\) to \(Q\) is \(\vb{r}(t) = \overrightarrow{OP} + t\,\overrightarrow{PQ}\), \(0 \le t \le 1\), with \(\norm{\vb{r}'} = \norm{\overrightarrow{PQ}}\). A path made of several pieces is done one piece at a time and the results are added.

    The value of a line integral does not depend on the parameterization chosen, as long as the curve is traced once in the same direction (Exercise 11 shows this on an example).

    *When to use:* Exercises 7–19, 24–27 (part (a)), 35, 68(b).

!!! note "Conservative fields and the Fundamental Theorem for line integrals"
    *Test (Theorem 17.3).* Let the components of \(\vb{F}\) have continuous first partial derivatives on an open, connected and simply connected region \(D\).

    - In \(\R^2\), \(\vb{F} = \ang{f, g}\) is conservative on \(D\) if and only if \(f_y = g_x\) on \(D\).
    - In \(\R^3\), \(\vb{F} = \ang{f, g, h}\) is conservative on \(D\) if and only if \(f_y = g_x\), \(f_z = h_x\), \(g_z = h_y\) on \(D\), that is, \(\nabla \times \vb{F} = \vb{0}\).

    *Finding a potential:* (1) integrate \(f\) with respect to \(x\), adding a "constant" \(c(y)\) or \(c(y, z)\); (2) differentiate the result with respect to \(y\) and compare with \(g\) to find \(c\); (3) in \(\R^3\) repeat with \(z\) and \(h\). Always check by computing \(\nabla\varphi\).

    *Fundamental Theorem for line integrals (Theorem 17.5).* If \(\vb{F} = \nabla\varphi\) with \(\varphi\) continuously differentiable on an open connected region containing the piecewise smooth curve \(C\) from \(A\) to \(B\), then

    \[
    \int_C \vb{F} \cdot d\vb{r} = \varphi(B) - \varphi(A) .
    \]

    *Consequences:* the integral of a conservative field is independent of the path, and \(\oint_C \vb{F} \cdot d\vb{r} = 0\) on every closed piecewise smooth curve in the region.

    *When to use:* Exercises 12, 14, 20–28, 29, 35, 41, 61.

!!! note "Green's Theorem"
    *Hypotheses.* \(C\) is a simple closed piecewise smooth curve, traced counterclockwise, enclosing a connected and simply connected region \(R\) in the plane; \(f\) and \(g\) have continuous first partial derivatives on an open region containing \(R\).

    *Circulation form:*

    \[
    \oint_C f \dd x + g \dd y = \iint_R \bigl(g_x - f_y\bigr) \dd A .
    \]

    *Flux form:*

    \[
    \oint_C f \dd y - g \dd x = \iint_R \bigl(f_x + g_y\bigr) \dd A .
    \]

    \(g_x - f_y\) is the two-dimensional curl and \(f_x + g_y\) the two-dimensional divergence. For a **clockwise** curve both line integrals change sign. For a region with a hole (an annulus), the boundary is the outer curve counterclockwise together with the inner curve clockwise.

    *Area:* with \(f = -y/2\), \(g = x/2\) the curl is \(1\), so

    \[
    \text{area of } R = \frac12 \oint_C x \dd y - y \dd x .
    \]

    *When to use:* Exercises 15–18 (checks), 29–36.

!!! abstract "Divergence and curl"
    For \(\vb{F} = \ang{f, g, h}\) with first partial derivatives:

    \[
    \nabla \cdot \vb{F} = f_x + g_y + h_z, \qquad \nabla \times \vb{F} = \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ \partial_x & \partial_y & \partial_z \\ f & g & h \end{vmatrix} = \ang{h_y - g_z,\ f_z - h_x,\ g_x - f_y} .
    \]

    - \(\vb{F}\) is **source free** when \(\nabla \cdot \vb{F} = 0\), and **irrotational** when \(\nabla \times \vb{F} = \vb{0}\).
    - **Identities** (for functions with continuous second partial derivatives): \(\nabla \times (\nabla\varphi) = \vb{0}\) and \(\nabla \cdot (\nabla \times \vb{F}) = 0\).
    - **Radial fields:** \(\nabla \cdot \dfrac{\vb{r}}{\norm{\vb{r}}^p} = \dfrac{3 - p}{\norm{\vb{r}}^p}\) in \(\R^3\) (for \(\vb{r} \neq \vb{0}\)), and \(\nabla \times \dfrac{\vb{r}}{\norm{\vb{r}}^p} = \vb{0}\).
    - **Spin:** for a unit vector \(\vb{n}\), the scalar component \((\nabla \times \vb{F}) \cdot \vb{n}\) measures the rotation of the field about an axis along \(\vb{n}\). It is largest when \(\vb{n}\) points in the direction of \(\nabla \times \vb{F}\), and then it equals \(\norm{\nabla \times \vb{F}}\). A paddle wheel with axis \(\vb{n}\) in a velocity field \(\vb{F}\) turns with angular speed \(\frac12\norm{(\nabla \times \vb{F}) \cdot \vb{n}}\), counterclockwise as seen from the tip of \(\vb{n}\) when \((\nabla \times \vb{F}) \cdot \vb{n} > 0\).

    *When to use:* Exercises 1, 37–44, 57–61, 62–67.

!!! abstract "Surface integrals and surface area"
    For a smooth surface \(S\) given by \(\vb{r}(u, v)\), \((u, v)\) in a region \(R\), with \(\vb{t}_u = \vb{r}_u\) and \(\vb{t}_v = \vb{r}_v\) and \(\vb{t}_u \times \vb{t}_v \neq \vb{0}\) (except perhaps on the edge of \(R\)):

    \[
    \iint_S f \dd S = \iint_R f(\vb{r}(u, v))\,\norm{\vb{t}_u \times \vb{t}_v} \dd A, \qquad \text{area of } S = \iint_R \norm{\vb{t}_u \times \vb{t}_v} \dd A .
    \]

    *Explicit surface* \(z = s(x, y)\) over a region \(R\) in the \(xy\)-plane:

    \[
    \iint_S f \dd S = \iint_R f(x, y, s(x, y))\sqrt{s_x^2 + s_y^2 + 1} \dd A .
    \]

    *Standard descriptions:*

    - sphere of radius \(a\): \(\vb{r}(u, v) = \ang{a\sin u\cos v, a\sin u\sin v, a\cos u}\), \(\norm{\vb{t}_u \times \vb{t}_v} = a^2\sin u\), outward normal \(\vb{n} = \vb{r}/a\);
    - cylinder \(x^2 + y^2 = a^2\): outward normal \(\vb{n} = \ang{x, y, 0}/a\); cylinder \(y^2 + z^2 = a^2\): \(\vb{n} = \ang{0, y, z}/a\);
    - cone \(z = \sqrt{x^2 + y^2}\): \(\sqrt{s_x^2 + s_y^2 + 1} = \sqrt2\).

    *Flux:* for an oriented surface with unit normal \(\vb{n}\), the flux is \(\iint_S \vb{F} \cdot \vb{n} \dd S = \iint_R \vb{F} \cdot (\vb{t}_u \times \vb{t}_v) \dd A\) when \(\vb{t}_u \times \vb{t}_v\) points in the chosen direction (otherwise change the sign). For \(z = s(x, y)\) with the upward normal, \(\vb{n} \dd S = \ang{-s_x, -s_y, 1} \dd A\).

    *Shortcut:* if \(f\) (or \(\vb{F} \cdot \vb{n}\)) is constant on \(S\), the integral is that constant times the area of \(S\).

    *When to use:* Exercises 45–56, 59, 60, 68(c).

!!! note "Stokes' Theorem"
    *Hypotheses.* \(S\) is a smooth (or piecewise smooth) oriented surface with unit normal \(\vb{n}\), bounded by a simple closed piecewise smooth curve \(C\) whose direction matches \(\vb{n}\) by the right-hand rule (walking along \(C\) with your head in the direction of \(\vb{n}\), the surface is on your left). The components of \(\vb{F}\) have continuous first partial derivatives on an open region containing \(S\).

    *Conclusion.*

    \[
    \oint_C \vb{F} \cdot d\vb{r} = \iint_S (\nabla \times \vb{F}) \cdot \vb{n} \dd S .
    \]

    *Orientation in practice:* "counterclockwise as seen from above" matches the upward normal. For a curve \(\vb{r}(t)\) around the origin in a plane through the origin, the matching normal points along \(\vb{r} \times \vb{r}'\).

    *How to use it:* the surface integral depends only on the boundary curve, so it may be replaced by the line integral, or by the surface integral over any other surface with the same boundary (a flat disk, for example).

    *When to use:* Exercises 57–61, 68.

!!! note "Divergence Theorem"
    *Hypotheses.* \(D\) is a solid region enclosed by a closed piecewise smooth surface \(S\) with **outward** unit normal \(\vb{n}\); the components of \(\vb{F}\) have continuous first partial derivatives on an open region containing \(D\).

    *Conclusion.*

    \[
    \iint_S \vb{F} \cdot \vb{n} \dd S = \iiint_D \nabla \cdot \vb{F} \dd V .
    \]

    *Hollow regions:* if \(D\) lies between an inner closed surface \(S_1\) and an outer one \(S_2\), the boundary of \(D\) is both surfaces, with the normal pointing out of \(D\) (on \(S_1\) this is toward the hole). The theorem still holds for \(D\).

    *When to use:* Exercises 1(e), 55 (check), 62–67.

!!! abstract "Integrals used again and again"
    *Trigonometric integrals:* over a full period \([0, 2\pi]\),

    \[
    \int_0^{2\pi} \cos t \dd t = \int_0^{2\pi} \sin t \dd t = \int_0^{2\pi} \sin t\cos t \dd t = 0, \qquad \int_0^{2\pi} \cos^2 t \dd t = \int_0^{2\pi} \sin^2 t \dd t = \pi ,
    \]

    from \(\sin t\cos t = \frac12\sin 2t\), \(\cos^2 t = \frac12(1 + \cos 2t)\), \(\sin^2 t = \frac12(1 - \cos 2t)\). Over half a period: \(\int_0^{\pi} \sin^2 t \dd t = \int_0^{\pi} \cos^2 t \dd t = \frac{\pi}{2}\) and \(\int_0^{\pi/2} \sin^2 t \dd t = \frac{\pi}{4}\).

    *Spherical coordinates:* \(dV = \rho^2\sin\varphi \dd\rho \dd\varphi \dd\theta\); \(\int_0^{\pi}\sin\varphi \dd\varphi = 2\), \(\int_0^{\pi/2}\sin^3\varphi \dd\varphi = \int_0^{\pi/2}(1 - \cos^2\varphi)\sin\varphi \dd\varphi = \int_0^1 (1 - w^2) \dd w = \frac23\) (with \(w = \cos\varphi\)).

    *Polar coordinates:* \(dA = r \dd r \dd\theta\).

    *Symmetry:* if a region is symmetric under \(x \to -x\) (a disk, ball or square centered at the origin), the integral of an odd function of \(x\) such as \(x\), \(x^3\) or \(xy^2\) over it is \(0\); the same for \(y\) and \(z\).

    *Areas and volumes:* disk \(\pi a^2\); ellipse with semi-axes \(a\), \(b\): \(\pi ab\); sphere \(4\pi a^2\); ball \(\frac43\pi a^3\); lateral surface of a cylinder \(2\pi a h\).

    *When to use:* throughout.

## Solutions

### Exercise 1

**Task.** True or false (give a reason or a counterexample): (a) \(\vb{F} = \ang{-y, x}\) has zero curl and zero divergence; (b) \(\nabla \times \nabla\varphi = \vb{0}\); (c) two vector fields with the same curl differ by a constant vector field; (d) two vector fields with the same divergence differ by a constant vector field; (e) if \(\vb{F} = \ang{x, y, z}\) and the closed surface \(S\) encloses a region \(D\), then \(\iint_S \vb{F} \cdot \vb{n} \dd S\) is three times the volume of \(D\).

??? success "Solution"
    **(a) False.** For a field \(\ang{f, g}\) in the plane, the curl is \(g_x - f_y\) and the divergence is \(f_x + g_y\). Here \(f = -y\), \(g = x\):

    \[
    g_x - f_y = 1 - (-1) = 2, \qquad f_x + g_y = 0 + 0 = 0 .
    \]

    The divergence is zero but the curl is \(2 \neq 0\): the field rotates counterclockwise about the origin.

    \[
    \boxed{\text{(a) False: } \operatorname{curl}\vb{F} = 2,\ \operatorname{div}\vb{F} = 0}
    \]

    **(b) True.** Let \(\varphi\) have continuous second partial derivatives. Then \(\nabla\varphi = \ang{\varphi_x, \varphi_y, \varphi_z}\), so with \(f = \varphi_x\), \(g = \varphi_y\), \(h = \varphi_z\):

    \[
    \nabla \times \nabla\varphi = \ang{h_y - g_z,\ f_z - h_x,\ g_x - f_y} = \ang{\varphi_{zy} - \varphi_{yz},\ \varphi_{xz} - \varphi_{zx},\ \varphi_{yx} - \varphi_{xy}} .
    \]

    The mixed partial derivatives are continuous, so by Clairaut's Theorem \(\varphi_{zy} = \varphi_{yz}\), \(\varphi_{xz} = \varphi_{zx}\), \(\varphi_{yx} = \varphi_{xy}\). Every component is \(0\).

    \[
    \boxed{\text{(b) True (for } \varphi \text{ with continuous second partial derivatives)}}
    \]

    **(c) False.** Counterexample: \(\vb{F} = \ang{x, 0, 0}\) and \(\vb{G} = \ang{0, 0, 0}\). For \(\vb{F}\), \(f = x\), \(g = h = 0\):

    \[
    \nabla \times \vb{F} = \ang{0 - 0,\ 0 - 0,\ 0 - 0} = \vb{0} = \nabla \times \vb{G},
    \]

    since \(f = x\) does not depend on \(y\) or \(z\). But \(\vb{F} - \vb{G} = \ang{x, 0, 0}\) is not constant. (What is true: if \(\nabla \times (\vb{F} - \vb{G}) = \vb{0}\) on \(\R^3\), then \(\vb{F} - \vb{G}\) is a gradient field, which need not be constant.)

    \[
    \boxed{\text{(c) False: } \ang{x, 0, 0} \text{ and } \vb{0} \text{ have the same curl}}
    \]

    **(d) False.** Counterexample: \(\vb{F} = \ang{y, 0, 0}\) and \(\vb{G} = \ang{0, 0, 0}\). Then \(\nabla \cdot \vb{F} = \frac{\partial y}{\partial x} + 0 + 0 = 0 = \nabla \cdot \vb{G}\), but \(\vb{F} - \vb{G} = \ang{y, 0, 0}\) is not constant.

    \[
    \boxed{\text{(d) False: } \ang{y, 0, 0} \text{ and } \vb{0} \text{ have the same divergence}}
    \]

    **(e) True.** The components of \(\vb{F} = \ang{x, y, z}\) have continuous partial derivatives everywhere, so the Divergence Theorem applies to any region \(D\) enclosed by a closed piecewise smooth surface \(S\) with outward normal. The divergence is

    \[
    \nabla \cdot \vb{F} = \frac{\partial x}{\partial x} + \frac{\partial y}{\partial y} + \frac{\partial z}{\partial z} = 1 + 1 + 1 = 3 ,
    \]

    so

    \[
    \iint_S \vb{F} \cdot \vb{n} \dd S = \iiint_D 3 \dd V = 3 \iiint_D 1 \dd V = 3 \cdot \text{volume of } D .
    \]

    \[
    \boxed{\text{(e) True (outward normal, } S \text{ closed and piecewise smooth)}}
    \]

### Exercise 2

**Task.** Match the fields (a) \(\ang{x, y}\), (b) \(\ang{-2y, 2x}\), (c) \(\vb{r}/\norm{\vb{r}}\), (d) \(\ang{y - x, x}\), (e) \(\ang{e^{-y}, e^{-x}}\), (f) \(\ang{\sin \pi x, \sin \pi y}\) (with \(\vb{r} = \ang{x, y}\)) with the book's six plots. In words: plot A is a pattern that repeats every 2 units in both directions, with arrows gathering toward some grid points and spreading from others; plot B shows only the first quadrant, with arrows pointing up and to the right, nearly horizontal near the \(x\)-axis far from the origin and nearly vertical near the \(y\)-axis; plot C has arrows pointing right in the upper half near the \(y\)-axis, left in the lower half, and up and to the left near the positive \(x\)-axis; plot D has arrows pointing away from the origin that get longer farther out; plot E has arrows circling counterclockwise about the origin, longer farther out; plot F has arrows pointing away from the origin, all of the same length.

??? success "Solution"
    For each field we look at three features: the direction of the arrows, how their length changes, and any special pattern. Each feature is computed from the formula.

    **(a) \(\vb{F} = \ang{x, y} = \vb{r}\).** At each point the arrow points from the origin through the point (away from the origin), and its length is \(\norm{\vb{r}} = \sqrt{x^2 + y^2}\), which grows with the distance. Radial and growing: plot **D**.

    **(b) \(\vb{F} = \ang{-2y, 2x}\).** The dot product with \(\vb{r}\) is \(\vb{F} \cdot \vb{r} = -2xy + 2xy = 0\), so the arrows are perpendicular to \(\vb{r}\): they go around the origin. At \((1, 0)\) the arrow is \(\ang{0, 2}\) (up), so the rotation is counterclockwise. The length is \(2\sqrt{x^2 + y^2}\), growing outward. Plot **E**.

    **(c) \(\vb{F} = \vb{r}/\norm{\vb{r}}\).** The arrows point away from the origin and have length \(\norm{\vb{r}}/\norm{\vb{r}} = 1\) everywhere (the field is not defined at the origin). Radial with constant length: plot **F**.

    **(d) \(\vb{F} = \ang{y - x, x}\).** Sample points: at \((0, 2)\), \(\vb{F} = \ang{2, 0}\) (right); at \((0, -2)\), \(\vb{F} = \ang{-2, 0}\) (left); at \((2, 0)\), \(\vb{F} = \ang{-2, 2}\) (up and to the left). This matches plot **C**.

    **(e) \(\vb{F} = \ang{e^{-y}, e^{-x}}\).** Both components are positive everywhere, so every arrow points up and to the right. At \((5, 0)\), \(\vb{F} = \ang{1, e^{-5}} \approx \ang{1, 0.007}\) (almost horizontal); at \((0, 4)\), \(\vb{F} = \ang{e^{-4}, 1} \approx \ang{0.018, 1}\) (almost vertical); far from both axes both components are small, so the arrows are short. Plot **B**.

    **(f) \(\vb{F} = \ang{\sin \pi x, \sin \pi y}\).** Each component has period \(2\) (\(\sin \pi(x + 2) = \sin(\pi x + 2\pi) = \sin \pi x\)), so the picture repeats every 2 units in both directions. The first component is \(0\) on the lines \(x = \) integer; just left of \(x = 1\) it is positive and just right of \(x = 1\) negative, so the arrows gather toward \(x = 1\) (and spread away from \(x = 0\)). Periodic pattern: plot **A**.

    \[
    \boxed{\text{(a) D,\quad (b) E,\quad (c) F,\quad (d) C,\quad (e) B,\quad (f) A}}
    \]

    ![My own drawings of the six fields (a)-(f) of Exercise 2 (blue arrows, each panel at its own scale), for comparison with the book's plots A-F.](../figures/17-review-ex02.svg){ .figure }

### Exercise 3

**Task.** For \(\varphi(x, y) = x^2 + 4y^2\), \(\norm{x} \le 5\), \(\norm{y} \le 5\), find \(\vb{F} = \nabla\varphi\) and sketch a few level curves of \(\varphi\) with a few vectors of \(\vb{F}\) on them.

??? success "Solution"
    **Gradient.** The partial derivatives are \(\varphi_x = 2x\) (holding \(y\) constant) and \(\varphi_y = 8y\) (holding \(x\) constant), so

    \[
    \boxed{\vb{F} = \nabla\varphi = \ang{2x, 8y}}
    \]

    **Level curves.** \(\varphi = c\) means \(x^2 + 4y^2 = c\). For \(c > 0\), dividing by \(c\) gives

    \[
    \frac{x^2}{c} + \frac{y^2}{c/4} = 1 ,
    \]

    an ellipse centered at the origin with semi-axes \(\sqrt c\) (along the \(x\)-axis) and \(\sqrt c/2\) (along the \(y\)-axis). For \(c = 0\) the level set is the single point \((0, 0)\). The figure shows \(c = 4, 16, 36\) (semi-axes \(2\) and \(1\), \(4\) and \(2\), \(6\) and \(3\)), cut off by the square \(\norm{x} \le 5\), \(\norm{y} \le 5\).

    **Vectors on the level curves.** For example on \(x^2 + 4y^2 = 16\): at \((4, 0)\), \(\vb{F} = \ang{8, 0}\); at \((0, 2)\), \(\vb{F} = \ang{0, 16}\); at \((2\sqrt2, \sqrt2)\), \(\vb{F} = \ang{4\sqrt2, 8\sqrt2}\). Each vector is orthogonal to the ellipse and points outward, toward larger values of \(\varphi\). Check of orthogonality at \((2\sqrt2, \sqrt2)\): the ellipse \(x = 4\cos t\), \(y = 2\sin t\) passes there at \(t = \pi/4\) with tangent \(\ang{-4\sin t, 2\cos t} = \ang{-2\sqrt2, \sqrt2}\), and \(\ang{4\sqrt2, 8\sqrt2} \cdot \ang{-2\sqrt2, \sqrt2} = -16 + 16 = 0\) \(\checkmark\).

    ![Level curves x^2 + 4y^2 = 4, 16, 36 of phi (red, cut off at the square |x| <= 5, |y| <= 5) and vectors of F = (2x, 8y) on them (blue, drawn at 0.08 times their length).](../figures/17-review-ex03.svg){ .figure }

### Exercise 4

**Task.** For \(\varphi(x, y) = (x^2 - y^2)/2\), \(\norm{x} \le 2\), \(\norm{y} \le 2\), find \(\vb{F} = \nabla\varphi\) and sketch a few level curves of \(\varphi\) with a few vectors of \(\vb{F}\) on them.

??? success "Solution"
    **Gradient.** \(\varphi_x = \frac{2x}{2} = x\) and \(\varphi_y = \frac{-2y}{2} = -y\), so

    \[
    \boxed{\vb{F} = \nabla\varphi = \ang{x, -y}}
    \]

    **Level curves.** \(\varphi = c\) means \(x^2 - y^2 = 2c\).

    - \(c > 0\): hyperbolas opening left and right, with vertices \((\pm\sqrt{2c}, 0)\).
    - \(c < 0\): hyperbolas opening up and down, \(y^2 - x^2 = -2c\), with vertices \((0, \pm\sqrt{-2c})\).
    - \(c = 0\): \(x^2 = y^2\), the two lines \(y = x\) and \(y = -x\).

    The figure shows \(c = \pm\frac12\) (vertices at distance \(1\)), \(c = \pm 1\) (vertices at distance \(\sqrt2\)) and \(c = 0\).

    **Vectors on the level curves.** On \(x^2 - y^2 = 1\) (\(c = \frac12\)): at \((1, 0)\), \(\vb{F} = \ang{1, 0}\); at \((\sqrt2, 1)\), \(\vb{F} = \ang{\sqrt2, -1}\). On the line \(y = x\): at \((1, 1)\), \(\vb{F} = \ang{1, -1}\), perpendicular to the line's direction \(\ang{1, 1}\) since \(\ang{1, -1} \cdot \ang{1, 1} = 0\) \(\checkmark\). At \((\sqrt2, 1)\) the hyperbola \(x^2 - y^2 = 1\) has tangent direction \(\ang{y, x} = \ang{1, \sqrt2}\) (differentiate: \(2x\,x' - 2y\,y' = 0\)), and \(\ang{\sqrt2, -1} \cdot \ang{1, \sqrt2} = \sqrt2 - \sqrt2 = 0\) \(\checkmark\). The vectors point toward larger \(\varphi\): away from the \(y\)-axis horizontally and toward the \(x\)-axis vertically.

    ![Level curves x^2 - y^2 = 2c of phi for c = -1, -1/2, 0, 1/2, 1 (red) in the square |x| <= 2, |y| <= 2, and vectors of F = (x, -y) on them (blue, drawn at 0.3 times their length).](../figures/17-review-ex04.svg){ .figure }

### Exercise 5

**Task.** Find \(\vb{F} = \nabla\varphi\) for \(\varphi(x, y, z) = 1/\norm{\vb{r}}\), where \(\vb{r} = \ang{x, y, z}\).

??? success "Solution"
    **Write \(\varphi\) as a power.** \(\varphi = (x^2 + y^2 + z^2)^{-1/2}\), defined for \((x, y, z) \neq (0, 0, 0)\).

    **Partial derivatives (Chain Rule).** Holding \(y\) and \(z\) constant,

    \[
    \varphi_x = -\frac12 (x^2 + y^2 + z^2)^{-3/2} \cdot 2x = -\frac{x}{(x^2 + y^2 + z^2)^{3/2}} .
    \]

    In the same way (the formula is symmetric in \(x\), \(y\), \(z\)), \(\varphi_y = -\dfrac{y}{(x^2 + y^2 + z^2)^{3/2}}\) and \(\varphi_z = -\dfrac{z}{(x^2 + y^2 + z^2)^{3/2}}\).

    **Gradient.**

    \[
    \boxed{\vb{F} = \nabla\frac{1}{\norm{\vb{r}}} = -\frac{\ang{x, y, z}}{(x^2 + y^2 + z^2)^{3/2}} = -\frac{\vb{r}}{\norm{\vb{r}}^3}, \quad \vb{r} \neq \vb{0}}
    \]

    This is the inverse square field pointing toward the origin (length \(1/\norm{\vb{r}}^2\)). It agrees with the rule \(\nabla\norm{\vb{r}}^q = q\norm{\vb{r}}^{q - 2}\vb{r}\) for \(q = -1\).

### Exercise 6

**Task.** Find \(\vb{F} = \nabla\varphi\) for \(\varphi(x, y, z) = \frac12 e^{-x^2 - y^2 - z^2}\).

??? success "Solution"
    **Partial derivatives (Chain Rule).** The outer function is \(\frac12 e^{w}\) with \(w = -x^2 - y^2 - z^2\), and \(w_x = -2x\), \(w_y = -2y\), \(w_z = -2z\). So

    \[
    \begin{aligned}
    \varphi_x &= \frac12 e^{w} \cdot (-2x) = -x e^{-x^2 - y^2 - z^2}, \\
    \varphi_y &= \frac12 e^{w} \cdot (-2y) = -y e^{-x^2 - y^2 - z^2}, \\
    \varphi_z &= \frac12 e^{w} \cdot (-2z) = -z e^{-x^2 - y^2 - z^2} .
    \end{aligned}
    \]

    **Gradient.**

    \[
    \boxed{\vb{F} = \nabla\varphi = -e^{-x^2 - y^2 - z^2}\ang{x, y, z} = -e^{-\norm{\vb{r}}^2}\,\vb{r}}
    \]

    The field points toward the origin everywhere (except at the origin, where it is \(\vb{0}\)), since \(\varphi\) is largest there.

### Exercise 7

**Task.** \(C\) is the circle of radius 2 centered at the origin, counterclockwise. Find the unit outward normal vector at any point \((x, y)\) of \(C\).

??? success "Solution"
    **Parameterize.** \(\vb{r}(t) = \ang{2\cos t, 2\sin t}\), \(0 \le t \le 2\pi\), runs counterclockwise. Its derivative is \(\vb{r}'(t) = \ang{-2\sin t, 2\cos t}\) with length \(\sqrt{4\sin^2 t + 4\cos^2 t} = 2\).

    **Unit tangent.** \(\vb{T} = \vb{r}'/\norm{\vb{r}'} = \ang{-\sin t, \cos t}\).

    **Outward normal.** For a counterclockwise curve, \(\vb{n} = \vb{T} \times \vb{k} = \ang{T_2, -T_1}\):

    \[
    \vb{n} = \ang{\cos t, \sin t} .
    \]

    **Write it in \(x\) and \(y\).** On \(C\), \(x = 2\cos t\) and \(y = 2\sin t\), so \(\cos t = x/2\) and \(\sin t = y/2\):

    \[
    \boxed{\vb{n} = \ang{\frac{x}{2}, \frac{y}{2}}}
    \]

    **Check.** \(\norm{\vb{n}} = \frac12\sqrt{x^2 + y^2} = \frac12 \cdot 2 = 1\), \(\vb{n} \cdot \vb{T} = -\cos t\sin t + \sin t\cos t = 0\), and \(\vb{n}\) has the direction of the position vector, which points out of the disk \(\checkmark\).

### Exercise 8

**Task.** Evaluate \(\int_C (x^2 - 2xy + y^2) \dd s\), where \(C\) is the upper half of the circle \(\vb{r}(t) = \ang{5\cos t, 5\sin t}\), \(0 \le t \le \pi\).

??? success "Solution"
    **Curve.** \(\vb{r}(0) = (5, 0)\) and \(\vb{r}(\pi) = (-5, 0)\); for \(0 < t < \pi\), \(y = 5\sin t > 0\), so this is the upper half of the circle of radius 5. \(\vb{r}'(t) = \ang{-5\sin t, 5\cos t}\) is continuous and never \(\vb{0}\), so \(C\) is smooth. The integrand is a polynomial, continuous on \(C\).

    **Speed.** \(\norm{\vb{r}'(t)} = \sqrt{25\sin^2 t + 25\cos^2 t} = 5\).

    **Substitute.** With \(x = 5\cos t\), \(y = 5\sin t\):

    \[
    x^2 + y^2 = 25(\cos^2 t + \sin^2 t) = 25, \qquad -2xy = -2 \cdot 25\cos t\sin t = -50\sin t\cos t ,
    \]

    so \(x^2 - 2xy + y^2 = 25 - 50\sin t\cos t\).

    **Integrate.**

    \[
    \int_C (x^2 - 2xy + y^2) \dd s = \int_0^{\pi} (25 - 50\sin t\cos t) \cdot 5 \dd t = 125\int_0^{\pi} \dd t - 250\int_0^{\pi} \sin t\cos t \dd t .
    \]

    For the second integral substitute \(w = \sin t\), \(dw = \cos t \dd t\); \(t = 0 \Rightarrow w = 0\), \(t = \pi \Rightarrow w = 0\):

    \[
    \int_0^{\pi} \sin t\cos t \dd t = \int_0^0 w \dd w = 0 .
    \]

    So

    \[
    \boxed{\int_C (x^2 - 2xy + y^2) \dd s = 125\pi \approx 392.70}
    \]

### Exercise 9

**Task.** Evaluate \(\int_C y e^{-xz} \dd s\), where \(C\) is the path \(\vb{r}(t) = \ang{2t, 3t, -6t}\), \(0 \le t \le 2\).

??? success "Solution"
    **Curve.** \(C\) is the segment from \(\vb{r}(0) = (0, 0, 0)\) to \(\vb{r}(2) = (4, 6, -12)\), with constant derivative \(\vb{r}'(t) = \ang{2, 3, -6} \neq \vb{0}\) (smooth). The integrand is continuous everywhere.

    **Speed.** \(\norm{\vb{r}'(t)} = \sqrt{4 + 9 + 36} = \sqrt{49} = 7\).

    **Substitute.** \(y = 3t\) and \(xz = (2t)(-6t) = -12t^2\), so \(-xz = 12t^2\) and

    \[
    y e^{-xz} = 3t\,e^{12t^2} .
    \]

    **Integrate.**

    \[
    \int_C y e^{-xz} \dd s = \int_0^2 3t\,e^{12t^2} \cdot 7 \dd t = 21\int_0^2 t\,e^{12t^2} \dd t .
    \]

    Substitute \(w = 12t^2\), \(dw = 24t \dd t\), so \(t \dd t = \frac{1}{24} dw\); \(t = 0 \Rightarrow w = 0\), \(t = 2 \Rightarrow w = 48\):

    \[
    21\int_0^{48} e^{w}\,\frac{dw}{24} = \frac{21}{24}\bigl[e^{w}\bigr]_0^{48} = \frac78\bigl(e^{48} - 1\bigr) .
    \]

    \[
    \boxed{\int_C y e^{-xz} \dd s = \frac78\bigl(e^{48} - 1\bigr) \approx 6.13 \times 10^{20}}
    \]

### Exercise 10

**Task.** Evaluate \(\int_C (xz - y^2) \dd s\), where \(C\) is the line segment from \((0, 1, 2)\) to \((-3, 7, -1)\).

??? success "Solution"
    **Curve.** With \(P = (0, 1, 2)\) and \(\overrightarrow{PQ} = \ang{-3 - 0, 7 - 1, -1 - 2} = \ang{-3, 6, -3}\):

    \[
    \vb{r}(t) = \ang{-3t,\ 1 + 6t,\ 2 - 3t}, \quad 0 \le t \le 1 .
    \]

    Check: \(\vb{r}(0) = (0, 1, 2)\) and \(\vb{r}(1) = (-3, 7, -1)\) \(\checkmark\).

    **Speed.** \(\norm{\vb{r}'(t)} = \norm{\ang{-3, 6, -3}} = \sqrt{9 + 36 + 9} = \sqrt{54} = 3\sqrt6\).

    **Substitute.**

    \[
    xz = (-3t)(2 - 3t) = -6t + 9t^2, \qquad y^2 = (1 + 6t)^2 = 1 + 12t + 36t^2 ,
    \]

    \[
    xz - y^2 = -6t + 9t^2 - 1 - 12t - 36t^2 = -27t^2 - 18t - 1 .
    \]

    **Integrate.**

    \[
    \int_C (xz - y^2) \dd s = 3\sqrt6\int_0^1 (-27t^2 - 18t - 1) \dd t = 3\sqrt6\Bigl[-9t^3 - 9t^2 - t\Bigr]_0^1 = 3\sqrt6\,(-9 - 9 - 1) = -57\sqrt6 .
    \]

    \[
    \boxed{\int_C (xz - y^2) \dd s = -57\sqrt6 \approx -139.62}
    \]

### Exercise 11

**Task.** Verify that \(\oint_C (x - 2y + 3z) \dd s\) has the same value for \(\vb{r}(t) = \ang{2\cos t, 2\sin t, 0}\), \(0 \le t \le 2\pi\), and for \(\vb{r}(t) = \ang{2\cos t^2, 2\sin t^2, 0}\), \(0 \le t \le \sqrt{2\pi}\).

??? success "Solution"
    Both describe the circle of radius 2 in the \(xy\)-plane, traced once: in the second, \(t^2\) runs from \(0\) to \(2\pi\) as \(t\) runs from \(0\) to \(\sqrt{2\pi}\), and \(t^2\) is increasing for \(t \ge 0\). On the circle \(z = 0\), so the integrand is \(x - 2y\).

    **First parameterization.** \(\vb{r}'(t) = \ang{-2\sin t, 2\cos t, 0}\), \(\norm{\vb{r}'(t)} = 2\). With \(x = 2\cos t\), \(y = 2\sin t\):

    \[
    \oint_C (x - 2y + 3z) \dd s = \int_0^{2\pi} (2\cos t - 4\sin t) \cdot 2 \dd t = 4\bigl[\sin t\bigr]_0^{2\pi} + 8\bigl[\cos t\bigr]_0^{2\pi} = 0 + 0 = 0 .
    \]

    **Second parameterization.** By the Chain Rule,

    \[
    \vb{r}'(t) = \ang{-2\sin(t^2) \cdot 2t,\ 2\cos(t^2) \cdot 2t,\ 0} = \ang{-4t\sin t^2,\ 4t\cos t^2,\ 0} ,
    \]

    \[
    \norm{\vb{r}'(t)} = \sqrt{16t^2(\sin^2 t^2 + \cos^2 t^2)} = 4\norm{t} = 4t \quad (t \ge 0) .
    \]

    So

    \[
    \oint_C (x - 2y + 3z) \dd s = \int_0^{\sqrt{2\pi}} \bigl(2\cos t^2 - 4\sin t^2\bigr) \cdot 4t \dd t .
    \]

    Substitute \(w = t^2\), \(dw = 2t \dd t\), so \(4t \dd t = 2 \dd w\); \(t = 0 \Rightarrow w = 0\), \(t = \sqrt{2\pi} \Rightarrow w = 2\pi\):

    \[
    \int_0^{2\pi} (2\cos w - 4\sin w) \cdot 2 \dd w = 4\bigl[\sin w\bigr]_0^{2\pi} + 8\bigl[\cos w\bigr]_0^{2\pi} = 0 .
    \]

    The substitution turns the second integral into the first one, as the general rule (independence of parameterization) predicts.

    \[
    \boxed{\text{Both parameterizations give } \oint_C (x - 2y + 3z) \dd s = 0}
    \]

### Exercise 12

**Task.** Find the work done by the force \(\vb{F} = \ang{1, 2y, -4z}\) in moving an object from \(P(1, 0, 0)\) to \(Q(0, 1, 0)\) along (a) the segment \(PQ\); (b) the segment from \(P\) to \(O(0, 0, 0)\) and then from \(O\) to \(Q\); (c) the quarter circle from \(P\) to \(Q\). (d) Is the work independent of the path?

??? success "Solution"
    Work is \(W = \int_C \vb{F} \cdot d\vb{r} = \int_a^b \vb{F}(\vb{r}(t)) \cdot \vb{r}'(t) \dd t\). All three paths lie in the plane \(z = 0\), where \(\vb{F} = \ang{1, 2y, 0}\).

    **(a) Segment \(PQ\).** \(\vb{r}(t) = \ang{1, 0, 0} + t\ang{-1, 1, 0} = \ang{1 - t, t, 0}\), \(0 \le t \le 1\) (\(\vb{r}(0) = P\), \(\vb{r}(1) = Q\)). Then \(\vb{r}' = \ang{-1, 1, 0}\), \(\vb{F}(\vb{r}(t)) = \ang{1, 2t, 0}\), and

    \[
    W = \int_0^1 \bigl(1 \cdot (-1) + 2t \cdot 1 + 0\bigr) \dd t = \int_0^1 (-1 + 2t) \dd t = \bigl[-t + t^2\bigr]_0^1 = 0 .
    \]

    **(b) From \(P\) to \(O\) to \(Q\).**

    *Piece 1, \(P\) to \(O\):* \(\vb{r}(t) = \ang{1 - t, 0, 0}\), \(0 \le t \le 1\); \(\vb{r}' = \ang{-1, 0, 0}\); \(\vb{F} = \ang{1, 0, 0}\); \(\vb{F} \cdot \vb{r}' = -1\); \(\int_0^1 (-1) \dd t = -1\).

    *Piece 2, \(O\) to \(Q\):* \(\vb{r}(t) = \ang{0, t, 0}\), \(0 \le t \le 1\); \(\vb{r}' = \ang{0, 1, 0}\); \(\vb{F} = \ang{1, 2t, 0}\); \(\vb{F} \cdot \vb{r}' = 2t\); \(\int_0^1 2t \dd t = 1\).

    \[
    W = -1 + 1 = 0 .
    \]

    **(c) Quarter circle.** \(\vb{r}(t) = \ang{\cos t, \sin t, 0}\), \(0 \le t \le \pi/2\) (\(\vb{r}(0) = P\), \(\vb{r}(\pi/2) = Q\)). \(\vb{r}' = \ang{-\sin t, \cos t, 0}\), \(\vb{F} = \ang{1, 2\sin t, 0}\):

    \[
    W = \int_0^{\pi/2} (-\sin t + 2\sin t\cos t) \dd t = \bigl[\cos t\bigr]_0^{\pi/2} + \bigl[\sin^2 t\bigr]_0^{\pi/2} = (0 - 1) + (1 - 0) = 0 .
    \]

    (For the second term: \(\frac{d}{dt}\sin^2 t = 2\sin t\cos t\).)

    **(d) Yes.** \(\vb{F}\) is conservative on \(\R^3\): with \(f = 1\), \(g = 2y\), \(h = -4z\), the curl is \(\langle h_y - g_z, f_z - h_x, g_x - f_y \rangle = \langle 0 - 0, 0 - 0, 0 - 0 \rangle = \vb{0}\), and the components have continuous partial derivatives on \(\R^3\) (simply connected). A potential is \(\varphi = x + y^2 - 2z^2\) (check: \(\nabla\varphi = \ang{1, 2y, -4z}\) \(\checkmark\)). By the Fundamental Theorem, along every path from \(P\) to \(Q\)

    \[
    W = \varphi(0, 1, 0) - \varphi(1, 0, 0) = 1 - 1 = 0 .
    \]

    \[
    \boxed{\text{(a) } 0 \quad \text{(b) } 0 \quad \text{(c) } 0 \quad \text{(d) Yes: } \vb{F} = \nabla(x + y^2 - 2z^2)}
    \]

    ![The three paths from P(1, 0, 0) to Q(0, 1, 0) in the plane z = 0: (a) the segment PQ (red), (b) P to O to Q (black), (c) the quarter circle (green); arrowheads show the direction of travel.](../figures/17-review-ex12.svg){ .figure }

### Exercise 13

**Task.** Find the work required to move an object in the force field \(\vb{F} = \ang{-y, z, x}\) along the segment from \((0, 0, 0)\) to \((0, 1, 0)\) followed by the segment from \((0, 1, 0)\) to \((0, 1, 4)\).

??? success "Solution"
    We compute \(W = \int_C \vb{F} \cdot d\vb{r}\), one segment at a time.

    **Segment 1.** \(\vb{r}(t) = \ang{0, t, 0}\), \(0 \le t \le 1\) (from \((0, 0, 0)\) to \((0, 1, 0)\)). \(\vb{r}' = \ang{0, 1, 0}\). On it \(x = 0\), \(y = t\), \(z = 0\), so \(\vb{F} = \ang{-t, 0, 0}\) and

    \[
    \vb{F} \cdot \vb{r}' = (-t)(0) + 0 \cdot 1 + 0 \cdot 0 = 0, \qquad \int_0^1 0 \dd t = 0 .
    \]

    **Segment 2.** \(\vb{r}(t) = \ang{0, 1, 4t}\), \(0 \le t \le 1\) (from \((0, 1, 0)\) to \((0, 1, 4)\)). \(\vb{r}' = \ang{0, 0, 4}\). On it \(x = 0\), \(y = 1\), \(z = 4t\), so \(\vb{F} = \ang{-1, 4t, 0}\) and

    \[
    \vb{F} \cdot \vb{r}' = (-1)(0) + 4t \cdot 0 + 0 \cdot 4 = 0, \qquad \int_0^1 0 \dd t = 0 .
    \]

    On both segments the force is perpendicular to the motion.

    \[
    \boxed{W = 0 + 0 = 0}
    \]

    (The field is not conservative: its curl is \(\ang{h_y - g_z, f_z - h_x, g_x - f_y} = \ang{0 - 1, 0 - 1, 0 - (-1)} = \ang{-1, -1, 1}\), so on another path from \((0, 0, 0)\) to \((0, 1, 4)\) the work could be different.)

    ![The path of Exercise 13: the segment from (0, 0, 0) to (0, 1, 0) and then the segment from (0, 1, 0) to (0, 1, 4) (red, arrowheads in the direction of travel).](../figures/17-review-ex13.svg){ .figure }

### Exercise 14

**Task.** Find the work required to move an object in the force field \(\vb{F} = \dfrac{\ang{x, y, z}}{(x^2 + y^2 + z^2)^{3/2}}\) along \(\vb{r}(t) = \ang{t^2, 3t^2, -t^2}\), \(1 \le t \le 2\).

??? success "Solution"
    **Potential.** From Exercise 5, \(\nabla\dfrac{1}{\norm{\vb{r}}} = -\dfrac{\vb{r}}{\norm{\vb{r}}^3}\), so \(\vb{F} = \nabla\varphi\) with

    \[
    \varphi = -\frac{1}{\norm{\vb{r}}} = -\frac{1}{\sqrt{x^2 + y^2 + z^2}} ,
    \]

    which is continuously differentiable on \(\R^3\) without the origin (an open connected region).

    **Curve.** \(\vb{r}'(t) = \ang{2t, 6t, -2t} \neq \vb{0}\) for \(1 \le t \le 2\), and \(\norm{\vb{r}(t)} = t^2\sqrt{1 + 9 + 1} = \sqrt{11}\,t^2 > 0\), so the path is smooth and avoids the origin. Endpoints: \(A = \vb{r}(1) = (1, 3, -1)\), \(B = \vb{r}(2) = (4, 12, -4)\), with \(\norm{A} = \sqrt{11}\), \(\norm{B} = 4\sqrt{11}\).

    **Fundamental Theorem.**

    \[
    W = \varphi(B) - \varphi(A) = -\frac{1}{4\sqrt{11}} + \frac{1}{\sqrt{11}} = \frac{3}{4\sqrt{11}} = \frac{3\sqrt{11}}{44} .
    \]

    **Check by parameterizing.** \(\vb{F}(\vb{r}(t)) = \dfrac{\ang{t^2, 3t^2, -t^2}}{(11t^4)^{3/2}} = \dfrac{\ang{1, 3, -1}}{11\sqrt{11}\,t^4}\) and

    \[
    \vb{F} \cdot \vb{r}' = \frac{2t + 18t + 2t}{11\sqrt{11}\,t^4} = \frac{22t}{11\sqrt{11}\,t^4} = \frac{2}{\sqrt{11}\,t^3} ,
    \]

    \[
    W = \frac{2}{\sqrt{11}}\int_1^2 t^{-3} \dd t = \frac{2}{\sqrt{11}}\Bigl[-\frac{1}{2t^2}\Bigr]_1^2 = \frac{2}{\sqrt{11}}\Bigl(-\frac18 + \frac12\Bigr) = \frac{2}{\sqrt{11}} \cdot \frac38 = \frac{3}{4\sqrt{11}} \ \checkmark
    \]

    \[
    \boxed{W = \frac{3}{4\sqrt{11}} = \frac{3\sqrt{11}}{44} \approx 0.226}
    \]

### Method for Exercises 15–18

The curve is the circle of radius 2, \(\vb{r}(t) = \ang{2\cos t, 2\sin t}\), \(0 \le t \le 2\pi\), traced once counterclockwise, with

\[
x = 2\cos t, \quad y = 2\sin t, \quad x' = -2\sin t, \quad y' = 2\cos t .
\]

For \(\vb{F} = \ang{f, g}\) (box "Line integrals"):

\[
\text{circulation} = \int_0^{2\pi} \bigl(f\,x' + g\,y'\bigr) \dd t, \qquad \text{outward flux} = \int_0^{2\pi} \bigl(f\,y' - g\,x'\bigr) \dd t .
\]

The trigonometric integrals over \([0, 2\pi]\) are taken from the box "Integrals used again and again". Where the field is smooth on the whole disk, Green's Theorem gives a check: circulation \(= \iint_R (g_x - f_y) \dd A\), flux \(= \iint_R (f_x + g_y) \dd A\), with area of the disk \(4\pi\).

### Exercise 15

**Task.** Find the circulation and the outward flux of \(\vb{F} = \ang{y - x, y}\) for the circle \(\vb{r}(t) = \ang{2\cos t, 2\sin t}\), \(0 \le t \le 2\pi\).

??? success "Solution"
    **Field on C.** \(f = y - x = 2\sin t - 2\cos t\), \(g = y = 2\sin t\).

    **Circulation.**

    \[
    \begin{aligned}
    f\,x' + g\,y' &= (2\sin t - 2\cos t)(-2\sin t) + (2\sin t)(2\cos t) \\
    &= -4\sin^2 t + 4\sin t\cos t + 4\sin t\cos t = -4\sin^2 t + 8\sin t\cos t ,
    \end{aligned}
    \]

    \[
    \int_0^{2\pi} \bigl(-4\sin^2 t + 8\sin t\cos t\bigr) \dd t = -4\pi + 8 \cdot 0 = -4\pi .
    \]

    **Outward flux.**

    \[
    f\,y' - g\,x' = (2\sin t - 2\cos t)(2\cos t) - (2\sin t)(-2\sin t) = 4\sin t\cos t - 4\cos^2 t + 4\sin^2 t ,
    \]

    \[
    \int_0^{2\pi} \bigl(4\sin t\cos t - 4\cos^2 t + 4\sin^2 t\bigr) \dd t = 0 - 4\pi + 4\pi = 0 .
    \]

    **Check (Green's Theorem).** \(f\) and \(g\) are polynomials. \(g_x - f_y = 0 - 1 = -1\), so the circulation is \(-1 \cdot 4\pi = -4\pi\) \(\checkmark\). \(f_x + g_y = -1 + 1 = 0\), so the flux is \(0\) \(\checkmark\).

    \[
    \boxed{\text{circulation} = -4\pi, \qquad \text{outward flux} = 0}
    \]

### Exercise 16

**Task.** Find the circulation and the outward flux of \(\vb{F} = \ang{x, y}\) for the circle \(\vb{r}(t) = \ang{2\cos t, 2\sin t}\), \(0 \le t \le 2\pi\).

??? success "Solution"
    **Field on C.** \(f = 2\cos t\), \(g = 2\sin t\).

    **Circulation.**

    \[
    f\,x' + g\,y' = (2\cos t)(-2\sin t) + (2\sin t)(2\cos t) = 0, \qquad \int_0^{2\pi} 0 \dd t = 0 .
    \]

    **Outward flux.**

    \[
    f\,y' - g\,x' = (2\cos t)(2\cos t) - (2\sin t)(-2\sin t) = 4\cos^2 t + 4\sin^2 t = 4, \qquad \int_0^{2\pi} 4 \dd t = 8\pi .
    \]

    The field points straight out of the circle at every point, so it has no component along the curve and a positive outward component.

    **Check (Green's Theorem).** \(g_x - f_y = 0 - 0 = 0\) gives circulation \(0\) \(\checkmark\); \(f_x + g_y = 1 + 1 = 2\) gives flux \(2 \cdot 4\pi = 8\pi\) \(\checkmark\).

    \[
    \boxed{\text{circulation} = 0, \qquad \text{outward flux} = 8\pi}
    \]

### Exercise 17

**Task.** Find the circulation and the outward flux of \(\vb{F} = \vb{r}/\norm{\vb{r}}^2\), \(\vb{r} = \ang{x, y}\), for the circle \(\vb{r}(t) = \ang{2\cos t, 2\sin t}\), \(0 \le t \le 2\pi\).

??? success "Solution"
    **Field on C.** On the circle \(\norm{\vb{r}}^2 = x^2 + y^2 = 4\), so

    \[
    \vb{F} = \frac{\ang{2\cos t, 2\sin t}}{4} = \ang{\tfrac12\cos t, \tfrac12\sin t} .
    \]

    **Circulation.**

    \[
    f\,x' + g\,y' = \tfrac12\cos t\,(-2\sin t) + \tfrac12\sin t\,(2\cos t) = 0, \qquad \text{circulation} = 0 .
    \]

    **Outward flux.**

    \[
    f\,y' - g\,x' = \tfrac12\cos t\,(2\cos t) - \tfrac12\sin t\,(-2\sin t) = \cos^2 t + \sin^2 t = 1, \qquad \int_0^{2\pi} 1 \dd t = 2\pi .
    \]

    **Why Green's Theorem is not used here.** \(\vb{F}\) is not defined at the origin, which is inside the circle, so the hypotheses fail. Indeed, away from the origin \(f = x/(x^2 + y^2)\), \(g = y/(x^2 + y^2)\) give

    \[
    f_x + g_y = \frac{(x^2 + y^2) - 2x^2}{(x^2 + y^2)^2} + \frac{(x^2 + y^2) - 2y^2}{(x^2 + y^2)^2} = \frac{2(x^2 + y^2) - 2(x^2 + y^2)}{(x^2 + y^2)^2} = 0 ,
    \]

    yet the flux is \(2\pi\), not \(0\): all the flux comes from the point source at the origin. (On every circle centered at the origin the flux is \(2\pi\).)

    \[
    \boxed{\text{circulation} = 0, \qquad \text{outward flux} = 2\pi}
    \]

### Exercise 18

**Task.** Find the circulation and the outward flux of \(\vb{F} = \ang{x - y, x}\) for the circle \(\vb{r}(t) = \ang{2\cos t, 2\sin t}\), \(0 \le t \le 2\pi\).

??? success "Solution"
    **Field on C.** \(f = x - y = 2\cos t - 2\sin t\), \(g = x = 2\cos t\).

    **Circulation.**

    \[
    \begin{aligned}
    f\,x' + g\,y' &= (2\cos t - 2\sin t)(-2\sin t) + (2\cos t)(2\cos t) \\
    &= -4\sin t\cos t + 4\sin^2 t + 4\cos^2 t = 4 - 4\sin t\cos t ,
    \end{aligned}
    \]

    \[
    \int_0^{2\pi} (4 - 4\sin t\cos t) \dd t = 8\pi - 0 = 8\pi .
    \]

    **Outward flux.**

    \[
    f\,y' - g\,x' = (2\cos t - 2\sin t)(2\cos t) - (2\cos t)(-2\sin t) = 4\cos^2 t - 4\sin t\cos t + 4\sin t\cos t = 4\cos^2 t ,
    \]

    \[
    \int_0^{2\pi} 4\cos^2 t \dd t = 4\pi .
    \]

    **Check (Green's Theorem).** \(g_x - f_y = 1 - (-1) = 2\), circulation \(2 \cdot 4\pi = 8\pi\) \(\checkmark\); \(f_x + g_y = 1 + 0 = 1\), flux \(1 \cdot 4\pi = 4\pi\) \(\checkmark\).

    \[
    \boxed{\text{circulation} = 8\pi, \qquad \text{outward flux} = 4\pi}
    \]

### Exercise 19

**Task.** Water flows in a channel bounded by the planes \(y = \pm L\) and \(z = \pm\frac12\) with velocity \(\vb{v} = \ang{v_0(L^2 - y^2), 0, 0}\). Find the flux across the cross section of the channel at \(x = 0\), in terms of \(v_0\) and \(L\).

??? success "Solution"
    **Surface and normal.** The cross section at \(x = 0\) is the rectangle \(S\): \(-L \le y \le L\), \(-\frac12 \le z \le \frac12\) in the plane \(x = 0\). We measure the flux in the direction of the flow, so \(\vb{n} = \vb{i} = \ang{1, 0, 0}\), and on a flat surface \(dS = dA = dy \dd z\).

    **Integrand.** \(\vb{v} \cdot \vb{n} = v_0(L^2 - y^2)\).

    **Integral.**

    \[
    \iint_S \vb{v} \cdot \vb{n} \dd S = \int_{-1/2}^{1/2}\int_{-L}^{L} v_0(L^2 - y^2) \dd y \dd z .
    \]

    *Inner integral:*

    \[
    \int_{-L}^{L} (L^2 - y^2) \dd y = \Bigl[L^2 y - \frac{y^3}{3}\Bigr]_{-L}^{L} = \Bigl(L^3 - \frac{L^3}{3}\Bigr) - \Bigl(-L^3 + \frac{L^3}{3}\Bigr) = \frac{4L^3}{3} .
    \]

    *Outer integral:* \(\int_{-1/2}^{1/2} v_0 \cdot \frac{4L^3}{3} \dd z = \frac{4v_0 L^3}{3} \cdot 1\).

    \[
    \boxed{\text{flux} = \frac{4 v_0 L^3}{3}}
    \]

    (This is the volume of water crossing the section per unit time; the speed is largest in the middle, \(y = 0\), and zero at the walls \(y = \pm L\).)

    ![Top view of the channel (drawn for L = 1): the walls y = L and y = -L (black), the cross section x = 0 (red) and the velocity v at points of the cross section (blue arrows; their tips follow the parabola v0 (L^2 - y^2), dashed).](../figures/17-review-ex19.svg){ .figure }

### Method for Exercises 20–23

**Test.** In \(\R^2\), \(\ang{f, g}\) is conservative on \(\R^2\) (simply connected) when \(f_y = g_x\). In \(\R^3\), \(\ang{f, g, h}\) is conservative on \(\R^3\) when \(\nabla \times \vb{F} = \ang{h_y - g_z, f_z - h_x, g_x - f_y} = \vb{0}\). All four fields have components with continuous partial derivatives on all of \(\R^2\) or \(\R^3\).

**Potential.** Steps 1–3 of the box "Conservative fields", then a check.

### Exercise 20

**Task.** Is \(\vb{F} = \ang{y^2, 2xy}\) conservative? If so, find a potential function.

??? success "Solution"
    **Test.** \(f = y^2\), \(g = 2xy\): \(f_y = 2y\) and \(g_x = 2y\). They are equal on \(\R^2\), so \(\vb{F}\) is conservative.

    **Step 1.** \(\varphi = \int y^2 \dd x = xy^2 + c(y)\).

    **Step 2.** \(\varphi_y = 2xy + c'(y)\) must equal \(g = 2xy\), so \(c'(y) = 0\) and \(c\) is a constant; take \(c = 0\).

    **Check.** \(\nabla(xy^2) = \ang{y^2, 2xy}\) \(\checkmark\).

    \[
    \boxed{\text{Conservative, } \varphi(x, y) = xy^2 \ (+\text{ any constant})}
    \]

### Exercise 21

**Task.** Is \(\vb{F} = \ang{y, x + z^2, 2yz}\) conservative? If so, find a potential function.

??? success "Solution"
    **Test.** \(f = y\), \(g = x + z^2\), \(h = 2yz\):

    \[
    h_y - g_z = 2z - 2z = 0, \qquad f_z - h_x = 0 - 0 = 0, \qquad g_x - f_y = 1 - 1 = 0 .
    \]

    The curl is \(\vb{0}\) on \(\R^3\), so \(\vb{F}\) is conservative.

    **Step 1.** \(\varphi = \int y \dd x = xy + c(y, z)\).

    **Step 2.** \(\varphi_y = x + c_y(y, z)\) must equal \(x + z^2\), so \(c_y = z^2\) and \(c(y, z) = yz^2 + d(z)\). Now \(\varphi = xy + yz^2 + d(z)\).

    **Step 3.** \(\varphi_z = 2yz + d'(z)\) must equal \(h = 2yz\), so \(d'(z) = 0\); take \(d = 0\).

    **Check.** \(\nabla(xy + yz^2) = \ang{y, x + z^2, 2yz}\) \(\checkmark\).

    \[
    \boxed{\text{Conservative, } \varphi(x, y, z) = xy + yz^2 \ (+\text{ any constant})}
    \]

### Exercise 22

**Task.** Is \(\vb{F} = \ang{e^x\cos y, -e^x\sin y}\) conservative? If so, find a potential function.

??? success "Solution"
    **Test.** \(f = e^x\cos y\), \(g = -e^x\sin y\): \(f_y = -e^x\sin y\) and \(g_x = -e^x\sin y\). Equal on \(\R^2\), so \(\vb{F}\) is conservative.

    **Step 1.** \(\varphi = \int e^x\cos y \dd x = e^x\cos y + c(y)\).

    **Step 2.** \(\varphi_y = -e^x\sin y + c'(y)\) must equal \(-e^x\sin y\), so \(c'(y) = 0\); take \(c = 0\).

    **Check.** \(\nabla(e^x\cos y) = \ang{e^x\cos y, -e^x\sin y}\) \(\checkmark\).

    \[
    \boxed{\text{Conservative, } \varphi(x, y) = e^x\cos y \ (+\text{ any constant})}
    \]

### Exercise 23

**Task.** Is \(\vb{F} = e^z\ang{y, x, xy}\) conservative? If so, find a potential function.

??? success "Solution"
    **Test.** \(f = ye^z\), \(g = xe^z\), \(h = xye^z\):

    \[
    h_y - g_z = xe^z - xe^z = 0, \qquad f_z - h_x = ye^z - ye^z = 0, \qquad g_x - f_y = e^z - e^z = 0 .
    \]

    The curl is \(\vb{0}\) on \(\R^3\), so \(\vb{F}\) is conservative.

    **Step 1.** \(\varphi = \int ye^z \dd x = xye^z + c(y, z)\).

    **Step 2.** \(\varphi_y = xe^z + c_y\) must equal \(xe^z\), so \(c_y = 0\) and \(c = d(z)\).

    **Step 3.** \(\varphi_z = xye^z + d'(z)\) must equal \(xye^z\), so \(d'(z) = 0\); take \(d = 0\).

    **Check.** \(\nabla(xye^z) = \ang{ye^z, xe^z, xye^z}\) \(\checkmark\).

    \[
    \boxed{\text{Conservative, } \varphi(x, y, z) = xye^z \ (+\text{ any constant})}
    \]

### Exercise 24

**Task.** Evaluate \(\int_C \vb{F} \cdot d\vb{r}\) for \(\vb{F} = \nabla(x^2 y)\) and \(C\): \(\vb{r}(t) = \ang{9 - t^2, t}\), \(0 \le t \le 3\), (a) by parameterizing \(C\) and (b) by the Fundamental Theorem for line integrals.

??? success "Solution"
    **The field.** \(\vb{F} = \nabla(x^2 y) = \ang{2xy, x^2}\).

    **(a) Parameterizing.** \(\vb{r}'(t) = \ang{-2t, 1}\). On \(C\), \(x = 9 - t^2\), \(y = t\), so

    \[
    \vb{F}(\vb{r}(t)) = \ang{2(9 - t^2)t,\ (9 - t^2)^2} ,
    \]

    \[
    \vb{F} \cdot \vb{r}' = -4t^2(9 - t^2) + (9 - t^2)^2 = (9 - t^2)(-4t^2 + 9 - t^2) = (9 - t^2)(9 - 5t^2) = 81 - 54t^2 + 5t^4 .
    \]

    \[
    \int_0^3 (81 - 54t^2 + 5t^4) \dd t = \Bigl[81t - 18t^3 + t^5\Bigr]_0^3 = 243 - 486 + 243 = 0 .
    \]

    **(b) Fundamental Theorem.** \(\varphi = x^2 y\) is a polynomial, continuously differentiable on \(\R^2\); the curve is smooth (\(\vb{r}' = \ang{-2t, 1} \neq \vb{0}\)). It runs from \(A = \vb{r}(0) = (9, 0)\) to \(B = \vb{r}(3) = (0, 3)\):

    \[
    \int_C \vb{F} \cdot d\vb{r} = \varphi(0, 3) - \varphi(9, 0) = 0 \cdot 3 - 81 \cdot 0 = 0 .
    \]

    \[
    \boxed{\int_C \vb{F} \cdot d\vb{r} = 0 \text{ (both ways)}}
    \]

### Exercise 25

**Task.** Evaluate \(\int_C \vb{F} \cdot d\vb{r}\) for \(\vb{F} = \nabla(xyz)\) and \(C\): \(\vb{r}(t) = \ang{\cos t, \sin t, t/\pi}\), \(0 \le t \le \pi\), (a) by parameterizing \(C\) and (b) by the Fundamental Theorem for line integrals.

??? success "Solution"
    **The field.** \(\vb{F} = \nabla(xyz) = \ang{yz, xz, xy}\).

    **(a) Parameterizing.** \(\vb{r}'(t) = \ang{-\sin t, \cos t, \frac1\pi}\). On \(C\), \(x = \cos t\), \(y = \sin t\), \(z = t/\pi\):

    \[
    \vb{F}(\vb{r}(t)) = \ang{\frac{t\sin t}{\pi},\ \frac{t\cos t}{\pi},\ \sin t\cos t} ,
    \]

    \[
    \vb{F} \cdot \vb{r}' = -\frac{t\sin^2 t}{\pi} + \frac{t\cos^2 t}{\pi} + \frac{\sin t\cos t}{\pi} = \frac1\pi\bigl(t\cos 2t + \sin t\cos t\bigr) ,
    \]

    using \(\cos^2 t - \sin^2 t = \cos 2t\). By the Product Rule, \(\frac{d}{dt}\bigl(t\sin t\cos t\bigr) = \sin t\cos t + t(\cos^2 t - \sin^2 t) = \sin t\cos t + t\cos 2t\), which is exactly the bracket. So

    \[
    \int_0^{\pi} \vb{F} \cdot \vb{r}' \dd t = \frac1\pi\Bigl[t\sin t\cos t\Bigr]_0^{\pi} = \frac1\pi(\pi \cdot 0 \cdot (-1) - 0) = 0 .
    \]

    **(b) Fundamental Theorem.** \(\varphi = xyz\) is continuously differentiable on \(\R^3\) and the helix is smooth (\(\norm{\vb{r}'} = \sqrt{1 + 1/\pi^2} \neq 0\)). Endpoints: \(A = \vb{r}(0) = (1, 0, 0)\), \(B = \vb{r}(\pi) = (-1, 0, 1)\):

    \[
    \int_C \vb{F} \cdot d\vb{r} = \varphi(-1, 0, 1) - \varphi(1, 0, 0) = 0 - 0 = 0 .
    \]

    \[
    \boxed{\int_C \vb{F} \cdot d\vb{r} = 0 \text{ (both ways)}}
    \]

### Exercise 26

**Task.** Evaluate \(\oint_C \vb{F} \cdot d\vb{r}\) for \(\vb{F} = \ang{x, -y}\), where \(C\) is the square with vertices \((\pm1, \pm1)\), counterclockwise, (a) by parameterizing \(C\) and (b) by the Fundamental Theorem for line integrals.

??? success "Solution"
    **(a) Parameterizing, one side at a time** (counterclockwise: bottom, right, top, left).

    *Bottom,* \((-1, -1)\) to \((1, -1)\): \(\vb{r}(t) = \ang{t, -1}\), \(-1 \le t \le 1\); \(\vb{r}' = \ang{1, 0}\); \(\vb{F} = \ang{t, 1}\); \(\vb{F} \cdot \vb{r}' = t\); \(\int_{-1}^{1} t \dd t = \bigl[\frac{t^2}{2}\bigr]_{-1}^{1} = 0\).

    *Right,* \((1, -1)\) to \((1, 1)\): \(\vb{r}(t) = \ang{1, t}\), \(-1 \le t \le 1\); \(\vb{r}' = \ang{0, 1}\); \(\vb{F} = \ang{1, -t}\); \(\vb{F} \cdot \vb{r}' = -t\); \(\int_{-1}^{1} (-t) \dd t = 0\).

    *Top,* \((1, 1)\) to \((-1, 1)\): \(\vb{r}(t) = \ang{-t, 1}\), \(-1 \le t \le 1\); \(\vb{r}' = \ang{-1, 0}\); \(\vb{F} = \ang{-t, -1}\); \(\vb{F} \cdot \vb{r}' = t\); \(\int_{-1}^{1} t \dd t = 0\).

    *Left,* \((-1, 1)\) to \((-1, -1)\): \(\vb{r}(t) = \ang{-1, -t}\), \(-1 \le t \le 1\); \(\vb{r}' = \ang{0, -1}\); \(\vb{F} = \ang{-1, t}\); \(\vb{F} \cdot \vb{r}' = -t\); \(\int_{-1}^{1} (-t) \dd t = 0\).

    Total: \(0 + 0 + 0 + 0 = 0\).

    **(b) Fundamental Theorem.** \(\vb{F} = \nabla\varphi\) with \(\varphi = \frac{x^2 - y^2}{2}\) (check: \(\varphi_x = x\), \(\varphi_y = -y\) \(\checkmark\)), continuously differentiable on \(\R^2\). The square is a closed piecewise smooth curve, so it starts and ends at the same point \(A\):

    \[
    \oint_C \vb{F} \cdot d\vb{r} = \varphi(A) - \varphi(A) = 0 .
    \]

    \[
    \boxed{\oint_C \vb{F} \cdot d\vb{r} = 0 \text{ (both ways)}}
    \]

    ![The square with vertices (1, 1), (-1, 1), (-1, -1), (1, -1) traced counterclockwise (red, arrowheads on each side), used in Exercises 26 and 31.](../figures/17-review-ex26.svg){ .figure }

### Exercise 27

**Task.** Evaluate \(\oint_C \vb{F} \cdot d\vb{r}\) for \(\vb{F} = \ang{y, z, -x}\), \(C\): \(\vb{r}(t) = \ang{\cos t, \sin t, 4}\), \(0 \le t \le 2\pi\), (a) by parameterizing \(C\) and (b) by the Fundamental Theorem for line integrals, if possible.

??? success "Solution"
    **(a) Parameterizing.** \(\vb{r}'(t) = \ang{-\sin t, \cos t, 0}\). On \(C\), \(x = \cos t\), \(y = \sin t\), \(z = 4\):

    \[
    \vb{F}(\vb{r}(t)) = \ang{\sin t, 4, -\cos t}, \qquad \vb{F} \cdot \vb{r}' = -\sin^2 t + 4\cos t + 0 ,
    \]

    \[
    \oint_C \vb{F} \cdot d\vb{r} = \int_0^{2\pi} (-\sin^2 t + 4\cos t) \dd t = -\pi + 4 \cdot 0 = -\pi .
    \]

    **(b) Fundamental Theorem: not possible.** With \(f = y\), \(g = z\), \(h = -x\):

    \[
    \nabla \times \vb{F} = \ang{h_y - g_z,\ f_z - h_x,\ g_x - f_y} = \ang{0 - 1,\ 0 - (-1),\ 0 - 1} = \ang{-1, 1, -1} \neq \vb{0} ,
    \]

    so \(\vb{F}\) is not conservative and has no potential function; the Fundamental Theorem does not apply. (This agrees with (a): a conservative field would give \(0\) around a closed curve, but the answer is \(-\pi\).)

    \[
    \boxed{\oint_C \vb{F} \cdot d\vb{r} = -\pi; \ \text{(b) not possible, } \vb{F} \text{ is not conservative}}
    \]

### Exercise 28

**Task.** Prove that \(\vb{F} = \vb{r}/\norm{\vb{r}}^p\), \(\vb{r} = \ang{x, y}\), \(p\) a real number, is conservative on \(\R^2\) without the origin. For what value of \(p\) is \(\vb{F}\) conservative on \(\R^2\) (including the origin)?

??? success "Solution"
    \(\R^2\) without the origin is not simply connected, so the cross-partial test alone does not settle the question. Instead we find a potential function and check it by differentiation (then \(\vb{F} = \nabla\varphi\) by definition).

    **Potential.** Write \(\rho = \norm{\vb{r}} = \sqrt{x^2 + y^2}\), so \(\vb{F} = \ang{x\rho^{-p}, y\rho^{-p}}\). By the Chain Rule, \(\frac{\partial\rho}{\partial x} = \frac{x}{\rho}\) and \(\frac{\partial\rho}{\partial y} = \frac{y}{\rho}\).

    *Case \(p \neq 2\):* let \(\varphi = \dfrac{\rho^{2 - p}}{2 - p}\). Then

    \[
    \varphi_x = \frac{(2 - p)\rho^{1 - p}}{2 - p}\cdot\frac{x}{\rho} = x\rho^{-p}, \qquad \varphi_y = \frac{(2 - p)\rho^{1 - p}}{2 - p}\cdot\frac{y}{\rho} = y\rho^{-p} .
    \]

    *Case \(p = 2\):* let \(\varphi = \ln\rho = \frac12\ln(x^2 + y^2)\). Then

    \[
    \varphi_x = \frac12\cdot\frac{2x}{x^2 + y^2} = \frac{x}{\rho^2}, \qquad \varphi_y = \frac12\cdot\frac{2y}{x^2 + y^2} = \frac{y}{\rho^2} .
    \]

    In both cases \(\nabla\varphi = \vb{F}\) at every point except the origin, and \(\varphi\) is continuously differentiable there. So \(\vb{F}\) is conservative on \(\R^2\) without the origin, for every real \(p\).

    **Including the origin.** At \(\vb{r} = \vb{0}\) the formula \(\vb{r}/\norm{\vb{r}}^p\) has denominator \(0^p\). This is defined (and equal to \(1\)) only for \(p = 0\); then \(\vb{F} = \vb{r} = \ang{x, y}\), which is \(\nabla\bigl(\frac{x^2 + y^2}{2}\bigr)\) on all of \(\R^2\) (the formula for \(\varphi\) above with \(p = 0\)).

    \[
    \boxed{\varphi = \frac{\norm{\vb{r}}^{2 - p}}{2 - p}\ (p \neq 2), \quad \varphi = \ln\norm{\vb{r}}\ (p = 2); \qquad \text{on all of } \R^2: p = 0}
    \]

    **Remark.** For \(p < 1\) the length \(\norm{\vb{F}} = \norm{\vb{r}}^{1 - p}\) tends to \(0\) at the origin. If one *defines* \(\vb{F}(\vb{0}) = \vb{0}\), the field is continuous and still equals \(\nabla\varphi\) at the origin (there \(\norm{\varphi} = \norm{\vb{r}}^{2 - p}/(2 - p)\) with \(2 - p > 1\), so both partial derivatives of \(\varphi\) at \(\vb{0}\) are \(0\)). For \(p \ge 1\) the field cannot be made continuous at the origin (for \(p = 1\) it has length 1 in every direction, for \(p > 1\) it is unbounded). The book's question uses the formula as written, so the answer is \(p = 0\).

### Method for Exercises 29–32

Each integral has the form \(\oint_C f \dd x + g \dd y\), so we use the circulation form of Green's Theorem, \(\oint_C f \dd x + g \dd y = \iint_R (g_x - f_y) \dd A\), after checking its hypotheses (box "Green's Theorem"). Note in Exercise 31 that the \(dy\) term is written first.

### Exercise 29

**Task.** Use Green's Theorem to evaluate \(\oint_C xy^2 \dd x + x^2 y \dd y\), where \(C\) is the triangle with vertices \((0, 0)\), \((2, 0)\), \((0, 2)\), counterclockwise.

??? success "Solution"
    **Hypotheses.** \(C\) is a simple closed piecewise smooth curve (three segments) traced counterclockwise; the triangle \(R\) has no holes; \(f = xy^2\) and \(g = x^2 y\) are polynomials, so their partial derivatives are continuous everywhere.

    **Curl.** \(g_x - f_y = 2xy - 2xy = 0\).

    **Double integral.**

    \[
    \oint_C xy^2 \dd x + x^2 y \dd y = \iint_R 0 \dd A = 0 .
    \]

    (The field \(\ang{xy^2, x^2 y}\) is \(\nabla\bigl(\frac{x^2 y^2}{2}\bigr)\), conservative, which also gives \(0\) around any closed curve.)

    \[
    \boxed{\oint_C xy^2 \dd x + x^2 y \dd y = 0}
    \]

    ![The triangle with vertices (0, 0), (2, 0), (0, 2): region R light blue, boundary C red with arrowheads (counterclockwise).](../figures/17-review-ex29.svg){ .figure }

### Exercise 30

**Task.** Use Green's Theorem to evaluate \(\oint_C (-3y + x^{3/2}) \dd x + (x - y^{2/3}) \dd y\), where \(C\) is the boundary of the half-disk \(\{(x, y) : x^2 + y^2 \le 2,\ y \ge 0\}\), counterclockwise.

??? success "Solution"
    **A remark on the terms \(x^{3/2}\) and \(y^{2/3}\).** The half-disk contains points with \(x < 0\), where \(x^{3/2}\) is not a real number, so the integral is only meaningful if \(x^{3/2}\) is read as some continuous function \(p(x)\) of \(x\) alone (for example \(\norm{x}^{3/2}\)); we assume this. Also \(y^{2/3} = (\sqrt[3]{y})^2\) is continuous, but its derivative \(\frac23 y^{-1/3}\) does not exist at \(y = 0\), which is part of \(C\). So we split off these two terms and show that they contribute nothing.

    **Split.**

    \[
    \oint_C (-3y + x^{3/2}) \dd x + (x - y^{2/3}) \dd y = \oint_C (-3y \dd x + x \dd y) + \oint_C x^{3/2} \dd x - \oint_C y^{2/3} \dd y .
    \]

    *The \(x^{3/2}\) term.* Let \(P(x)\) be an antiderivative of the continuous function \(p(x)\) (our reading of \(x^{3/2}\)). Then \(p(x) \dd x\) is the line integral of the gradient field \(\nabla P = \ang{p(x), 0}\), and \(P\) is continuously differentiable. By the Fundamental Theorem, its integral around the closed curve \(C\) is \(P(\text{end}) - P(\text{start}) = 0\).

    *The \(y^{2/3}\) term.* \(Q(y) = \frac35 y^{5/3}\) has \(Q'(y) = y^{2/3}\), continuous for all \(y\) (including \(y = 0\)). So \(y^{2/3} \dd y\) is the line integral of \(\nabla Q = \ang{0, y^{2/3}}\), and its integral around \(C\) is \(0\).

    **Hypotheses for the rest.** \(C\) is a simple closed piecewise smooth curve (a semicircle and a segment), counterclockwise, around the half-disk \(R\) (no holes); \(f = -3y\) and \(g = x\) have continuous partial derivatives everywhere.

    **Curl.** \(g_x - f_y = 1 - (-3) = 4\).

    **Double integral.** \(R\) is half of a disk of radius \(\sqrt2\), so its area is \(\frac12\pi(\sqrt2)^2 = \pi\), and

    \[
    \oint_C -3y \dd x + x \dd y = \iint_R 4 \dd A = 4\pi .
    \]

    **Check on the boundary.** On the semicircle \(\vb{r}(t) = \ang{\sqrt2\cos t, \sqrt2\sin t}\), \(0 \le t \le \pi\): \(-3y\,x' + x\,y' = -3\sqrt2\sin t(-\sqrt2\sin t) + \sqrt2\cos t(\sqrt2\cos t) = 6\sin^2 t + 2\cos^2 t\), with integral \(6 \cdot \frac\pi2 + 2 \cdot \frac\pi2 = 4\pi\). On the segment from \((-\sqrt2, 0)\) to \((\sqrt2, 0)\): \(y = 0\) and \(dy = 0\), so the integrand is \(0\). Total \(4\pi\) \(\checkmark\).

    \[
    \boxed{\oint_C (-3y + x^{3/2}) \dd x + (x - y^{2/3}) \dd y = 4\pi \approx 12.57}
    \]

    ![The half-disk x^2 + y^2 <= 2, y >= 0 (light blue) and its boundary C (red, counterclockwise): the semicircle of radius sqrt(2) and the segment from (-sqrt(2), 0) to (sqrt(2), 0).](../figures/17-review-ex30.svg){ .figure }

### Exercise 31

**Task.** Use Green's Theorem to evaluate \(\oint_C (x^3 + xy) \dd y + (2y^2 - 2x^2 y) \dd x\), where \(C\) is the square with vertices \((\pm1, \pm1)\), counterclockwise.

??? success "Solution"
    **Identify \(f\) and \(g\).** \(f\) multiplies \(dx\) and \(g\) multiplies \(dy\): \(f = 2y^2 - 2x^2 y\), \(g = x^3 + xy\).

    **Hypotheses.** The square (figure of Exercise 26) is a simple closed piecewise smooth curve, counterclockwise, around the region \(R = [-1, 1] \times [-1, 1]\) (no holes); \(f\) and \(g\) are polynomials.

    **Curl.**

    \[
    g_x = 3x^2 + y, \qquad f_y = 4y - 2x^2, \qquad g_x - f_y = 3x^2 + y - 4y + 2x^2 = 5x^2 - 3y .
    \]

    **Double integral.**

    \[
    \iint_R (5x^2 - 3y) \dd A = \int_{-1}^{1}\int_{-1}^{1} (5x^2 - 3y) \dd y \dd x .
    \]

    *Inner integral* (\(x\) held constant):

    \[
    \int_{-1}^{1} (5x^2 - 3y) \dd y = \Bigl[5x^2 y - \frac{3y^2}{2}\Bigr]_{-1}^{1} = \Bigl(5x^2 - \frac32\Bigr) - \Bigl(-5x^2 - \frac32\Bigr) = 10x^2 .
    \]

    *Outer integral:*

    \[
    \int_{-1}^{1} 10x^2 \dd x = \Bigl[\frac{10x^3}{3}\Bigr]_{-1}^{1} = \frac{10}{3} + \frac{10}{3} = \frac{20}{3} .
    \]

    \[
    \boxed{\oint_C (x^3 + xy) \dd y + (2y^2 - 2x^2 y) \dd x = \frac{20}{3}}
    \]

### Exercise 32

**Task.** Use Green's Theorem to evaluate \(\oint_C 3x^3 \dd y - 3y^3 \dd x\), where \(C\) is the circle of radius 4 centered at the origin, traced **clockwise**.

??? success "Solution"
    **Identify \(f\) and \(g\).** \(f = -3y^3\) (with \(dx\)) and \(g = 3x^3\) (with \(dy\)).

    **Hypotheses.** The circle is simple, closed and smooth; it encloses the disk \(R\) of radius 4 (no holes); \(f\), \(g\) are polynomials. Green's Theorem is stated for the counterclockwise direction, so we compute the counterclockwise integral and then change its sign.

    **Curl.** \(g_x - f_y = 9x^2 - (-9y^2) = 9(x^2 + y^2)\).

    **Double integral (counterclockwise).** In polar coordinates \(x^2 + y^2 = r^2\), \(dA = r \dd r \dd\theta\), \(0 \le r \le 4\), \(0 \le \theta \le 2\pi\):

    \[
    \iint_R 9(x^2 + y^2) \dd A = \int_0^{2\pi}\int_0^4 9r^2 \cdot r \dd r \dd\theta = 2\pi \cdot 9\Bigl[\frac{r^4}{4}\Bigr]_0^4 = 2\pi \cdot 9 \cdot 64 = 1152\pi .
    \]

    **Clockwise.** Reversing the direction changes the sign:

    \[
    \boxed{\oint_C 3x^3 \dd y - 3y^3 \dd x = -1152\pi \approx -3619.1}
    \]

### Exercise 33

**Task.** Use a line integral to find the area of the region enclosed by the ellipse \(x^2 + 4y^2 = 16\).

??? success "Solution"
    **Ellipse.** Dividing by 16: \(\frac{x^2}{16} + \frac{y^2}{4} = 1\), semi-axes \(4\) and \(2\). Counterclockwise parameterization: \(\vb{r}(t) = \ang{4\cos t, 2\sin t}\), \(0 \le t \le 2\pi\) (check: \(16\cos^2 t + 4 \cdot 4\sin^2 t = 16\) \(\checkmark\)), so \(x' = -4\sin t\), \(y' = 2\cos t\).

    **Area formula** (Green's Theorem, box "Green's Theorem"):

    \[
    A = \frac12\oint_C x \dd y - y \dd x = \frac12\int_0^{2\pi} \bigl(x\,y' - y\,x'\bigr) \dd t .
    \]

    **Substitute.** \(x\,y' - y\,x' = (4\cos t)(2\cos t) - (2\sin t)(-4\sin t) = 8\cos^2 t + 8\sin^2 t = 8\).

    **Integrate.**

    \[
    A = \frac12\int_0^{2\pi} 8 \dd t = \frac12 \cdot 16\pi = 8\pi .
    \]

    \[
    \boxed{A = 8\pi \approx 25.13}
    \]

    This agrees with \(\pi ab = \pi \cdot 4 \cdot 2\) \(\checkmark\).

    ![The ellipse x^2 + 4y^2 = 16 with semi-axes 4 and 2 (red, counterclockwise) and the region it encloses (light blue).](../figures/17-review-ex33.svg){ .figure }

### Exercise 34

**Task.** Use a line integral to find the area of the region bounded by the hypocycloid \(\vb{r}(t) = \ang{\cos^3 t, \sin^3 t}\), \(0 \le t \le 2\pi\).

??? success "Solution"
    **Curve.** As \(t\) goes from \(0\) to \(2\pi\) the point goes once counterclockwise around the closed curve through \((1, 0)\), \((0, 1)\), \((-1, 0)\), \((0, -1)\) (at \(t = 0, \frac\pi2, \pi, \frac{3\pi}{2}\)). The curve is simple, closed and piecewise smooth (\(\vb{r}' = \vb{0}\) only at the four cusps).

    **Derivatives.** \(x' = 3\cos^2 t\,(-\sin t) = -3\cos^2 t\sin t\), \(y' = 3\sin^2 t\cos t\).

    **Area formula.**

    \[
    x\,y' - y\,x' = \cos^3 t \cdot 3\sin^2 t\cos t - \sin^3 t\,(-3\cos^2 t\sin t) = 3\sin^2 t\cos^4 t + 3\sin^4 t\cos^2 t ,
    \]

    \[
    = 3\sin^2 t\cos^2 t\,(\cos^2 t + \sin^2 t) = 3\sin^2 t\cos^2 t = \frac34\sin^2 2t ,
    \]

    using \(\sin t\cos t = \frac12\sin 2t\).

    **Integrate.**

    \[
    A = \frac12\int_0^{2\pi} \frac34\sin^2 2t \dd t = \frac38\int_0^{2\pi} \frac{1 - \cos 4t}{2} \dd t = \frac38\Bigl[\frac t2 - \frac{\sin 4t}{8}\Bigr]_0^{2\pi} = \frac38 \cdot \pi = \frac{3\pi}{8} .
    \]

    \[
    \boxed{A = \frac{3\pi}{8} \approx 1.178}
    \]

    ![The hypocycloid (cos^3 t, sin^3 t) with cusps at (1, 0), (0, 1), (-1, 0), (0, -1) (red, counterclockwise) and the region it bounds (light blue).](../figures/17-review-ex34.svg){ .figure }

### Exercise 35

**Task.** For \(\vb{F} = \vb{r}/\norm{\vb{r}}\), \(\vb{r} = \ang{x, y}\), and the half-annulus \(R = \{(r, \theta) : 1 \le r \le 3,\ 0 \le \theta \le \pi\}\), find (a) the circulation on the boundary of \(R\) (counterclockwise) and (b) the outward flux across the boundary of \(R\).

??? success "Solution"
    **Hypotheses.** The boundary of \(R\) is one simple closed piecewise smooth curve (outer semicircle, segment, inner semicircle, segment); \(R\) is simply connected (the half-annulus does not surround the origin). \(\vb{F} = \ang{x/\rho, y/\rho}\) with \(\rho = \sqrt{x^2 + y^2}\) has continuous partial derivatives wherever \(\rho \neq 0\), in particular on an open set containing \(R\) (\(\rho \ge 1\) on \(R\)). So Green's Theorem applies.

    **Partial derivatives** (Quotient and Chain Rules, \(\partial\rho/\partial x = x/\rho\)):

    \[
    f_x = \frac{\rho - x \cdot \frac{x}{\rho}}{\rho^2} = \frac{\rho^2 - x^2}{\rho^3} = \frac{y^2}{\rho^3}, \qquad f_y = x \cdot \Bigl(-\frac{1}{\rho^2}\Bigr)\frac{y}{\rho} = -\frac{xy}{\rho^3} ,
    \]

    \[
    g_x = y \cdot \Bigl(-\frac{1}{\rho^2}\Bigr)\frac{x}{\rho} = -\frac{xy}{\rho^3}, \qquad g_y = \frac{\rho^2 - y^2}{\rho^3} = \frac{x^2}{\rho^3} .
    \]

    **(a) Circulation.** \(g_x - f_y = -\frac{xy}{\rho^3} + \frac{xy}{\rho^3} = 0\), so

    \[
    \text{circulation} = \iint_R 0 \dd A = 0 .
    \]

    (Also \(\vb{F} = \nabla\rho\), conservative away from the origin.)

    **(b) Outward flux.** \(f_x + g_y = \frac{y^2 + x^2}{\rho^3} = \frac{\rho^2}{\rho^3} = \frac1\rho\). In polar coordinates (\(\rho = r\), \(dA = r \dd r \dd\theta\)):

    \[
    \text{flux} = \iint_R \frac1r \dd A = \int_0^{\pi}\int_1^3 \frac1r \cdot r \dd r \dd\theta = \int_0^{\pi}\int_1^3 1 \dd r \dd\theta = \pi \cdot 2 = 2\pi .
    \]

    **Check on the boundary.** On the outer semicircle \(\vb{F}\) is the outward unit normal, so \(\vb{F} \cdot \vb{n} = 1\) and the flux is its length \(3\pi\). On the inner semicircle the normal pointing out of \(R\) points toward the origin, \(\vb{F} \cdot \vb{n} = -1\), flux \(-\pi\). On the two segments (\(y = 0\)) the outward normal is \(-\vb{j}\) and \(\vb{F} \cdot (-\vb{j}) = -y/\rho = 0\). Total \(3\pi - \pi + 0 = 2\pi\) \(\checkmark\).

    \[
    \boxed{\text{(a) circulation} = 0, \qquad \text{(b) outward flux} = 2\pi}
    \]

    ![The half-annulus 1 <= r <= 3, 0 <= theta <= pi (light blue), its boundary (red, counterclockwise, inner semicircle traveled clockwise) and the unit radial field r/|r| (blue, at 0.6 times its length).](../figures/17-review-ex35.svg){ .figure }

### Exercise 36

**Task.** For \(\vb{F} = \ang{-\sin y, x\cos y}\) and the square \(R = \{(x, y) : 0 \le x \le \pi/2,\ 0 \le y \le \pi/2\}\), find (a) the circulation on the boundary of \(R\) (counterclockwise) and (b) the outward flux across the boundary of \(R\).

??? success "Solution"
    **Hypotheses.** The boundary of the square is simple, closed, piecewise smooth, counterclockwise; \(R\) has no holes; \(f = -\sin y\) and \(g = x\cos y\) have continuous partial derivatives everywhere.

    **(a) Circulation.** \(g_x = \cos y\), \(f_y = -\cos y\), so \(g_x - f_y = 2\cos y\):

    \[
    \text{circulation} = \int_0^{\pi/2}\int_0^{\pi/2} 2\cos y \dd y \dd x = \int_0^{\pi/2} \bigl[2\sin y\bigr]_0^{\pi/2} \dd x = \int_0^{\pi/2} 2 \dd x = \pi .
    \]

    **(b) Outward flux.** \(f_x = 0\), \(g_y = -x\sin y\), so \(f_x + g_y = -x\sin y\):

    \[
    \text{flux} = \int_0^{\pi/2}\int_0^{\pi/2} (-x\sin y) \dd y \dd x = \int_0^{\pi/2} -x\bigl[-\cos y\bigr]_0^{\pi/2} \dd x = \int_0^{\pi/2} -x \cdot 1 \dd x = -\Bigl[\frac{x^2}{2}\Bigr]_0^{\pi/2} = -\frac{\pi^2}{8} .
    \]

    \[
    \boxed{\text{(a) circulation} = \pi, \qquad \text{(b) outward flux} = -\frac{\pi^2}{8} \approx -1.234}
    \]

### Exercise 37

**Task.** \(\vb{F} = \ang{ax + by, cx + dy}\) with constants \(a, b, c, d\). For what values is \(\vb{F}\) (a) conservative, (b) source free, (c) conservative and source free?

??? success "Solution"
    **Partial derivatives.** \(f = ax + by\), \(g = cx + dy\): \(f_x = a\), \(f_y = b\), \(g_x = c\), \(g_y = d\). These are constants, continuous on \(\R^2\), which is simply connected.

    **(a) Conservative.** The test is \(f_y = g_x\), that is, \(b = c\) (\(a\) and \(d\) arbitrary). Then a potential is \(\varphi = \frac a2 x^2 + bxy + \frac d2 y^2\) (check: \(\varphi_x = ax + by\), \(\varphi_y = bx + dy\) \(\checkmark\)).

    **(b) Source free.** \(\nabla \cdot \vb{F} = f_x + g_y = a + d = 0\), that is, \(d = -a\) (\(b\), \(c\) arbitrary).

    **(c) Both.** \(b = c\) and \(d = -a\): \(\vb{F} = \ang{ax + by, bx - ay}\).

    \[
    \boxed{\text{(a) } b = c \quad \text{(b) } a + d = 0 \quad \text{(c) } b = c \text{ and } a + d = 0}
    \]

### Method for Exercises 38–41

**Components** \(f, g, h\); **Divergence** \(f_x + g_y + h_z\); **Curl** \(\ang{h_y - g_z,\ f_z - h_x,\ g_x - f_y}\), each difference written out. The field is *source free* if the divergence is \(0\) everywhere and *irrotational* if the curl is \(\vb{0}\) everywhere.

### Exercise 38

**Task.** Compute the divergence and curl of \(\vb{F} = \ang{yz, xz, xy}\); is it source free or irrotational?

??? success "Solution"
    **Components.** \(f = yz\), \(g = xz\), \(h = xy\).

    **Divergence.** \(f_x = 0\), \(g_y = 0\), \(h_z = 0\) (each component does not contain the variable it is differentiated by), so \(\nabla \cdot \vb{F} = 0\).

    **Curl.**

    \[
    h_y - g_z = x - x = 0, \qquad f_z - h_x = y - y = 0, \qquad g_x - f_y = z - z = 0 .
    \]

    \[
    \boxed{\nabla \cdot \vb{F} = 0, \quad \nabla \times \vb{F} = \vb{0}: \text{ both source free and irrotational}}
    \]

    (Indeed \(\vb{F} = \nabla(xyz)\).)

### Exercise 39

**Task.** Compute the divergence and curl of \(\vb{F} = \vb{r}\norm{\vb{r}} = \ang{x, y, z}\sqrt{x^2 + y^2 + z^2}\); is it source free or irrotational?

??? success "Solution"
    **Components.** With \(\rho = \sqrt{x^2 + y^2 + z^2}\): \(f = x\rho\), \(g = y\rho\), \(h = z\rho\). Recall \(\frac{\partial\rho}{\partial x} = \frac x\rho\), \(\frac{\partial\rho}{\partial y} = \frac y\rho\), \(\frac{\partial\rho}{\partial z} = \frac z\rho\) (for \(\rho \neq 0\)).

    **Divergence** (Product Rule):

    \[
    f_x = \rho + x\cdot\frac{x}{\rho} = \rho + \frac{x^2}{\rho}, \qquad g_y = \rho + \frac{y^2}{\rho}, \qquad h_z = \rho + \frac{z^2}{\rho} ,
    \]

    \[
    \nabla \cdot \vb{F} = 3\rho + \frac{x^2 + y^2 + z^2}{\rho} = 3\rho + \frac{\rho^2}{\rho} = 4\rho .
    \]

    This agrees with the radial formula \((3 - p)/\norm{\vb{r}}^p\) for \(p = -1\). At the origin, \(f_x(0, 0, 0) = \lim_{x \to 0} \frac{x\norm{x} - 0}{x} = 0\), and the same for \(g_y\), \(h_z\), so \(\nabla \cdot \vb{F} = 4\rho\) holds there too.

    **Curl.**

    \[
    h_y - g_z = z\cdot\frac{y}{\rho} - y\cdot\frac{z}{\rho} = 0, \qquad f_z - h_x = x\cdot\frac{z}{\rho} - z\cdot\frac{x}{\rho} = 0, \qquad g_x - f_y = y\cdot\frac{x}{\rho} - x\cdot\frac{y}{\rho} = 0 .
    \]

    \[
    \boxed{\nabla \cdot \vb{F} = 4\norm{\vb{r}}, \quad \nabla \times \vb{F} = \vb{0}: \text{ irrotational, not source free}}
    \]

    (Indeed \(\vb{F} = \nabla\bigl(\frac13\norm{\vb{r}}^3\bigr)\).)

### Exercise 40

**Task.** Compute the divergence and curl of \(\vb{F} = \ang{\sin xy, \cos yz, \sin xz}\); is it source free or irrotational?

??? success "Solution"
    **Components.** \(f = \sin xy\), \(g = \cos yz\), \(h = \sin xz\).

    **Divergence** (Chain Rule):

    \[
    f_x = y\cos xy, \qquad g_y = -z\sin yz, \qquad h_z = x\cos xz ,
    \]

    \[
    \nabla \cdot \vb{F} = y\cos xy - z\sin yz + x\cos xz .
    \]

    **Curl.** The needed partial derivatives are \(h_y = 0\), \(g_z = -y\sin yz\), \(f_z = 0\), \(h_x = z\cos xz\), \(g_x = 0\), \(f_y = x\cos xy\):

    \[
    \begin{aligned}
    h_y - g_z &= 0 - (-y\sin yz) = y\sin yz, \\
    f_z - h_x &= 0 - z\cos xz = -z\cos xz, \\
    g_x - f_y &= 0 - x\cos xy = -x\cos xy .
    \end{aligned}
    \]

    \[
    \boxed{\begin{gathered} \nabla \cdot \vb{F} = y\cos xy - z\sin yz + x\cos xz, \quad \nabla \times \vb{F} = \ang{y\sin yz,\ -z\cos xz,\ -x\cos xy} \\ \text{neither source free nor irrotational} \end{gathered}}
    \]

    (For example at \((0, 1, 0)\) the divergence is \(1\), and at \((1, 0, 0)\) the curl is \(\ang{0, 0, -1}\).)

### Exercise 41

**Task.** Compute the divergence and curl of \(\vb{F} = \ang{2xy + z^4, x^2, 4xz^3}\); is it source free or irrotational?

??? success "Solution"
    **Components.** \(f = 2xy + z^4\), \(g = x^2\), \(h = 4xz^3\).

    **Divergence.** \(f_x = 2y\), \(g_y = 0\), \(h_z = 12xz^2\), so \(\nabla \cdot \vb{F} = 2y + 12xz^2\).

    **Curl.**

    \[
    h_y - g_z = 0 - 0 = 0, \qquad f_z - h_x = 4z^3 - 4z^3 = 0, \qquad g_x - f_y = 2x - 2x = 0 .
    \]

    \[
    \boxed{\nabla \cdot \vb{F} = 2y + 12xz^2, \quad \nabla \times \vb{F} = \vb{0}: \text{ irrotational, not source free}}
    \]

    (A potential is \(x^2 y + xz^4\): its gradient is \(\ang{2xy + z^4, x^2, 4xz^3}\) \(\checkmark\).)

### Exercise 42

**Task.** Prove that \(\nabla\Bigl(\dfrac{1}{\norm{\vb{r}}^4}\Bigr) = -\dfrac{4\vb{r}}{\norm{\vb{r}}^6}\) and use it to prove that \(\nabla \cdot \nabla\Bigl(\dfrac{1}{\norm{\vb{r}}^4}\Bigr) = \dfrac{12}{\norm{\vb{r}}^6}\), where \(\vb{r} = \ang{x, y, z}\).

??? success "Solution"
    Throughout, \(\vb{r} \neq \vb{0}\) and \(\rho = \norm{\vb{r}}\), so \(\rho^2 = x^2 + y^2 + z^2\).

    **Gradient.** Write \(\frac{1}{\rho^4} = (x^2 + y^2 + z^2)^{-2}\). By the Chain Rule,

    \[
    \frac{\partial}{\partial x}(x^2 + y^2 + z^2)^{-2} = -2(x^2 + y^2 + z^2)^{-3} \cdot 2x = -\frac{4x}{\rho^6} ,
    \]

    and in the same way the \(y\)- and \(z\)-derivatives are \(-\frac{4y}{\rho^6}\) and \(-\frac{4z}{\rho^6}\) (the formula is symmetric in \(x, y, z\)). So

    \[
    \nabla\Bigl(\frac{1}{\rho^4}\Bigr) = -\frac{4}{\rho^6}\ang{x, y, z} = -\frac{4\vb{r}}{\rho^6} . \qquad \blacksquare
    \]

    **Divergence of this gradient.** The components are \(f = -4x\rho^{-6}\), \(g = -4y\rho^{-6}\), \(h = -4z\rho^{-6}\). By the Product Rule and \(\frac{\partial}{\partial x}\rho^{-6} = -6\rho^{-7}\cdot\frac{x}{\rho} = -6x\rho^{-8}\):

    \[
    f_x = -4\bigl(\rho^{-6} + x \cdot (-6x\rho^{-8})\bigr) = -4\rho^{-6} + 24x^2\rho^{-8} ,
    \]

    \[
    g_y = -4\rho^{-6} + 24y^2\rho^{-8}, \qquad h_z = -4\rho^{-6} + 24z^2\rho^{-8} .
    \]

    Adding,

    \[
    \nabla \cdot \nabla\Bigl(\frac{1}{\rho^4}\Bigr) = -12\rho^{-6} + 24(x^2 + y^2 + z^2)\rho^{-8} = -12\rho^{-6} + 24\rho^2\rho^{-8} = -12\rho^{-6} + 24\rho^{-6} = \frac{12}{\rho^6} . \qquad \blacksquare
    \]

    \[
    \boxed{\nabla\frac{1}{\norm{\vb{r}}^4} = -\frac{4\vb{r}}{\norm{\vb{r}}^6}, \qquad \nabla \cdot \nabla\frac{1}{\norm{\vb{r}}^4} = \frac{12}{\norm{\vb{r}}^6}}
    \]

    (Check with the radial formula: \(\nabla \cdot \frac{\vb{r}}{\rho^6} = \frac{3 - 6}{\rho^6} = -\frac{3}{\rho^6}\), and \(-4 \cdot (-3) = 12\) \(\checkmark\).)

### Exercise 43

**Task.** For \(\vb{F} = \ang{z, x, -y}\): (a) find the scalar component of \(\nabla \times \vb{F}\) in the direction \(\vb{n} = \ang{1, 0, 0}\); (b) in the direction \(\vb{n} = \ang{0, -1/\sqrt2, 1/\sqrt2}\); (c) in the direction of what unit vector \(\vb{n}\) is this scalar component largest?

??? success "Solution"
    **Curl.** \(f = z\), \(g = x\), \(h = -y\):

    \[
    \nabla \times \vb{F} = \ang{h_y - g_z,\ f_z - h_x,\ g_x - f_y} = \ang{-1 - 0,\ 1 - 0,\ 1 - 0} = \ang{-1, 1, 1} ,
    \]

    the same vector at every point.

    **(a)** \(\vb{n} = \ang{1, 0, 0}\) is a unit vector, so the scalar component is

    \[
    (\nabla \times \vb{F}) \cdot \vb{n} = -1 \cdot 1 + 1 \cdot 0 + 1 \cdot 0 = -1 .
    \]

    **(b)** \(\norm{\vb{n}} = \sqrt{0 + \frac12 + \frac12} = 1\), so

    \[
    (\nabla \times \vb{F}) \cdot \vb{n} = 0 - \frac{1}{\sqrt2} + \frac{1}{\sqrt2} = 0 .
    \]

    **(c)** For a unit vector \(\vb{n}\), \((\nabla \times \vb{F}) \cdot \vb{n} = \norm{\nabla \times \vb{F}}\cos\theta\), where \(\theta\) is the angle between them. This is largest when \(\cos\theta = 1\), that is, when \(\vb{n}\) points along \(\nabla \times \vb{F}\):

    \[
    \vb{n} = \frac{\ang{-1, 1, 1}}{\sqrt{1 + 1 + 1}} = \ang{-\frac{1}{\sqrt3}, \frac{1}{\sqrt3}, \frac{1}{\sqrt3}}, \qquad \text{largest value } \norm{\nabla \times \vb{F}} = \sqrt3 .
    \]

    \[
    \boxed{\text{(a) } -1 \quad \text{(b) } 0 \quad \text{(c) } \vb{n} = \tfrac{1}{\sqrt3}\ang{-1, 1, 1} \text{ (maximum } \sqrt3)}
    \]

### Exercise 44

**Task.** \(\vb{F} = \ang{0, 2x, 0}\); a paddle wheel is located on the \(y\)-axis with its axis along the unit vector \(\vb{n}\). How fast does it spin if (a) \(\vb{n} = \ang{1, 0, 0}\), (b) \(\vb{n} = \ang{0, 0, 1}\)? (c) For what direction \(\vb{n}\) does it spin fastest?

??? success "Solution"
    **Curl.** \(f = 0\), \(g = 2x\), \(h = 0\):

    \[
    \nabla \times \vb{F} = \ang{h_y - g_z,\ f_z - h_x,\ g_x - f_y} = \ang{0 - 0,\ 0 - 0,\ 2 - 0} = \ang{0, 0, 2} ,
    \]

    the same at every point, in particular on the \(y\)-axis.

    **Spin rule** (box "Divergence and curl"): the paddle wheel turns with angular speed \(\frac12 \lvert (\nabla \times \vb{F}) \cdot \vb{n} \rvert\) (radians per unit time), counterclockwise seen from the tip of \(\vb{n}\) when the dot product is positive.

    **(a)** \((\nabla \times \vb{F}) \cdot \ang{1, 0, 0} = 0\): the wheel does not spin.

    **(b)** \((\nabla \times \vb{F}) \cdot \ang{0, 0, 1} = 2\): angular speed \(\frac12 \cdot 2 = 1\) radian per unit time, counterclockwise seen from above. That is \(\frac{1}{2\pi} \approx 0.16\) revolution per unit time.

    **(c)** The dot product is largest in absolute value when \(\vb{n}\) is parallel to \(\nabla \times \vb{F} = \ang{0, 0, 2}\), that is, \(\vb{n} = \ang{0, 0, 1}\) (with \(\vb{n} = \ang{0, 0, -1}\) the wheel spins equally fast, the same physical motion seen from below).

    \[
    \boxed{\text{(a) no spin} \quad \text{(b) angular speed } 1 \quad \text{(c) } \vb{n} = \ang{0, 0, 1} \text{ (vertical axis)}}
    \]

### Method for Exercises 45–48

Surface area is \(\iint_S 1 \dd S\). For a sphere we use \(\norm{\vb{t}_u \times \vb{t}_v} = a^2\sin u\); for a graph \(z = s(x, y)\) we use the area factor \(\sqrt{s_x^2 + s_y^2 + 1}\) over the shadow \(R\) in the \(xy\)-plane (box "Surface integrals and surface area").

### Exercise 45

**Task.** Use a surface integral to find the area of the hemisphere \(x^2 + y^2 + z^2 = 9\), \(z \ge 0\).

??? success "Solution"
    **Parameterization.** \(\vb{r}(u, v) = \ang{3\sin u\cos v, 3\sin u\sin v, 3\cos u}\), \(0 \le u \le \pi/2\), \(0 \le v \le 2\pi\). Check: \(x^2 + y^2 + z^2 = 9\sin^2 u(\cos^2 v + \sin^2 v) + 9\cos^2 u = 9\), and \(z = 3\cos u \ge 0\) exactly for \(0 \le u \le \pi/2\) \(\checkmark\).

    **Normal vector.** \(\vb{t}_u = \ang{3\cos u\cos v, 3\cos u\sin v, -3\sin u}\), \(\vb{t}_v = \ang{-3\sin u\sin v, 3\sin u\cos v, 0}\):

    \[
    \begin{aligned}
    \vb{t}_u \times \vb{t}_v &= \bigl\langle (3\cos u\sin v)(0) - (-3\sin u)(3\sin u\cos v),\ (-3\sin u)(-3\sin u\sin v) - (3\cos u\cos v)(0), \\
    &\qquad (3\cos u\cos v)(3\sin u\cos v) - (3\cos u\sin v)(-3\sin u\sin v) \bigr\rangle \\
    &= \ang{9\sin^2 u\cos v,\ 9\sin^2 u\sin v,\ 9\sin u\cos u} ,
    \end{aligned}
    \]

    \[
    \norm{\vb{t}_u \times \vb{t}_v} = 9\sin u\sqrt{\sin^2 u\cos^2 v + \sin^2 u\sin^2 v + \cos^2 u} = 9\sin u \quad (\sin u \ge 0) .
    \]

    **Integral.**

    \[
    A = \int_0^{2\pi}\int_0^{\pi/2} 9\sin u \dd u \dd v = 2\pi \cdot 9\bigl[-\cos u\bigr]_0^{\pi/2} = 2\pi \cdot 9 \cdot (0 + 1) = 18\pi .
    \]

    \[
    \boxed{A = 18\pi \approx 56.55}
    \]

    This is half of \(4\pi \cdot 3^2 = 36\pi\) \(\checkmark\).

    ![The hemisphere x^2 + y^2 + z^2 = 9, z >= 0 (blue).](../figures/17-review-ex45.svg){ .figure }

### Exercise 46

**Task.** Use a surface integral to find the area of the frustum of the cone \(z^2 = x^2 + y^2\), \(2 \le z \le 4\) (without the bases).

??? success "Solution"
    **Surface.** For \(z \ge 0\) the cone is the graph \(z = s(x, y) = \sqrt{x^2 + y^2}\). The condition \(2 \le z \le 4\) means \(2 \le \sqrt{x^2 + y^2} \le 4\), so the shadow \(R\) is the annulus \(2 \le r \le 4\) in the \(xy\)-plane.

    **Partial derivatives.** \(s_x = \dfrac{x}{\sqrt{x^2 + y^2}}\), \(s_y = \dfrac{y}{\sqrt{x^2 + y^2}}\) (continuous on \(R\), which avoids the origin).

    **Area factor.**

    \[
    \sqrt{s_x^2 + s_y^2 + 1} = \sqrt{\frac{x^2 + y^2}{x^2 + y^2} + 1} = \sqrt2 .
    \]

    **Integral.** The area of the annulus is \(\pi(4^2 - 2^2) = 12\pi\), so

    \[
    A = \iint_R \sqrt2 \dd A = \sqrt2 \cdot 12\pi = 12\sqrt2\,\pi .
    \]

    \[
    \boxed{A = 12\sqrt2\,\pi \approx 53.31}
    \]

    ![The frustum of the cone z^2 = x^2 + y^2 between z = 2 and z = 4 (blue), without its two circular bases.](../figures/17-review-ex46.svg){ .figure }

### Exercise 47

**Task.** Use a surface integral to find the area of the plane \(z = 6 - x - y\) above the square \(\norm{x} \le 1\), \(\norm{y} \le 1\).

??? success "Solution"
    **Partial derivatives.** \(s(x, y) = 6 - x - y\): \(s_x = -1\), \(s_y = -1\).

    **Area factor.** \(\sqrt{(-1)^2 + (-1)^2 + 1} = \sqrt3\).

    **Integral.** The square \(R\) has side 2, area 4:

    \[
    A = \iint_R \sqrt3 \dd A = 4\sqrt3 .
    \]

    \[
    \boxed{A = 4\sqrt3 \approx 6.93}
    \]

    ![The part of the plane z = 6 - x - y above the square |x| <= 1, |y| <= 1 (blue) and the square itself in the xy-plane (black).](../figures/17-review-ex47.svg){ .figure }

### Exercise 48

**Task.** Use a surface integral to find the area of the surface \(f(x, y) = \sqrt2\,xy\) above the polar region \(\{(r, \theta) : 0 \le r \le 2,\ 0 \le \theta \le 2\pi\}\).

??? success "Solution"
    **Partial derivatives.** \(f_x = \sqrt2\,y\), \(f_y = \sqrt2\,x\).

    **Area factor.**

    \[
    \sqrt{f_x^2 + f_y^2 + 1} = \sqrt{2y^2 + 2x^2 + 1} = \sqrt{1 + 2r^2} .
    \]

    **Integral** in polar coordinates (\(dA = r \dd r \dd\theta\)):

    \[
    A = \int_0^{2\pi}\int_0^2 \sqrt{1 + 2r^2}\, r \dd r \dd\theta .
    \]

    Substitute \(w = 1 + 2r^2\), \(dw = 4r \dd r\), so \(r \dd r = \frac14 dw\); \(r = 0 \Rightarrow w = 1\), \(r = 2 \Rightarrow w = 9\):

    \[
    \int_0^2 \sqrt{1 + 2r^2}\, r \dd r = \frac14\int_1^9 w^{1/2} \dd w = \frac14 \cdot \frac23\Bigl[w^{3/2}\Bigr]_1^9 = \frac16(27 - 1) = \frac{13}{3} .
    \]

    Then \(A = 2\pi \cdot \frac{13}{3}\).

    \[
    \boxed{A = \frac{26\pi}{3} \approx 27.23}
    \]

    ![The saddle surface z = sqrt(2) x y above the disk of radius 2 (blue).](../figures/17-review-ex48.svg){ .figure }

### Exercise 49

**Task.** Evaluate \(\iint_S (1 + yz) \dd S\), where \(S\) is the part of the plane \(x + y + z = 2\) in the first octant.

??? success "Solution"
    **Surface.** \(S\) is the graph \(z = s(x, y) = 2 - x - y\) over the triangle \(R\): \(x \ge 0\), \(y \ge 0\), \(x + y \le 2\) (where \(z \ge 0\)). Its vertices are \((2, 0, 0)\), \((0, 2, 0)\), \((0, 0, 2)\).

    **Area factor.** \(s_x = s_y = -1\), so \(\sqrt{1 + 1 + 1} = \sqrt3\).

    **Integrand on S.** \(1 + yz = 1 + y(2 - x - y) = 1 + 2y - xy - y^2\).

    **Integral.**

    \[
    \iint_S (1 + yz) \dd S = \sqrt3\int_0^2\int_0^{2 - y} (1 + 2y - xy - y^2) \dd x \dd y .
    \]

    *Inner integral* (\(y\) constant, \(x\) from 0 to \(2 - y\)):

    \[
    \int_0^{2 - y} (1 + 2y - y^2 - xy) \dd x = (1 + 2y - y^2)(2 - y) - \frac{y(2 - y)^2}{2} .
    \]

    Multiplying out: \((1 + 2y - y^2)(2 - y) = 2 - y + 4y - 2y^2 - 2y^2 + y^3 = 2 + 3y - 4y^2 + y^3\), and \(\frac{y(4 - 4y + y^2)}{2} = 2y - 2y^2 + \frac{y^3}{2}\). The difference is

    \[
    2 + y - 2y^2 + \frac{y^3}{2} .
    \]

    *Outer integral:*

    \[
    \int_0^2 \Bigl(2 + y - 2y^2 + \frac{y^3}{2}\Bigr) \dd y = \Bigl[2y + \frac{y^2}{2} - \frac{2y^3}{3} + \frac{y^4}{8}\Bigr]_0^2 = 4 + 2 - \frac{16}{3} + 2 = \frac{8}{3} .
    \]

    \[
    \boxed{\iint_S (1 + yz) \dd S = \frac{8\sqrt3}{3} \approx 4.62}
    \]

    ![The triangle of the plane x + y + z = 2 in the first octant (blue), with vertices (2, 0, 0), (0, 2, 0), (0, 0, 2).](../figures/17-review-ex49.svg){ .figure }

### Exercise 50

**Task.** Evaluate \(\iint_S \ang{0, y, z} \cdot \vb{n} \dd S\), where \(S\) is the curved surface of the cylinder \(y^2 + z^2 = a^2\), \(\norm{x} \le 8\), with outward normal.

??? success "Solution"
    **Orientation.** The cylinder has axis along the \(x\)-axis. Its outward unit normal points away from the axis: \(\vb{n} = \dfrac{\ang{0, y, z}}{a}\) (unit, since \(y^2 + z^2 = a^2\)).

    **Field on S.** \(\ang{0, y, z} \cdot \vb{n} = \dfrac{y^2 + z^2}{a} = \dfrac{a^2}{a} = a\), constant.

    **Integral.** The curved surface has radius \(a\) and length 16 (from \(x = -8\) to \(x = 8\)), area \(2\pi a \cdot 16 = 32\pi a\). Therefore

    \[
    \iint_S \ang{0, y, z} \cdot \vb{n} \dd S = a \cdot 32\pi a = 32\pi a^2 .
    \]

    **Check with a parameterization.** \(\vb{r}(u, v) = \ang{v, a\cos u, a\sin u}\), \(0 \le u \le 2\pi\), \(-8 \le v \le 8\); \(\vb{t}_u = \ang{0, -a\sin u, a\cos u}\), \(\vb{t}_v = \ang{1, 0, 0}\), 

    \[
    \vb{t}_u \times \vb{t}_v = \ang{(-a\sin u)(0) - (a\cos u)(0),\ (a\cos u)(1) - 0,\ 0 - (-a\sin u)(1)} = \ang{0, a\cos u, a\sin u}
    \]

    (outward). Then \(\ang{0, a\cos u, a\sin u} \cdot \ang{0, a\cos u, a\sin u} = a^2\), and \(\int_{-8}^{8}\int_0^{2\pi} a^2 \dd u \dd v = 32\pi a^2\) \(\checkmark\).

    \[
    \boxed{\iint_S \ang{0, y, z} \cdot \vb{n} \dd S = 32\pi a^2}
    \]

    ![The cylinder y^2 + z^2 = a^2 for -8 <= x <= 8 (blue, drawn for a = 2; the axes use different scales) with outward normals (red).](../figures/17-review-ex50.svg){ .figure }

### Exercise 51

**Task.** Evaluate \(\iint_S (x - y + z) \dd S\), where \(S\) is the entire surface of the hemisphere \(x^2 + y^2 + z^2 = 4\), \(z \ge 0\), including its base.

??? success "Solution"
    **Two pieces.** \(S\) is the curved hemisphere \(S_1\) together with the base disk \(S_2\): \(x^2 + y^2 \le 4\), \(z = 0\).

    **Piece \(S_1\).** \(\vb{r}(u, v) = \ang{2\sin u\cos v, 2\sin u\sin v, 2\cos u}\), \(0 \le u \le \pi/2\), \(0 \le v \le 2\pi\), with \(\norm{\vb{t}_u \times \vb{t}_v} = 4\sin u\) (sphere formula with \(a = 2\), computed in Exercise 45 for \(a = 3\)). The integrand is

    \[
    x - y + z = 2\sin u\cos v - 2\sin u\sin v + 2\cos u ,
    \]

    so

    \[
    \iint_{S_1} (x - y + z) \dd S = \int_0^{2\pi}\int_0^{\pi/2} (2\sin u\cos v - 2\sin u\sin v + 2\cos u)\, 4\sin u \dd u \dd v .
    \]

    The \(v\)-integral of the first two terms contains \(\int_0^{2\pi}\cos v \dd v = 0\) and \(\int_0^{2\pi}\sin v \dd v = 0\), so they give \(0\). The last term:

    \[
    \int_0^{2\pi}\int_0^{\pi/2} 8\cos u\sin u \dd u \dd v = 2\pi \cdot 8\Bigl[\frac{\sin^2 u}{2}\Bigr]_0^{\pi/2} = 2\pi \cdot 8 \cdot \frac12 = 8\pi .
    \]

    **Piece \(S_2\).** On the flat disk \(z = 0\) and \(dS = dA\). The integrand is \(x - y\), and the disk is symmetric under \(x \to -x\) and \(y \to -y\), so \(\iint_{S_2} x \dd A = \iint_{S_2} y \dd A = 0\) and the integral over \(S_2\) is \(0\). (In polar coordinates: \(\int_0^{2\pi}\int_0^2 (r\cos\theta - r\sin\theta)\, r \dd r \dd\theta = \frac83\bigl[\sin\theta + \cos\theta\bigr]_0^{2\pi} = 0\).)

    \[
    \boxed{\iint_S (x - y + z) \dd S = 8\pi + 0 = 8\pi \approx 25.13}
    \]

### Exercise 52

**Task.** Find the outward flux of \(\vb{F} = \ang{x, y, z}\) across the curved surface of the cylinder \(x^2 + y^2 = 1\), \(\norm{z} \le 8\).

??? success "Solution"
    **Orientation.** The outward unit normal of the cylinder \(x^2 + y^2 = 1\) is \(\vb{n} = \ang{x, y, 0}\) (unit since \(x^2 + y^2 = 1\)).

    **Field on S.** \(\vb{F} \cdot \vb{n} = x^2 + y^2 + 0 = 1\), constant.

    **Integral.** The curved surface has radius 1 and height 16: area \(2\pi \cdot 1 \cdot 16 = 32\pi\). So

    \[
    \boxed{\iint_S \vb{F} \cdot \vb{n} \dd S = 1 \cdot 32\pi = 32\pi \approx 100.53}
    \]

    (The \(z\)-component of \(\vb{F}\) runs along the surface and carries no flux through it.)

### Exercise 53

**Task.** Find the outward flux of \(\vb{F} = \vb{r}/\norm{\vb{r}}\), \(\vb{r} = \ang{x, y, z}\), across the sphere of radius \(a\) centered at the origin.

??? success "Solution"
    **Orientation.** On the sphere the outward unit normal is \(\vb{n} = \vb{r}/a\), and \(\norm{\vb{r}} = a\).

    **Field on S.** \(\vb{F} \cdot \vb{n} = \dfrac{\vb{r}}{a} \cdot \dfrac{\vb{r}}{a} = \dfrac{\norm{\vb{r}}^2}{a^2} = 1\).

    **Integral.** \(\iint_S 1 \dd S\) is the area \(4\pi a^2\):

    \[
    \boxed{\iint_S \vb{F} \cdot \vb{n} \dd S = 4\pi a^2}
    \]

### Exercise 54

**Task.** Find the area of the paraboloid \(z = x^2 + y^2\), \(0 \le z \le 4\), in three ways: (a) with the explicit description; (b) with \(\vb{r} = \ang{v\cos u, v\sin u, v^2}\); (c) with \(\vb{r} = \ang{\sqrt v\cos u, \sqrt v\sin u, v}\).

??? success "Solution"
    **(a) Explicit description.** \(z = s(x, y) = x^2 + y^2\); \(0 \le z \le 4\) means \(x^2 + y^2 \le 4\), so the shadow \(R\) is the disk of radius 2. \(s_x = 2x\), \(s_y = 2y\), area factor \(\sqrt{4x^2 + 4y^2 + 1} = \sqrt{1 + 4r^2}\):

    \[
    A = \int_0^{2\pi}\int_0^2 \sqrt{1 + 4r^2}\, r \dd r \dd\theta .
    \]

    Substitute \(w = 1 + 4r^2\), \(dw = 8r \dd r\), \(r \dd r = \frac18 dw\); \(r = 0 \Rightarrow w = 1\), \(r = 2 \Rightarrow w = 17\):

    \[
    \int_0^2 \sqrt{1 + 4r^2}\, r \dd r = \frac18 \cdot \frac23\Bigl[w^{3/2}\Bigr]_1^{17} = \frac{17\sqrt{17} - 1}{12}, \qquad A = 2\pi \cdot \frac{17\sqrt{17} - 1}{12} = \frac{\pi}{6}\bigl(17\sqrt{17} - 1\bigr) .
    \]

    **(b) \(\vb{r}(u, v) = \ang{v\cos u, v\sin u, v^2}\).** Check: \(x^2 + y^2 = v^2 = z\) \(\checkmark\); \(0 \le z \le 4\) gives \(0 \le v \le 2\), and \(0 \le u \le 2\pi\).

    \[
    \vb{t}_u = \ang{-v\sin u, v\cos u, 0}, \qquad \vb{t}_v = \ang{\cos u, \sin u, 2v} ,
    \]

    \[
    \begin{aligned}
    \vb{t}_u \times \vb{t}_v &= \bigl\langle (v\cos u)(2v) - 0 \cdot \sin u,\ 0 \cdot \cos u - (-v\sin u)(2v),\ (-v\sin u)\sin u - (v\cos u)\cos u \bigr\rangle \\
    &= \ang{2v^2\cos u,\ 2v^2\sin u,\ -v} ,
    \end{aligned}
    \]

    \[
    \norm{\vb{t}_u \times \vb{t}_v} = \sqrt{4v^4 + v^2} = v\sqrt{4v^2 + 1} \quad (v \ge 0) .
    \]

    \[
    A = \int_0^{2\pi}\int_0^2 v\sqrt{1 + 4v^2} \dd v \dd u ,
    \]

    the same integral as in (a) with \(v\) in place of \(r\): \(A = \frac{\pi}{6}(17\sqrt{17} - 1)\).

    **(c) \(\vb{r}(u, v) = \ang{\sqrt v\cos u, \sqrt v\sin u, v}\).** Check: \(x^2 + y^2 = v = z\) \(\checkmark\); \(0 \le v \le 4\), \(0 \le u \le 2\pi\). For \(v > 0\):

    \[
    \vb{t}_u = \ang{-\sqrt v\sin u, \sqrt v\cos u, 0}, \qquad \vb{t}_v = \ang{\frac{\cos u}{2\sqrt v}, \frac{\sin u}{2\sqrt v}, 1} ,
    \]

    \[
    \begin{aligned}
    \vb{t}_u \times \vb{t}_v &= \Bigl\langle (\sqrt v\cos u)(1) - 0,\ 0 - (-\sqrt v\sin u)(1),\ (-\sqrt v\sin u)\frac{\sin u}{2\sqrt v} - (\sqrt v\cos u)\frac{\cos u}{2\sqrt v} \Bigr\rangle \\
    &= \ang{\sqrt v\cos u,\ \sqrt v\sin u,\ -\tfrac12} ,
    \end{aligned}
    \]

    \[
    \norm{\vb{t}_u \times \vb{t}_v} = \sqrt{v + \tfrac14} = \tfrac12\sqrt{4v + 1} .
    \]

    (\(\vb{t}_v\) is not defined at \(v = 0\), the single point at the bottom; the integrand stays bounded, so this does not affect the integral.)

    \[
    A = \int_0^{2\pi}\int_0^4 \tfrac12\sqrt{4v + 1} \dd v \dd u = \pi\int_0^4 \sqrt{4v + 1} \dd v .
    \]

    Substitute \(w = 4v + 1\), \(dw = 4 \dd v\); \(v = 0 \Rightarrow w = 1\), \(v = 4 \Rightarrow w = 17\):

    \[
    A = \pi \cdot \frac14 \cdot \frac23\Bigl[w^{3/2}\Bigr]_1^{17} = \frac{\pi}{6}\bigl(17\sqrt{17} - 1\bigr) .
    \]

    \[
    \boxed{A = \frac{\pi}{6}\bigl(17\sqrt{17} - 1\bigr) \approx 36.18 \text{ (all three ways)}}
    \]

    ![The paraboloid z = x^2 + y^2 for 0 <= z <= 4 (blue); its rim is the circle of radius 2 at height 4.](../figures/17-review-ex54.svg){ .figure }

### Exercise 55

**Task.** \(S\) is the hemisphere \(x^2 + y^2 + z^2 = a^2\), \(z \ge 0\), and \(T\) the paraboloid \(z = a - (x^2 + y^2)/a\), \(z \ge 0\) (\(a > 0\)), both with outward normals. (a) Verify that \(S\) and \(T\) have the same base \(x^2 + y^2 \le a^2\) and the same high point \((0, 0, a)\). (b) Which has the greater area? (c) Show that the flux of \(\vb{F} = \ang{x, y, z}\) across \(S\) is \(2\pi a^3\). (d) Show that the flux of \(\vb{F} = \ang{x, y, z}\) across \(T\) is \(3\pi a^3/2\).

??? success "Solution"
    **(a)** *Hemisphere:* \(z = \sqrt{a^2 - x^2 - y^2}\) is real and \(\ge 0\) exactly when \(x^2 + y^2 \le a^2\), and it is largest, \(z = a\), at \(x = y = 0\).

    *Paraboloid:* \(z \ge 0\) means \(a - \frac{x^2 + y^2}{a} \ge 0\), that is, \(x^2 + y^2 \le a^2\) (multiply by \(a > 0\)). The term \(-(x^2 + y^2)/a\) is \(\le 0\) and equals \(0\) only at the origin, so the highest value is \(z = a\) at \((0, 0)\).

    Both surfaces sit over the disk \(x^2 + y^2 \le a^2\), meet the \(xy\)-plane in the circle \(x^2 + y^2 = a^2\), and reach the same high point \((0, 0, a)\). \(\checkmark\)

    **(b) Areas.** *Hemisphere:* half the sphere, \(A_S = \frac12 \cdot 4\pi a^2 = 2\pi a^2\).

    *Paraboloid:* \(s = a - \frac{x^2 + y^2}{a}\), \(s_x = -\frac{2x}{a}\), \(s_y = -\frac{2y}{a}\), area factor \(\sqrt{1 + \frac{4r^2}{a^2}}\):

    \[
    A_T = \int_0^{2\pi}\int_0^a \sqrt{1 + \frac{4r^2}{a^2}}\, r \dd r \dd\theta .
    \]

    Substitute \(w = 1 + \frac{4r^2}{a^2}\), \(dw = \frac{8r}{a^2} \dd r\), \(r \dd r = \frac{a^2}{8} dw\); \(r = 0 \Rightarrow w = 1\), \(r = a \Rightarrow w = 5\):

    \[
    A_T = 2\pi \cdot \frac{a^2}{8} \cdot \frac23\Bigl[w^{3/2}\Bigr]_1^5 = \frac{\pi a^2}{6}\bigl(5\sqrt5 - 1\bigr) \approx 1.697\,\pi a^2 .
    \]

    Since \(5\sqrt5 - 1 \approx 10.18 < 12\), \(A_T < 2\pi a^2 = A_S\).

    \[
    \boxed{\text{The hemisphere has the greater area: } 2\pi a^2 > \tfrac{\pi a^2}{6}(5\sqrt5 - 1)}
    \]

    **(c) Flux across S.** Outward normal \(\vb{n} = \vb{r}/a\); on \(S\), \(\vb{F} \cdot \vb{n} = \vb{r} \cdot \vb{r}/a = a^2/a = a\), constant. Flux \(= a \cdot A_S = a \cdot 2\pi a^2\):

    \[
    \boxed{\iint_S \vb{F} \cdot \vb{n} \dd S = 2\pi a^3}
    \]

    **(d) Flux across T.** The outward normal of the cap points up (its \(z\)-component is positive), so

    \[
    \vb{n} \dd S = \ang{-s_x, -s_y, 1} \dd A = \ang{\frac{2x}{a}, \frac{2y}{a}, 1} \dd A .
    \]

    On \(T\),

    \[
    \vb{F} \cdot \ang{\frac{2x}{a}, \frac{2y}{a}, 1} = \frac{2x^2}{a} + \frac{2y^2}{a} + z = \frac{2r^2}{a} + a - \frac{r^2}{a} = a + \frac{r^2}{a} .
    \]

    \[
    \iint_T \vb{F} \cdot \vb{n} \dd S = \int_0^{2\pi}\int_0^a \Bigl(a + \frac{r^2}{a}\Bigr) r \dd r \dd\theta = 2\pi\Bigl[\frac{a r^2}{2} + \frac{r^4}{4a}\Bigr]_0^a = 2\pi\Bigl(\frac{a^3}{2} + \frac{a^3}{4}\Bigr) = \frac{3\pi a^3}{2} .
    \]

    \[
    \boxed{\iint_T \vb{F} \cdot \vb{n} \dd S = \frac{3\pi a^3}{2}}
    \]

    **Check with the Divergence Theorem.** \(\nabla \cdot \vb{F} = 3\). Close each surface with the base disk \(B\); on \(B\) the outward normal is \(-\vb{k}\) and \(\vb{F} \cdot (-\vb{k}) = -z = 0\), so the base carries no flux. The volume under \(S\) is \(\frac23\pi a^3\), giving \(3 \cdot \frac23\pi a^3 = 2\pi a^3\) \(\checkmark\). The volume under \(T\) is \(\int_0^{2\pi}\int_0^a (a - \frac{r^2}{a}) r \dd r \dd\theta = 2\pi(\frac{a^3}{2} - \frac{a^3}{4}) = \frac{\pi a^3}{2}\), giving \(3 \cdot \frac{\pi a^3}{2} = \frac{3\pi a^3}{2}\) \(\checkmark\).

    ![Cross-sections in the xz-plane (drawn for a = 1): the hemisphere S (blue) and the paraboloid T (red) share the base from (-a, 0) to (a, 0) and the high point (0, a).](../figures/17-review-ex55.svg){ .figure }

### Exercise 56

**Task.** For the ellipsoid \(x^2/a^2 + y^2/b^2 + z^2/c^2 = 1\) (\(a, b, c > 0\)): (a) show that it is described by \(\vb{r}(u, v) = \ang{a\cos u\sin v, b\sin u\sin v, c\cos v}\), \(0 \le u \le 2\pi\), \(0 \le v \le \pi\); (b) write an integral for its surface area.

??? success "Solution"
    **(a) The points lie on the ellipsoid.** With \(x = a\cos u\sin v\), \(y = b\sin u\sin v\), \(z = c\cos v\):

    \[
    \begin{aligned}
    \frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2} &= \cos^2 u\sin^2 v + \sin^2 u\sin^2 v + \cos^2 v \\
    &= \sin^2 v\,(\cos^2 u + \sin^2 u) + \cos^2 v = \sin^2 v + \cos^2 v = 1 .
    \end{aligned}
    \]

    *Every point of the ellipsoid is reached.* Let \((x, y, z)\) satisfy the equation. Then \(\norm{z/c} \le 1\), so there is exactly one \(v\) in \([0, \pi]\) with \(\cos v = z/c\), and \(\sin v \ge 0\). From the equation, \(\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1 - \cos^2 v = \sin^2 v\). If \(\sin v > 0\), the point \(\bigl(\frac{x}{a\sin v}, \frac{y}{b\sin v}\bigr)\) lies on the unit circle, so it equals \((\cos u, \sin u)\) for some \(u\) in \([0, 2\pi]\). If \(\sin v = 0\), then \(x = y = 0\) and the point is a pole \((0, 0, \pm c)\), reached for any \(u\). So the parameterization describes the whole ellipsoid.

    **(b) Surface area.** Partial derivatives:

    \[
    \vb{t}_u = \ang{-a\sin u\sin v,\ b\cos u\sin v,\ 0}, \qquad \vb{t}_v = \ang{a\cos u\cos v,\ b\sin u\cos v,\ -c\sin v} .
    \]

    Cross product, one component at a time:

    \[
    \begin{aligned}
    \vb{i}: &\quad (b\cos u\sin v)(-c\sin v) - (0)(b\sin u\cos v) = -bc\cos u\sin^2 v, \\
    \vb{j}: &\quad (0)(a\cos u\cos v) - (-a\sin u\sin v)(-c\sin v) = -ac\sin u\sin^2 v, \\
    \vb{k}: &\quad (-a\sin u\sin v)(b\sin u\cos v) - (b\cos u\sin v)(a\cos u\cos v) = -ab\sin v\cos v .
    \end{aligned}
    \]

    (For the \(\vb{k}\)-component: \(-ab\sin^2 u\sin v\cos v - ab\cos^2 u\sin v\cos v = -ab\sin v\cos v\).) Its length, using \(\sin v \ge 0\):

    \[
    \begin{aligned}
    \norm{\vb{t}_u \times \vb{t}_v} &= \sqrt{b^2c^2\cos^2 u\sin^4 v + a^2c^2\sin^2 u\sin^4 v + a^2b^2\sin^2 v\cos^2 v} \\
    &= \sin v\sqrt{b^2c^2\cos^2 u\sin^2 v + a^2c^2\sin^2 u\sin^2 v + a^2b^2\cos^2 v} .
    \end{aligned}
    \]

    \[
    \boxed{A = \int_0^{2\pi}\int_0^{\pi} \sin v\sqrt{b^2c^2\sin^2 v\cos^2 u + a^2c^2\sin^2 v\sin^2 u + a^2b^2\cos^2 v} \dd v \dd u}
    \]

    **Check.** For \(a = b = c\) the root is \(a^2\sqrt{\sin^2 v + \cos^2 v} = a^2\), and \(A = a^2\int_0^{2\pi}\int_0^{\pi} \sin v \dd v \dd u = 4\pi a^2\), the area of a sphere \(\checkmark\). (For general \(a, b, c\) the integral has no elementary antiderivative and is found numerically.)

### Method for Exercises 57–61

Each solution states the **Hypotheses** of Stokes' Theorem (surface, boundary, matching direction, smooth field), computes the **Curl** one component at a time, and then evaluates the easier side. A one-line **Check** with the other side is added where it is short.

### Exercise 57

**Task.** Use Stokes' Theorem to evaluate \(\oint_C \vb{F} \cdot d\vb{r}\) for \(\vb{F} = \ang{xz, yz, xy}\), where \(C\) is the circle \(x^2 + y^2 = 4\) in the \(xy\)-plane, counterclockwise.

??? success "Solution"
    **Hypotheses.** Take \(S\) the disk \(x^2 + y^2 \le 4\), \(z = 0\), with upward normal \(\vb{n} = \vb{k}\); this matches the counterclockwise direction of \(C\) seen from above. The components of \(\vb{F}\) are polynomials.

    **Curl.** \(f = xz\), \(g = yz\), \(h = xy\):

    \[
    h_y - g_z = x - y, \qquad f_z - h_x = x - y, \qquad g_x - f_y = 0 - 0 = 0 ,
    \]

    so \(\nabla \times \vb{F} = \ang{x - y,\ x - y,\ 0}\).

    **Surface integral.** \((\nabla \times \vb{F}) \cdot \vb{k} = 0\) at every point, so

    \[
    \oint_C \vb{F} \cdot d\vb{r} = \iint_S (\nabla \times \vb{F}) \cdot \vb{k} \dd S = \iint_S 0 \dd S = 0 .
    \]

    **Check on the circle.** Here \(\vb{r} = \langle 2\cos t, 2\sin t, 0 \rangle\) and \(z = 0\), so \(\vb{F} = \langle 0, 0, 4\cos t\sin t \rangle\), while \(\vb{r}' = \langle -2\sin t, 2\cos t, 0 \rangle\) has no \(z\)-component: \(\vb{F} \cdot \vb{r}' = 0\) \(\checkmark\).

    \[
    \boxed{\oint_C \vb{F} \cdot d\vb{r} = 0}
    \]

### Exercise 58

**Task.** Use Stokes' Theorem to evaluate \(\oint_C \vb{F} \cdot d\vb{r}\) for \(\vb{F} = \ang{x^2 - y^2, x, 2yz}\), where \(C\) is the boundary of the part of the plane \(z = 6 - 2x - y\) in the first octant, counterclockwise.

??? success "Solution"
    **Hypotheses.** \(S\) is the triangle of the plane \(z = 6 - 2x - y\) with \(x, y, z \ge 0\). Its vertices are the intercepts \((3, 0, 0)\), \((0, 6, 0)\), \((0, 0, 6)\). Counterclockwise (seen from above) matches the upward normal. The components of \(\vb{F}\) are polynomials.

    **Curl.** \(f = x^2 - y^2\), \(g = x\), \(h = 2yz\):

    \[
    h_y - g_z = 2z - 0 = 2z, \qquad f_z - h_x = 0 - 0 = 0, \qquad g_x - f_y = 1 - (-2y) = 1 + 2y ,
    \]

    so \(\nabla \times \vb{F} = \ang{2z,\ 0,\ 1 + 2y}\).

    **Normal.** For \(z = s(x, y) = 6 - 2x - y\), \(s_x = -2\), \(s_y = -1\), and the upward \(\vb{n} \dd S = \ang{-s_x, -s_y, 1} \dd A = \ang{2, 1, 1} \dd A\).

    **Integrand.**

    \[
    (\nabla \times \vb{F}) \cdot \ang{2, 1, 1} = 4z + 0 + 1 + 2y = 4(6 - 2x - y) + 1 + 2y = 25 - 8x - 2y .
    \]

    **Region.** The shadow of \(S\) is the triangle \(R\): \(x \ge 0\), \(y \ge 0\), \(2x + y \le 6\), that is, \(0 \le x \le 3\), \(0 \le y \le 6 - 2x\).

    **Integral.**

    \[
    \oint_C \vb{F} \cdot d\vb{r} = \int_0^3\int_0^{6 - 2x} (25 - 8x - 2y) \dd y \dd x .
    \]

    *Inner integral:*

    \[
    \int_0^{6 - 2x} (25 - 8x - 2y) \dd y = (25 - 8x)(6 - 2x) - (6 - 2x)^2 = (6 - 2x)(25 - 8x - 6 + 2x) = (6 - 2x)(19 - 6x) .
    \]

    Multiplying out: \((6 - 2x)(19 - 6x) = 114 - 36x - 38x + 12x^2 = 114 - 74x + 12x^2\).

    *Outer integral:*

    \[
    \int_0^3 (114 - 74x + 12x^2) \dd x = \Bigl[114x - 37x^2 + 4x^3\Bigr]_0^3 = 342 - 333 + 108 = 117 .
    \]

    \[
    \boxed{\oint_C \vb{F} \cdot d\vb{r} = 117}
    \]

    ![The triangle of the plane z = 6 - 2x - y in the first octant (blue) with vertices (3, 0, 0), (0, 6, 0), (0, 0, 6) and its boundary C (red, counterclockwise seen from above).](../figures/17-review-ex58.svg){ .figure }

### Exercise 59

**Task.** Use Stokes' Theorem to evaluate \(\iint_S (\nabla \times \vb{F}) \cdot \vb{n} \dd S\) for \(\vb{F} = \ang{-z, x, y}\), where \(S\) is the hyperboloid \(z = 10 - \sqrt{1 + x^2 + y^2}\), \(z \ge 0\), with outward normal.

??? success "Solution"
    **The surface and its boundary.** \(z \ge 0\) means \(\sqrt{1 + x^2 + y^2} \le 10\), that is, \(x^2 + y^2 \le 99\). So \(S\) is a cap over the disk of radius \(\sqrt{99} = 3\sqrt{11}\), highest at \((0, 0, 9)\), and its boundary \(C\) is the circle \(x^2 + y^2 = 99\) in the \(xy\)-plane. (The surface is one sheet of the hyperboloid \((10 - z)^2 - x^2 - y^2 = 1\).)

    **Orientation.** "Outward" for this cap means away from the region below it, that is, the normal with positive \(z\)-component (upward). The matching direction of \(C\) is counterclockwise as seen from above.

    **Hypotheses.** \(S\) is smooth (a graph of a function with continuous partial derivatives), \(C\) is a smooth simple closed curve, \(\vb{F}\) has polynomial components.

    **Curl.** \(f = -z\), \(g = x\), \(h = y\):

    \[
    h_y - g_z = 1 - 0 = 1, \qquad f_z - h_x = -1 - 0 = -1, \qquad g_x - f_y = 1 - 0 = 1 ,
    \]

    \(\nabla \times \vb{F} = \ang{1, -1, 1}\).

    **Line integral.** \(\vb{r}(t) = \ang{R\cos t, R\sin t, 0}\), \(R = \sqrt{99}\), \(0 \le t \le 2\pi\) (counterclockwise). \(\vb{r}' = \ang{-R\sin t, R\cos t, 0}\), \(\vb{F}(\vb{r}(t)) = \ang{0, R\cos t, R\sin t}\):

    \[
    \vb{F} \cdot \vb{r}' = 0 + R^2\cos^2 t + 0, \qquad \oint_C \vb{F} \cdot d\vb{r} = R^2\int_0^{2\pi}\cos^2 t \dd t = 99\pi .
    \]

    **Check.** By Stokes' Theorem the flux of the curl is the same through the flat disk \(x^2 + y^2 \le 99\), \(z = 0\), with normal \(\vb{k}\): \(\ang{1, -1, 1} \cdot \vb{k} = 1\) times the area \(99\pi\) gives \(99\pi\) \(\checkmark\).

    \[
    \boxed{\iint_S (\nabla \times \vb{F}) \cdot \vb{n} \dd S = 99\pi \approx 311.02}
    \]

    ![The cap z = 10 - sqrt(1 + x^2 + y^2), z >= 0 (blue), with high point (0, 0, 9) and boundary the circle of radius sqrt(99) in the xy-plane (red, counterclockwise seen from above).](../figures/17-review-ex59.svg){ .figure }

### Exercise 60

**Task.** Use Stokes' Theorem to evaluate \(\iint_S (\nabla \times \vb{F}) \cdot \vb{n} \dd S\) for \(\vb{F} = \ang{x^2 - z^2, y^2, xz}\), where \(S\) is the hemisphere \(x^2 + y^2 + z^2 = 4\), \(y \ge 0\), with outward normal.

??? success "Solution"
    **The surface and its boundary.** \(S\) is the half of the sphere of radius 2 on the side \(y \ge 0\). Its boundary \(C\) is the circle \(x^2 + z^2 = 4\) in the plane \(y = 0\). The outward normal points away from the origin; at the top point \((0, 2, 0)\) it is \(\vb{j}\).

    **Matching direction.** For a circle \(\vb{r}(t)\) around the origin, the matching normal points along \(\vb{r} \times \vb{r}'\) (box "Stokes' Theorem"); we need \(+\vb{j}\). Try \(\vb{r}(t) = \ang{2\sin t, 0, 2\cos t}\), \(0 \le t \le 2\pi\), with \(\vb{r}'(t) = \ang{2\cos t, 0, -2\sin t}\):

    \[
    \begin{aligned}
    \vb{r} \times \vb{r}' &= \bigl\langle 0 \cdot (-2\sin t) - 2\cos t \cdot 0,\ 2\cos t \cdot 2\cos t - 2\sin t \cdot (-2\sin t),\ 2\sin t \cdot 0 - 0 \cdot 2\cos t \bigr\rangle \\
    &= \ang{0, 4, 0} ,
    \end{aligned}
    \]

    which points along \(+\vb{j}\) \(\checkmark\). (Seen from the positive \(y\)-axis this circle is traced counterclockwise.)

    **Hypotheses.** \(S\) is smooth, \(C\) is a smooth simple closed curve, \(\vb{F}\) has polynomial components.

    **Line integral.** On \(C\), \(x = 2\sin t\), \(y = 0\), \(z = 2\cos t\):

    \[
    \vb{F}(\vb{r}(t)) = \ang{4\sin^2 t - 4\cos^2 t,\ 0,\ 4\sin t\cos t} = \ang{-4\cos 2t,\ 0,\ 4\sin t\cos t} ,
    \]

    \[
    \vb{F} \cdot \vb{r}' = (-4\cos 2t)(2\cos t) + 0 + (4\sin t\cos t)(-2\sin t) = -8\cos 2t\cos t - 8\sin^2 t\cos t .
    \]

    *First term:* \(\cos 2t\cos t = \frac12(\cos 3t + \cos t)\), so \(\int_0^{2\pi} \cos 2t\cos t \dd t = \frac12\bigl[\frac{\sin 3t}{3} + \sin t\bigr]_0^{2\pi} = 0\).

    *Second term:* with \(w = \sin t\), \(\frac{d}{dt}\frac{\sin^3 t}{3} = \sin^2 t\cos t\), so \(\int_0^{2\pi} \sin^2 t\cos t \dd t = \bigl[\frac{\sin^3 t}{3}\bigr]_0^{2\pi} = 0\).

    So \(\oint_C \vb{F} \cdot d\vb{r} = 0\).

    **Check with a flat surface.** \(f = x^2 - z^2\), \(g = y^2\), \(h = xz\): \(\nabla \times \vb{F} = \ang{h_y - g_z, f_z - h_x, g_x - f_y} = \ang{0 - 0,\ -2z - z,\ 0 - 0} = \ang{0, -3z, 0}\). Through the disk \(x^2 + z^2 \le 4\), \(y = 0\), with normal \(\vb{j}\), the flux is \(\iint -3z \dd A = 0\), because the disk is symmetric under \(z \to -z\) \(\checkmark\).

    \[
    \boxed{\iint_S (\nabla \times \vb{F}) \cdot \vb{n} \dd S = 0}
    \]

    ![The hemisphere x^2 + y^2 + z^2 = 4, y >= 0 (blue), its boundary circle x^2 + z^2 = 4 in the plane y = 0 (red, with the direction matching the outward normal) and the normal j at (0, 2, 0) (red arrow).](../figures/17-review-ex60.svg){ .figure }

### Exercise 61

**Task.** Use Stokes' Theorem to find the circulation of \(\vb{F} = \nabla(10 - x^2 + y^2 + z^2)\) around any smooth closed curve \(C\) with counterclockwise orientation.

??? success "Solution"
    **The field.** With \(\varphi = 10 - x^2 + y^2 + z^2\), \(\vb{F} = \nabla\varphi = \ang{-2x, 2y, 2z}\).

    **Curl.** \(f = -2x\), \(g = 2y\), \(h = 2z\):

    \[
    h_y - g_z = 0 - 0 = 0, \qquad f_z - h_x = 0 - 0 = 0, \qquad g_x - f_y = 0 - 0 = 0 ,
    \]

    so \(\nabla \times \vb{F} = \vb{0}\) (as for every gradient field, Exercise 1(b)).

    **Stokes' Theorem.** Let \(S\) be any piecewise smooth oriented surface whose boundary is \(C\), with the normal that matches the direction of \(C\). (We assume, as Stokes' Theorem requires, that \(C\) bounds such a surface; this is true for the simple closed curves considered in this chapter.) \(\vb{F}\) has polynomial components, so

    \[
    \oint_C \vb{F} \cdot d\vb{r} = \iint_S \vb{0} \cdot \vb{n} \dd S = 0 .
    \]

    (The Fundamental Theorem for line integrals gives the same result with no assumption on a surface: \(\varphi(A) - \varphi(A) = 0\).)

    \[
    \boxed{\oint_C \vb{F} \cdot d\vb{r} = 0}
    \]

### Method for Exercises 62–67

Each solution checks the **Hypotheses** of the Divergence Theorem (closed boundary, outward normal, field with continuous first partial derivatives on the region), computes the **Divergence** one partial derivative at a time, and evaluates the **Triple integral** with its limits.

### Exercise 62

**Task.** Use the Divergence Theorem to compute the outward flux of \(\vb{F} = \ang{-x, x - y, x - z}\) across the surface of the cube cut from the first octant by the planes \(x = 1\), \(y = 1\), \(z = 1\).

??? success "Solution"
    **Hypotheses.** \(S\) is the closed surface of the unit cube \(D = [0, 1]^3\) (six square faces) with outward normal; \(\vb{F}\) has polynomial components.

    **Divergence.** \(f = -x\), \(g = x - y\), \(h = x - z\):

    \[
    f_x = -1, \qquad g_y = -1, \qquad h_z = -1, \qquad \nabla \cdot \vb{F} = -3 .
    \]

    **Triple integral.** The cube has volume \(1\):

    \[
    \iint_S \vb{F} \cdot \vb{n} \dd S = \iiint_D (-3) \dd V = -3 \cdot 1 = -3 .
    \]

    **Check, face by face.** Faces \(x = 1\) (\(\vb{n} = \vb{i}\), \(f = -1\)) and \(x = 0\) (\(\vb{n} = -\vb{i}\), \(-f = 0\)): \(-1 + 0\). Faces \(y = 1\) (\(g = x - 1\), \(\int_0^1\int_0^1 (x - 1) \dd x \dd z = -\frac12\)) and \(y = 0\) (\(-g = -x\), integral \(-\frac12\)): \(-1\). Faces \(z = 1\) (\(h = x - 1\), integral \(-\frac12\)) and \(z = 0\) (\(-h = -x\), integral \(-\frac12\)): \(-1\). Total \(-3\) \(\checkmark\).

    \[
    \boxed{\iint_S \vb{F} \cdot \vb{n} \dd S = -3}
    \]

### Exercise 63

**Task.** Use the Divergence Theorem to compute the outward flux of \(\vb{F} = \ang{x^3, y^3, z^3}/3\) across the sphere \(x^2 + y^2 + z^2 = 9\).

??? success "Solution"
    **Hypotheses.** The sphere is a closed smooth surface around the ball \(D\) of radius 3; outward normal; polynomial components.

    **Divergence.** \(f = \frac{x^3}{3}\), \(g = \frac{y^3}{3}\), \(h = \frac{z^3}{3}\):

    \[
    f_x = x^2, \qquad g_y = y^2, \qquad h_z = z^2, \qquad \nabla \cdot \vb{F} = x^2 + y^2 + z^2 = \rho^2 .
    \]

    **Triple integral** in spherical coordinates (\(0 \le \rho \le 3\), \(0 \le \varphi \le \pi\), \(0 \le \theta \le 2\pi\), \(dV = \rho^2\sin\varphi \dd\rho \dd\varphi \dd\theta\)):

    \[
    \iiint_D \rho^2 \dd V = \int_0^{2\pi}\int_0^{\pi}\int_0^3 \rho^4\sin\varphi \dd\rho \dd\varphi \dd\theta = \Bigl[\frac{\rho^5}{5}\Bigr]_0^3 \cdot \bigl[-\cos\varphi\bigr]_0^{\pi} \cdot 2\pi = \frac{243}{5} \cdot 2 \cdot 2\pi = \frac{972\pi}{5} .
    \]

    \[
    \boxed{\iint_S \vb{F} \cdot \vb{n} \dd S = \frac{972\pi}{5} \approx 610.73}
    \]

### Exercise 64

**Task.** Use the Divergence Theorem to compute the outward flux of \(\vb{F} = \ang{x^2, y^2, z^2}\) across the cylinder \(\{(x, y, z) : x^2 + y^2 = 4,\ 0 \le z \le 8\}\).

??? success "Solution"
    **Reading of the surface.** The Divergence Theorem needs a closed surface, so we take \(S\) to be the whole boundary of the solid cylinder \(D\): \(x^2 + y^2 \le 4\), \(0 \le z \le 8\) (the curved side together with the bottom disk \(z = 0\) and the top disk \(z = 8\)).

    **Hypotheses.** \(S\) is closed and piecewise smooth, outward normal, polynomial components.

    **Divergence.** \(f_x = 2x\), \(g_y = 2y\), \(h_z = 2z\), so \(\nabla \cdot \vb{F} = 2x + 2y + 2z\).

    **Triple integral.** In cylindrical coordinates (\(0 \le r \le 2\), \(0 \le \theta \le 2\pi\), \(0 \le z \le 8\), \(dV = r \dd z \dd r \dd\theta\)), \(2x + 2y + 2z = 2r\cos\theta + 2r\sin\theta + 2z\):

    \[
    \iiint_D (2x + 2y + 2z) \dd V = \int_0^{2\pi}\int_0^2\int_0^8 (2r\cos\theta + 2r\sin\theta + 2z)\, r \dd z \dd r \dd\theta .
    \]

    The terms with \(\cos\theta\) and \(\sin\theta\) give \(0\) after the \(\theta\)-integration over \([0, 2\pi]\). The last term:

    \[
    \int_0^{2\pi}\int_0^2\int_0^8 2z\, r \dd z \dd r \dd\theta = \bigl[z^2\bigr]_0^8 \cdot \Bigl[\frac{r^2}{2}\Bigr]_0^2 \cdot 2\pi = 64 \cdot 2 \cdot 2\pi = 256\pi .
    \]

    **Check, piece by piece.** Top (\(\vb{n} = \vb{k}\)): \(h = z^2 = 64\), area \(4\pi\), flux \(256\pi\). Bottom (\(\vb{n} = -\vb{k}\)): \(-z^2 = 0\), flux \(0\). Side (\(\vb{n} = \ang{x, y, 0}/2\)): \(\vb{F} \cdot \vb{n} = (x^3 + y^3)/2 = 4(\cos^3\theta + \sin^3\theta)\), whose \(\theta\)-integral over \([0, 2\pi]\) is \(0\). Total \(256\pi\) \(\checkmark\).

    \[
    \boxed{\iint_S \vb{F} \cdot \vb{n} \dd S = 256\pi \approx 804.25}
    \]

    (If only the curved side is meant, its flux is \(0\), as the check shows.)

    ![The solid cylinder x^2 + y^2 <= 4, 0 <= z <= 8: curved side blue, top and bottom disks gray.](../figures/17-review-ex64.svg){ .figure }

### Exercise 65

**Task.** Use the Divergence Theorem to compute the outward flux of \(\vb{F} = \ang{x^3, y^3, 10}\) across the boundary of the region \(D\) between the hemispheres of radius 1 and 2 centered at the origin, with bases in the \(xy\)-plane.

??? success "Solution"
    **Region.** \(D\): \(1 \le \rho \le 2\), \(0 \le \varphi \le \pi/2\) (upper half), \(0 \le \theta \le 2\pi\). Its boundary is the outer hemisphere, the inner hemisphere (normal pointing toward the origin, out of \(D\)) and the flat ring \(1 \le r \le 2\) in the \(xy\)-plane (normal \(-\vb{k}\)).

    **Hypotheses.** The boundary is closed and piecewise smooth; the components of \(\vb{F}\) are polynomials, smooth on all of \(\R^3\) (so the hole causes no difficulty).

    **Divergence.** \(f_x = 3x^2\), \(g_y = 3y^2\), \(h_z = 0\), so \(\nabla \cdot \vb{F} = 3(x^2 + y^2) = 3\rho^2\sin^2\varphi\).

    **Triple integral.**

    \[
    \iiint_D 3\rho^2\sin^2\varphi \dd V = \int_0^{2\pi}\int_0^{\pi/2}\int_1^2 3\rho^2\sin^2\varphi \cdot \rho^2\sin\varphi \dd\rho \dd\varphi \dd\theta = 3 \cdot 2\pi \cdot \int_0^{\pi/2}\sin^3\varphi \dd\varphi \cdot \int_1^2 \rho^4 \dd\rho .
    \]

    With \(\int_0^{\pi/2}\sin^3\varphi \dd\varphi = \frac23\) (box "Integrals used again and again") and \(\int_1^2 \rho^4 \dd\rho = \frac{32 - 1}{5} = \frac{31}{5}\):

    \[
    3 \cdot 2\pi \cdot \frac23 \cdot \frac{31}{5} = \frac{124\pi}{5} .
    \]

    \[
    \boxed{\text{outward flux} = \frac{124\pi}{5} \approx 77.91}
    \]

    (The constant component \(10\) contributes nothing in total: it adds \(10\) times the area of the shadow through the top surfaces and takes it out through the base.)

    ![Cross-section of D in the xz-plane: the half-ring between the semicircles of radius 1 (red) and 2 (blue) above the x-axis (light blue), with outward normals of D (red arrows; on the inner surface they point toward the origin).](../figures/17-review-ex65.svg){ .figure }

### Exercise 66

**Task.** Use the Divergence Theorem to compute the outward flux of \(\vb{F} = \dfrac{\vb{r}}{\norm{\vb{r}}^3} = \dfrac{\ang{x, y, z}}{(x^2 + y^2 + z^2)^{3/2}}\) across the boundary of the region \(D\) between the spheres of radii 1 and 2 centered at \((5, 5, 5)\).

??? success "Solution"
    **Hypotheses.** \(\vb{F}\) is not defined at the origin, so first we check that the origin is not in \(D\). The distance from \((5, 5, 5)\) to the origin is \(\sqrt{25 + 25 + 25} = 5\sqrt3 \approx 8.66 > 2\), so every point of \(D\) (within distance 2 of the center) is at least \(5\sqrt3 - 2 > 6\) from the origin. Hence the components of \(\vb{F}\) have continuous partial derivatives on an open set containing \(D\). The boundary of \(D\) is the two spheres (on the inner one the outward normal of \(D\) points toward \((5, 5, 5)\)).

    **Divergence.** \(\vb{F} = \vb{r}/\norm{\vb{r}}^p\) with \(p = 3\), so (box "Divergence and curl") \(\nabla \cdot \vb{F} = \dfrac{3 - 3}{\norm{\vb{r}}^3} = 0\) for \(\vb{r} \neq \vb{0}\). Checking one term: with \(\rho = \norm{\vb{r}}\),

    \[
    \frac{\partial}{\partial x}\bigl(x\rho^{-3}\bigr) = \rho^{-3} + x \cdot (-3)\rho^{-4}\cdot\frac{x}{\rho} = \rho^{-3} - 3x^2\rho^{-5} ,
    \]

    and adding the three terms gives \(3\rho^{-3} - 3\rho^2\rho^{-5} = 0\).

    **Triple integral.**

    \[
    \boxed{\iint_S \vb{F} \cdot \vb{n} \dd S = \iiint_D 0 \dd V = 0}
    \]

    (Whatever flows into \(D\) through one part of its boundary flows out through another; the source of this field is at the origin, outside \(D\).)

    ![Cross-section through the center (5, 5, 5) (drawn in a plane through the origin and the center): the shell between the spheres of radii 1 and 2 (light blue) lies far from the origin, where F is not defined (open circle).](../figures/17-review-ex66.svg){ .figure }

### Exercise 67

**Task.** Compute the outward flux of \(\vb{F} = \ang{x^2 + x\sin y,\ y^2 + 2\cos y,\ z^2 + z\sin y}\) across the boundary \(S\) of the prism bounded by the planes \(y = 1 - x\), \(x = 0\), \(y = 0\), \(z = 0\), \(z = 4\).

??? success "Solution"
    **Region.** The prism \(D\) has triangular cross-section \(T\): \(x \ge 0\), \(y \ge 0\), \(x + y \le 1\) (vertices \((0, 0)\), \((1, 0)\), \((0, 1)\)), and height \(0 \le z \le 4\). Its boundary \(S\) has five flat faces.

    **Hypotheses.** \(S\) is closed and piecewise smooth (outward normal); the components of \(\vb{F}\) are built from polynomials, \(\sin y\) and \(\cos y\), with continuous partial derivatives everywhere. With five faces, the Divergence Theorem is much shorter than the flux integral.

    **Divergence.**

    \[
    f_x = 2x + \sin y, \qquad g_y = 2y - 2\sin y, \qquad h_z = 2z + \sin y ,
    \]

    \[
    \nabla \cdot \vb{F} = 2x + 2y + 2z + (\sin y - 2\sin y + \sin y) = 2x + 2y + 2z .
    \]

    **Triple integral.**

    \[
    \iiint_D (2x + 2y + 2z) \dd V = \int_0^1\int_0^{1 - x}\int_0^4 (2x + 2y + 2z) \dd z \dd y \dd x .
    \]

    *Inner integral* (in \(z\)):

    \[
    \int_0^4 (2x + 2y + 2z) \dd z = \Bigl[(2x + 2y)z + z^2\Bigr]_0^4 = 8x + 8y + 16 .
    \]

    *Middle integral* (in \(y\), from \(0\) to \(1 - x\)):

    \[
    \int_0^{1 - x} (8x + 16 + 8y) \dd y = (8x + 16)(1 - x) + 4(1 - x)^2 = (1 - x)(8x + 16 + 4 - 4x) = (1 - x)(4x + 20) .
    \]

    Multiplying out: \((1 - x)(4x + 20) = 4x + 20 - 4x^2 - 20x = 20 - 16x - 4x^2\).

    *Outer integral:*

    \[
    \int_0^1 (20 - 16x - 4x^2) \dd x = \Bigl[20x - 8x^2 - \frac{4x^3}{3}\Bigr]_0^1 = 20 - 8 - \frac43 = \frac{32}{3} .
    \]

    \[
    \boxed{\iint_S \vb{F} \cdot \vb{n} \dd S = \frac{32}{3}}
    \]

    ![The prism with triangular base x >= 0, y >= 0, x + y <= 1 and height 4: slanted face (on the plane x + y = 1) blue, the other faces gray.](../figures/17-review-ex67.svg){ .figure }

### Exercise 68

**Task.** \(S\) is the quarter-sphere \(x^2 + y^2 + z^2 = a^2\), \(z \ge 0\), \(x \ge 0\), together with the half-disk \(y^2 + z^2 \le a^2\), \(z \ge 0\), in the \(yz\)-plane. Its boundary \(C\) in the \(xy\)-plane is the semicircle \(x^2 + y^2 = a^2\), \(x \ge 0\), and the segment \([-a, a]\) on the \(y\)-axis, counterclockwise. \(\vb{F} = \ang{2z - y, x - z, y - 2x}\). (a) Describe the direction of the normals on \(S\). (b) Evaluate \(\oint_C \vb{F} \cdot d\vb{r}\). (c) Evaluate \(\iint_S (\nabla \times \vb{F}) \cdot \vb{n} \dd S\) and check agreement with (b).

??? success "Solution"
    **The surface.** The quarter-sphere and the half-disk together form a "lid" over the half-disk \(B\): \(x^2 + y^2 \le a^2\), \(x \ge 0\), \(z = 0\), in the \(xy\)-plane. The two pieces meet along the semicircle \(y^2 + z^2 = a^2\), \(z \ge 0\), in the plane \(x = 0\); that edge is shared and is not part of the boundary. The remaining edges form \(C\), which is the boundary of \(B\).

    **(a) Normals.** \(C\) runs counterclockwise as seen from above, so by the right-hand rule the normals of \(S\) must point "upward and outward", that is, out of the solid quarter-ball enclosed by \(S\) and \(B\):

    - on the quarter-sphere, \(\vb{n} = \vb{r}/a = \ang{x, y, z}/a\), away from the origin;
    - on the half-disk in the \(yz\)-plane, \(\vb{n} = -\vb{i} = \ang{-1, 0, 0}\), in the negative \(x\)-direction.

    These two choices agree along the shared edge (both point out of the quarter-ball), so \(S\) is consistently oriented.

    \[
    \boxed{\text{(a) quarter-sphere: } \vb{n} = \tfrac1a\ang{x, y, z}; \quad \text{half-disk: } \vb{n} = \ang{-1, 0, 0}}
    \]

    **(b) Line integral.** On \(C\), \(z = 0\) and \(dz = 0\), so \(\vb{F} \cdot d\vb{r} = (2z - y)\dd x + (x - z)\dd y = -y \dd x + x \dd y\).

    *Semicircle,* from \((0, -a)\) through \((a, 0)\) to \((0, a)\): \(\vb{r}(t) = \ang{a\cos t, a\sin t, 0}\), \(-\pi/2 \le t \le \pi/2\); \(x' = -a\sin t\), \(y' = a\cos t\):

    \[
    -y\,x' + x\,y' = a^2\sin^2 t + a^2\cos^2 t = a^2, \qquad \int_{-\pi/2}^{\pi/2} a^2 \dd t = \pi a^2 .
    \]

    *Segment,* from \((0, a)\) to \((0, -a)\): \(x = 0\), so \(dx = 0\) and \(x \dd y = 0\); the integrand is \(0\), and so is the integral.

    \[
    \boxed{\text{(b) } \oint_C \vb{F} \cdot d\vb{r} = \pi a^2}
    \]

    **(c) Curl.** \(f = 2z - y\), \(g = x - z\), \(h = y - 2x\):

    \[
    h_y - g_z = 1 - (-1) = 2, \qquad f_z - h_x = 2 - (-2) = 4, \qquad g_x - f_y = 1 - (-1) = 2 ,
    \]

    so \(\nabla \times \vb{F} = \ang{2, 4, 2}\), constant.

    *Quarter-sphere.* Parameterize with \(u = \varphi\), \(v = \theta\): \(\vb{r}(u, v) = \ang{a\sin u\cos v, a\sin u\sin v, a\cos u}\), \(0 \le u \le \pi/2\) (\(z \ge 0\)), \(-\pi/2 \le v \le \pi/2\) (\(x \ge 0\)); \(dS = a^2\sin u \dd u \dd v\) and \(\vb{n} = \vb{r}/a\). Then

    \[
    (\nabla \times \vb{F}) \cdot \vb{n} = \frac{2x + 4y + 2z}{a} = 2\sin u\cos v + 4\sin u\sin v + 2\cos u ,
    \]

    \[
    \iint (\nabla \times \vb{F}) \cdot \vb{n} \dd S = a^2\int_{-\pi/2}^{\pi/2}\int_0^{\pi/2} \bigl(2\sin^2 u\cos v + 4\sin^2 u\sin v + 2\cos u\sin u\bigr) \dd u \dd v .
    \]

    Using \(\int_{-\pi/2}^{\pi/2}\cos v \dd v = 2\), \(\int_{-\pi/2}^{\pi/2}\sin v \dd v = 0\), \(\int_{-\pi/2}^{\pi/2} \dd v = \pi\), \(\int_0^{\pi/2}\sin^2 u \dd u = \frac\pi4\) and

    \[
    \int_0^{\pi/2}\cos u\sin u \dd u = \Bigl[\frac{\sin^2 u}{2}\Bigr]_0^{\pi/2} = \frac12 :
    \]


    \[
    a^2\Bigl(2 \cdot \frac\pi4 \cdot 2 + 4 \cdot \frac\pi4 \cdot 0 + 2 \cdot \frac12 \cdot \pi\Bigr) = a^2(\pi + 0 + \pi) = 2\pi a^2 .
    \]

    *Half-disk.* \(\vb{n} = \ang{-1, 0, 0}\), so \((\nabla \times \vb{F}) \cdot \vb{n} = -2\), constant; the area is \(\frac12\pi a^2\). The flux is \(-2 \cdot \frac12\pi a^2 = -\pi a^2\).

    *Total:*

    \[
    \boxed{\text{(c) } \iint_S (\nabla \times \vb{F}) \cdot \vb{n} \dd S = 2\pi a^2 - \pi a^2 = \pi a^2}
    \]

    This agrees with (b), as Stokes' Theorem predicts (\(\vb{F}\) has polynomial components, \(S\) is piecewise smooth and oriented to match \(C\)) \(\checkmark\). (A third way: by Stokes' Theorem the flat half-disk \(B\) with normal \(\vb{k}\) gives the same value, \(2 \cdot \frac12\pi a^2 = \pi a^2\).)

    ![The surface S of Exercise 68 (drawn for a = 2): the quarter-sphere (blue) and the half-disk in the yz-plane (red, normal -i), with the boundary C in the xy-plane (black: the semicircle and the segment on the y-axis, counterclockwise seen from above).](../figures/17-review-ex68.svg){ .figure }
