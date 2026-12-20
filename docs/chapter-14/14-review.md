# Chapter 14 Review Exercises

## Key formulas

!!! abstract "Vector-valued functions, limits and continuity"
    A vector-valued function \(\vb{r}(t) = \ang{f(t), g(t), h(t)} = f(t)\vb{i} + g(t)\vb{j} + h(t)\vb{k}\) has the domain shared by its three component functions. Its graph is the curve traced by the tip of \(\vb{r}(t)\) as \(t\) increases (this gives the *orientation*).

    *Limits and continuity are taken component by component:*

    \[
    \lim_{t \to a}\vb{r}(t) = \ang{\lim_{t \to a} f(t), \lim_{t \to a} g(t), \lim_{t \to a} h(t)},
    \]

    provided all three limits exist (the same for \(t \to \infty\)). If one component has no limit, \(\vb{r}\) has no limit. \(\vb{r}\) is continuous at \(a\) when \(\lim_{t \to a}\vb{r}(t) = \vb{r}(a)\), that is, when all three components are continuous at \(a\).

    *When to use:* Exercises 16–19(a).

!!! abstract "Describing and parameterizing curves"
    - *Line segment* from \(P\) to \(Q\): \(\vb{r}(t) = \overrightarrow{OP} + t\,\overrightarrow{PQ}\), \(0 \le t \le 1\). *Line* through \(P_0\) with direction \(\vb{d}\): \(\vb{r}(t) = \overrightarrow{OP_0} + t\vb{d}\), \(t\) real.
    - *Circle* of radius \(R\) centered at \((x_0, y_0, z_0)\) in a plane parallel to a coordinate plane, for example in the plane \(z = z_0\): \(\vb{r}(t) = \ang{x_0 + R\cos t, y_0 + R\sin t, z_0}\), \(0 \le t \le 2\pi\). An *ellipse* with semi-axes \(a\), \(b\) uses \(a\cos t\) and \(b\sin t\).
    - *Eliminating* \(t\): a relation between the components (such as \(x^2 + z^2 = 1\) or \(y = 2x\)) names a surface or plane that contains the curve. Two such relations together describe the curve.
    - *Intersection of two surfaces:* eliminate one variable to get the projection on a coordinate plane, parameterize that projection, then get the third coordinate from either surface.

    *When to use:* Exercises 2–15.

!!! abstract "Derivative, tangent vector and unit tangent vector"
    The derivative is taken component by component:

    \[
    \vb{r}'(t) = \lim_{\Delta t \to 0}\frac{\vb{r}(t + \Delta t) - \vb{r}(t)}{\Delta t} = \ang{f'(t), g'(t), h'(t)} .
    \]

    If \(\vb{r}'(t) \ne \vb{0}\), it is a *tangent vector* pointing in the direction of increasing \(t\). The curve is *smooth* on an interval when \(\vb{r}'\) is continuous and never \(\vb{0}\) there. The *unit tangent vector* is

    \[
    \vb{T}(t) = \frac{\vb{r}'(t)}{\norm{\vb{r}'(t)}} .
    \]

    *When to use:* Exercises 1(d), 16–19, 28–31, 34, 50–54, 60, 61.

!!! note "Derivative rules"
    *Hypotheses:* \(\vb{u}\) and \(\vb{v}\) are differentiable vector-valued functions, \(f\) is a differentiable scalar function, \(c\) a constant.

    *Conclusions:*

    \[
    \begin{gathered}
    \frac{d}{dt}\big(\vb{u} + \vb{v}\big) = \vb{u}' + \vb{v}', \qquad \frac{d}{dt}\big(c\,\vb{u}\big) = c\,\vb{u}', \qquad \frac{d}{dt}\big(f(t)\vb{u}(t)\big) = f'(t)\vb{u}(t) + f(t)\vb{u}'(t), \\
    \frac{d}{dt}\big(\vb{u}(f(t))\big) = \vb{u}'(f(t))\,f'(t) \quad \text{(Chain Rule)}, \\
    \frac{d}{dt}\big(\vb{u} \cdot \vb{v}\big) = \vb{u}' \cdot \vb{v} + \vb{u} \cdot \vb{v}', \qquad \frac{d}{dt}\big(\vb{u} \times \vb{v}\big) = \vb{u}' \times \vb{v} + \vb{u} \times \vb{v}' .
    \end{gathered}
    \]

    In the cross product rule the order of the factors must be kept.

    *Consequence:* if \(\norm{\vb{r}(t)}\) is constant, then \(\vb{r} \cdot \vb{r} = \text{constant}\), so \(2\,\vb{r} \cdot \vb{r}' = 0\): the position vector is orthogonal to the tangent vector.

    *When to use:* Exercises 22–24, 34.

!!! abstract "Antiderivatives, definite integrals and initial value problems"
    Integrals are also taken component by component:

    \[
    \int \vb{r}(t)\dd t = \ang{\int f(t)\dd t, \int g(t)\dd t, \int h(t)\dd t} = \vb{R}(t) + \vb{C},
    \]

    where \(\vb{R}' = \vb{r}\) and \(\vb{C} = \ang{C_1, C_2, C_3}\) is an arbitrary constant vector. For a definite integral, \(\int_a^b \vb{r}(t)\dd t = \vb{R}(b) - \vb{R}(a)\).

    *Initial value problem:* given \(\vb{r}'(t)\) and \(\vb{r}(t_0)\), find one antiderivative, add \(\vb{C}\), and solve \(\vb{R}(t_0) + \vb{C} = \vb{r}(t_0)\) for \(\vb{C}\). Two functions with the same derivative on an interval differ by a constant vector.

    *When to use:* Exercises 1(a), 1(d), 16–21(d), 25–27, 32, 33, 47.

!!! abstract "Position, velocity, speed and acceleration"
    For an object with position \(\vb{r}(t)\):

    \[
    \vb{v}(t) = \vb{r}'(t), \qquad \text{speed} = \norm{\vb{v}(t)}, \qquad \vb{a}(t) = \vb{v}'(t) = \vb{r}''(t) .
    \]

    *Going back:* \(\vb{v}(t) = \vb{v}(0) + \int_0^t \vb{a}(u)\dd u\) and \(\vb{r}(t) = \vb{r}(0) + \int_0^t \vb{v}(u)\dd u\).

    *When to use:* Exercises 30–33, 35–37, 47.

!!! abstract "Motion in a gravitational field"
    *Hypotheses:* the only force is gravity, the \(y\)-axis (or \(z\)-axis in space) points up, \(g = 32\) ft/s\(^2\) or \(g = 9.8\) m/s\(^2\). An object starts at \(\ang{x_0, y_0}\) with speed \(\norm{\vb{v}_0}\) at the angle \(\alpha\) above the horizontal.

    *Equations of motion:* from \(\vb{a} = \ang{0, -g}\) and \(\vb{v}(0) = \ang{\norm{\vb{v}_0}\cos\alpha, \norm{\vb{v}_0}\sin\alpha}\),

    \[
    \begin{gathered}
    \vb{v}(t) = \ang{\norm{\vb{v}_0}\cos\alpha,\ \norm{\vb{v}_0}\sin\alpha - gt}, \\
    \vb{r}(t) = \ang{x_0 + \norm{\vb{v}_0}\cos\alpha\, t,\ y_0 + \norm{\vb{v}_0}\sin\alpha\, t - \tfrac12 g t^2} .
    \end{gathered}
    \]

    *Time of flight:* the positive root of \(y(t) = 0\) (ground level). *Range:* \(x\) at that time minus \(x_0\). *Maximum height:* \(y\) at the time when the vertical velocity is \(0\). Launched from ground level (\(y_0 = 0\)), the range is \(\dfrac{\norm{\vb{v}_0}^2\sin 2\alpha}{g}\) (derived in Exercise 38).

    *When to use:* Exercises 35–40, 42.

!!! note "Arc length"
    *Hypotheses:* \(\vb{r}(t) = \ang{f(t), g(t), h(t)}\), \(a \le t \le b\), with \(f'\), \(g'\), \(h'\) continuous, and the curve traced once as \(t\) goes from \(a\) to \(b\).

    *Conclusion:* the length of the curve is

    \[
    L = \int_a^b \norm{\vb{r}'(t)}\dd t = \int_a^b \sqrt{f'(t)^2 + g'(t)^2 + h'(t)^2}\dd t .
    \]

    For an object, \(L\) is the distance traveled, the integral of the speed.

    *Polar curves:* for \(r = f(\theta)\), \(\alpha \le \theta \le \beta\), the curve is \(\ang{f(\theta)\cos\theta, f(\theta)\sin\theta}\) and

    \[
    L = \int_\alpha^\beta \sqrt{f(\theta)^2 + f'(\theta)^2}\dd\theta .
    \]

    *When to use:* Exercises 39(d, e), 43–47, 64.

!!! abstract "Arc length as a parameter"
    The arc length function measured from \(t = a\) is

    \[
    s(t) = \int_a^t \norm{\vb{v}(u)}\dd u, \qquad \frac{ds}{dt} = \norm{\vb{v}(t)} .
    \]

    To use arc length as the parameter, solve \(s = s(t)\) for \(t\) and substitute into \(\vb{r}(t)\). A curve \(\vb{r}(t)\) has arc length as its parameter exactly when \(\norm{\vb{r}'(t)} = 1\) for all \(t\).

    *When to use:* Exercises 1(e), 48, 49.

!!! abstract "Curvature and principal unit normal vector"
    *Hypotheses:* \(\vb{r}\) is smooth; for \(\vb{N}\) also \(\kappa \ne 0\).

    \[
    \kappa = \norm{\frac{d\vb{T}}{ds}} = \frac{\norm{\vb{T}'(t)}}{\norm{\vb{r}'(t)}} = \frac{\norm{\vb{v} \times \vb{a}}}{\norm{\vb{v}}^3}, \qquad \vb{N}(t) = \frac{\vb{T}'(t)}{\norm{\vb{T}'(t)}} .
    \]

    For a plane curve, add a third component \(0\) before taking \(\vb{v} \times \vb{a}\). A line has \(\kappa = 0\) and no \(\vb{N}\); a circle of radius \(R\) has \(\kappa = \frac1R\), and its \(\vb{N}\) points to the center.

    *Useful step:* if \(\vb{T} = \vb{w}(t)\,D(t)^{-1/2}\), the Product and Chain Rules give \(\vb{T}' = D^{-3/2}\big(D\,\vb{w}' - \tfrac12 D'\,\vb{w}\big)\).

    *When to use:* Exercises 1(b), 1(f), 50–54, 57, 60, 61.

!!! note "Properties of T and N; components of the acceleration"
    *Hypotheses:* \(\vb{r}\) smooth with \(\kappa \ne 0\).

    *Conclusions:* \(\norm{\vb{T}} = \norm{\vb{N}} = 1\) and \(\vb{T} \cdot \vb{N} = 0\); \(\vb{N}\) points to the inside of the bend. The acceleration lies in the plane of \(\vb{T}\) and \(\vb{N}\):

    \[
    \begin{gathered}
    \vb{a} = a_N\vb{N} + a_T\vb{T}, \qquad a_T = \frac{d^2 s}{dt^2} = \frac{\vb{v} \cdot \vb{a}}{\norm{\vb{v}}}, \qquad a_N = \kappa\norm{\vb{v}}^2 = \frac{\norm{\vb{v} \times \vb{a}}}{\norm{\vb{v}}} .
    \end{gathered}
    \]

    *Check:* \(a_T^2 + a_N^2 = \norm{\vb{a}}^2\).

    *When to use:* Exercises 51–58, 60, 61.

!!! abstract "Binormal vector and torsion"
    *Hypotheses:* \(\vb{r}\) smooth in space with \(\kappa \ne 0\).

    \[
    \begin{gathered}
    \vb{B} = \vb{T} \times \vb{N}, \qquad \frac{d\vb{B}}{ds} = -\tau\vb{N}, \qquad \tau = -\frac{1}{\norm{\vb{v}}}\frac{d\vb{B}}{dt} \cdot \vb{N} .
    \end{gathered}
    \]

    \(\vb{T}\), \(\vb{N}\), \(\vb{B}\) are mutually orthogonal unit vectors forming a right-handed frame, so also \(\vb{N} = \vb{B} \times \vb{T}\). Other forms:

    \[
    \vb{B} = \frac{\vb{v} \times \vb{a}}{\norm{\vb{v} \times \vb{a}}}, \qquad \tau = \frac{(\vb{v} \times \vb{a}) \cdot \vb{a}'}{\norm{\vb{v} \times \vb{a}}^2} .
    \]

    A curve that lies in a plane has constant \(\vb{B}\) (a unit normal of the plane) and \(\tau = 0\).

    *When to use:* Exercises 59–63.

## Solutions

### Exercise 1

**Task.** True or false? (a) If \(\vb{r}(t) = \ang{\cos t, e^t, t} + \vb{C}\) and \(\vb{r}(0) = \ang{0, 0, 0}\), then \(\vb{C} = \ang{0, 0, 0}\). (b) A circle of radius \(5\) has curvature \(\kappa = \frac15\). (c) The graph of \(\vb{r}(t) = \ang{3\cos t, 0, 6\sin t}\) is an ellipse in the \(xz\)-plane. (d) If \(\vb{r}'(t) = \vb{0}\), then \(\vb{r}(t) = \ang{a, b, c}\) for real numbers \(a\), \(b\), \(c\). (e) \(\vb{r}(t) = \ang{5\cos t, 12\cos t, 13\sin t}\) has arc length as a parameter. (f) On a smooth curve the position vector and the principal unit normal are always parallel.

??? success "Solution"
    **(a) False.** Put \(t = 0\): \(\cos 0 = 1\), \(e^0 = 1\), so

    \[
    \vb{r}(0) = \ang{1, 1, 0} + \vb{C} = \ang{0, 0, 0} \quad\Longrightarrow\quad \vb{C} = \ang{-1, -1, 0} \ne \ang{0, 0, 0} .
    \]

    \[
    \boxed{\text{False: } \vb{C} = \ang{-1, -1, 0}}
    \]

    **(b) True.** Parameterize the circle as \(\vb{r}(t) = \ang{5\cos t, 5\sin t}\). Then \(\vb{r}'(t) = \ang{-5\sin t, 5\cos t}\) and \(\norm{\vb{r}'(t)} = \sqrt{25\sin^2 t + 25\cos^2 t} = 5\), so \(\vb{T}(t) = \ang{-\sin t, \cos t}\), \(\vb{T}'(t) = \ang{-\cos t, -\sin t}\), \(\norm{\vb{T}'(t)} = 1\), and

    \[
    \kappa = \frac{\norm{\vb{T}'(t)}}{\norm{\vb{r}'(t)}} = \frac{1}{5} .
    \]

    \[
    \boxed{\text{True: } \kappa = \tfrac15}
    \]

    **(c) True.** The \(y\)-component is always \(0\), so the curve lies in the \(xz\)-plane. With \(x = 3\cos t\) and \(z = 6\sin t\),

    \[
    \left(\frac{x}{3}\right)^2 + \left(\frac{z}{6}\right)^2 = \cos^2 t + \sin^2 t = 1,
    \]

    an ellipse with semi-axes \(3\) (along \(x\)) and \(6\) (along \(z\)). As \(t\) runs over an interval of length \(2\pi\) every point of this ellipse is reached.

    \[
    \boxed{\text{True: } \tfrac{x^2}{9} + \tfrac{z^2}{36} = 1,\ y = 0}
    \]

    **(d) True.** If \(\vb{r}'(t) = \ang{f'(t), g'(t), h'(t)} = \vb{0}\) on an interval, then \(f' = g' = h' = 0\) there. A function with zero derivative on an interval is constant (Mean Value Theorem), so \(f(t) = a\), \(g(t) = b\), \(h(t) = c\) for real numbers \(a\), \(b\), \(c\). (The statement assumes, as usual, that \(t\) runs over an interval.)

    \[
    \boxed{\text{True: } \vb{r}(t) = \ang{a, b, c}}
    \]

    **(e) False.** Arc length is the parameter only if \(\norm{\vb{r}'(t)} = 1\) for every \(t\). Here

    \[
    \begin{gathered}
    \vb{r}'(t) = \ang{-5\sin t, -12\sin t, 13\cos t}, \\
    \norm{\vb{r}'(t)}^2 = 25\sin^2 t + 144\sin^2 t + 169\cos^2 t = 169\sin^2 t + 169\cos^2 t = 169,
    \end{gathered}
    \]

    so \(\norm{\vb{r}'(t)} = 13 \ne 1\). (The curve \(\vb{r}(s/13)\) would have arc length as a parameter.)

    \[
    \boxed{\text{False: } \norm{\vb{r}'(t)} = 13}
    \]

    **(f) False.** Counterexample: the circle of radius \(1\) centered at \((2, 0)\), \(\vb{r}(t) = \ang{2 + \cos t, \sin t}\). Then \(\vb{r}'(t) = \ang{-\sin t, \cos t}\) has length \(1\), so

    \[
    \vb{T}(t) = \ang{-\sin t, \cos t}, \qquad \vb{T}'(t) = \ang{-\cos t, -\sin t}, \qquad \vb{N}(t) = \frac{\vb{T}'(t)}{\norm{\vb{T}'(t)}} = \ang{-\cos t, -\sin t} .
    \]

    At \(t = \frac{\pi}{2}\): \(\vb{r} = \ang{2, 1}\) and \(\vb{N} = \ang{0, -1}\). Two plane vectors \(\ang{p, q}\), \(\ang{m, n}\) are parallel only if \(pn - qm = 0\); here \(2\cdot(-1) - 1\cdot 0 = -2 \ne 0\). The normal points to the center of the circle, not to the origin.

    \[
    \boxed{\text{False: } \vb{r}(\tfrac{\pi}{2}) = \ang{2, 1} \text{ and } \vb{N}(\tfrac{\pi}{2}) = \ang{0, -1} \text{ are not parallel}}
    \]

### Exercise 2

**Task.** Describe the set of points with \(x^2 + z^2 = 1\) and \(y = 2\).

??? success "Solution"
    **First equation.** \(x^2 + z^2 = 1\) does not involve \(y\), so in space it is a circular cylinder of radius \(1\) whose axis is the \(y\)-axis.

    **Second equation.** \(y = 2\) is the plane parallel to the \(xz\)-plane, \(2\) units to the right of it.

    **Intersection.** In the plane \(y = 2\) the cylinder cuts out the points at distance \(1\) from the point \((0, 2, 0)\) where the axis meets the plane. A parameterization is \(\vb{r}(t) = \ang{\cos t, 2, \sin t}\), \(0 \le t \le 2\pi\): it gives \(y = 2\) and \(x^2 + z^2 = \cos^2 t + \sin^2 t = 1\).

    ![The circle of radius 1 centered at (0, 2, 0) in the plane y = 2 (red), on the cylinder x² + z² = 1 (light gray).](../figures/14-review-ex02.svg){ .figure }

    \[
    \boxed{\text{the circle of radius } 1 \text{ centered at } (0, 2, 0) \text{ in the plane } y = 2}
    \]

### Method for Exercises 3–6

Eliminate \(t\) to find an equation (or two) satisfied by the components, which names the shape. Then compute a few points, including the endpoints of the parameter interval, to see where the curve starts and which way it goes. In the figures the curve is red, the arrowheads show the direction of increasing \(t\), and a dot marks the start.

### Exercise 3

**Task.** Sketch \(\vb{r}(t) = (2t + 1)\vb{i} + t\vb{j}\) and give its orientation.

??? success "Solution"
    **Eliminate \(t\).** \(x = 2t + 1\) and \(y = t\). Substitute \(t = y\) into the first: \(x = 2y + 1\), or

    \[
    y = \frac{x - 1}{2} .
    \]

    This is a line with slope \(\frac12\) through \((1, 0)\). Every real \(t\) is allowed, so the whole line is traced.

    **Points.** \(t = -1\): \((-1, -1)\); \(t = 0\): \((1, 0)\); \(t = 1\): \((3, 1)\).

    **Orientation.** As \(t\) increases, \(x\) and \(y\) both increase: the line is traced from lower left to upper right, in the direction of \(\vb{r}'(t) = \ang{2, 1}\).

    ![The line y = (x − 1)/2 traced from lower left to upper right; the points for t = −1, 0, 1 are marked.](../figures/14-review-ex03.svg){ .figure }

    \[
    \boxed{\text{the line } y = \tfrac{x - 1}{2}, \text{ traced in the direction } \ang{2, 1}}
    \]

### Exercise 4

**Task.** Sketch \(\vb{r}(t) = \ang{\cos t, 1 + \cos^2 t}\), \(0 \le t \le \frac{\pi}{2}\), and give its orientation.

??? success "Solution"
    **Eliminate \(t\).** \(x = \cos t\), so \(y = 1 + \cos^2 t = 1 + x^2\). The curve lies on the parabola \(y = 1 + x^2\).

    **Which part.** For \(0 \le t \le \frac{\pi}{2}\), \(x = \cos t\) decreases from \(\cos 0 = 1\) to \(\cos\frac{\pi}{2} = 0\), so only the piece with \(0 \le x \le 1\) is traced.

    **Points.** \(t = 0\): \((1, 2)\) (start); \(t = \frac{\pi}{3}\): \(\left(\frac12, \frac54\right)\); \(t = \frac{\pi}{2}\): \((0, 1)\) (end).

    **Orientation.** From \((1, 2)\) down the parabola to its vertex \((0, 1)\).

    ![The arc of the parabola y = 1 + x² from (1, 2) to (0, 1), traced toward the vertex.](../figures/14-review-ex04.svg){ .figure }

    \[
    \boxed{\text{the arc of } y = 1 + x^2 \text{ from } (1, 2) \text{ to } (0, 1)}
    \]

### Exercise 5

**Task.** Sketch \(\vb{r}(t) = 4\cos t\,\vb{i} + \vb{j} + 4\sin t\,\vb{k}\), \(0 \le t \le 2\pi\), and give its orientation.

??? success "Solution"
    **Eliminate \(t\).** \(x = 4\cos t\), \(y = 1\), \(z = 4\sin t\), so

    \[
    x^2 + z^2 = 16\cos^2 t + 16\sin^2 t = 16, \qquad y = 1 .
    \]

    The curve is the circle of radius \(4\) centered at \((0, 1, 0)\) in the plane \(y = 1\), traced once for \(0 \le t \le 2\pi\).

    **Points.** \(t = 0\): \((4, 1, 0)\) (start and end); \(t = \frac{\pi}{2}\): \((0, 1, 4)\); \(t = \pi\): \((-4, 1, 0)\); \(t = \frac{3\pi}{2}\): \((0, 1, -4)\).

    **Orientation.** From the positive \(x\)-direction up to the positive \(z\)-direction, then to the negative \(x\)-direction: counterclockwise when the \(xz\)-plane is drawn with \(x\) to the right and \(z\) up.

    ![The circle of radius 4 centered at (0, 1, 0) in the plane y = 1, starting at (4, 1, 0) and passing through (0, 1, 4).](../figures/14-review-ex05.svg){ .figure }

    \[
    \boxed{\text{circle } x^2 + z^2 = 16,\ y = 1, \text{ from } (4, 1, 0) \text{ through } (0, 1, 4)}
    \]

### Exercise 6

**Task.** Sketch \(\vb{r}(t) = e^t\vb{i} + 2e^t\vb{j} + \vb{k}\), \(t \ge 0\), and give its orientation.

??? success "Solution"
    **Eliminate \(t\).** \(x = e^t\), \(y = 2e^t = 2x\), \(z = 1\). The curve lies on the line \(y = 2x\), \(z = 1\).

    **Which part.** For \(t \ge 0\), \(x = e^t \ge e^0 = 1\), and \(x \to \infty\) as \(t \to \infty\). So the curve is the ray that starts at \((1, 2, 1)\) and goes on forever.

    **Points.** \(t = 0\): \((1, 2, 1)\); \(t = \ln 2\): \((2, 4, 1)\); \(t = \ln 3\): \((3, 6, 1)\).

    **Orientation.** Away from \((1, 2, 1)\) in the direction \(\ang{1, 2, 0}\) (since \(\vb{r}'(t) = e^t\ang{1, 2, 0}\)), with increasing speed.

    ![The ray starting at (1, 2, 1) in the direction ⟨1, 2, 0⟩, in the plane z = 1.](../figures/14-review-ex06.svg){ .figure }

    \[
    \boxed{\text{the ray from } (1, 2, 1) \text{ in the direction } \ang{1, 2, 0} \text{ in the plane } z = 1}
    \]

### Exercise 7

**Task.** A sphere \(S\) and a plane \(P\) meet along \(\vb{r}(t) = \sin t\,\vb{i} + \sqrt2\cos t\,\vb{j} + \sin t\,\vb{k}\), \(0 \le t \le 2\pi\). Find equations for \(S\) and \(P\) and describe the curve.

??? success "Solution"
    **Sphere.** Add the squares of the components:

    \[
    x^2 + y^2 + z^2 = \sin^2 t + 2\cos^2 t + \sin^2 t = 2\sin^2 t + 2\cos^2 t = 2 .
    \]

    Every point of the curve lies on the sphere of radius \(\sqrt2\) centered at the origin.

    **Plane.** The first and third components are equal, \(x = \sin t = z\), so every point lies on the plane \(x - z = 0\).

    **The curve.** The plane \(x = z\) passes through the center \((0, 0, 0)\) of the sphere, so it cuts the sphere in a great circle: a circle of radius \(\sqrt2\) centered at the origin. The parameterization traces it once; it starts at \(\vb{r}(0) = (0, \sqrt2, 0)\) and passes through \(\vb{r}(\frac{\pi}{2}) = (1, 0, 1)\).

    (Other answers are possible: many surfaces contain this circle. These are the simplest sphere and plane.)

    ![The great circle (red) where the plane x = z cuts the sphere x² + y² + z² = 2 (light gray), starting at (0, √2, 0).](../figures/14-review-ex07.svg){ .figure }

    \[
    \boxed{S: x^2 + y^2 + z^2 = 2, \quad P: x - z = 0, \quad \text{a circle of radius } \sqrt2 \text{ centered at the origin}}
    \]

### Exercise 8

**Task.** Find \(\vb{r}(t)\) for the line segment from \(P(2, -3, 0)\) to \(Q(1, 4, 9)\).

??? success "Solution"
    **Formula.** Segment from \(P\) to \(Q\): \(\vb{r}(t) = \overrightarrow{OP} + t\,\overrightarrow{PQ}\), \(0 \le t \le 1\).

    **Direction.**

    \[
    \overrightarrow{PQ} = \ang{1 - 2, 4 - (-3), 9 - 0} = \ang{-1, 7, 9} .
    \]

    **Substitute.**

    \[
    \vb{r}(t) = \ang{2, -3, 0} + t\ang{-1, 7, 9} = \ang{2 - t, -3 + 7t, 9t} .
    \]

    **Check.** \(\vb{r}(0) = \ang{2, -3, 0}\) is \(P\) and \(\vb{r}(1) = \ang{1, 4, 9}\) is \(Q\). \(\checkmark\)

    \[
    \boxed{\vb{r}(t) = \ang{2 - t, -3 + 7t, 9t}, \quad 0 \le t \le 1}
    \]

### Exercise 9

**Task.** Find \(\vb{r}(t)\) for the line through \(P(4, -2, 3)\) orthogonal to the lines \(\vb{R}(t) = \ang{t, 5t, 2t}\) and \(\vb{S}(t) = \ang{t + 1, -1, 3t - 1}\).

??? success "Solution"
    **Directions of the given lines.** The coefficients of \(t\) give \(\vb{d}_1 = \ang{1, 5, 2}\) for \(\vb{R}\) and \(\vb{d}_2 = \ang{1, 0, 3}\) for \(\vb{S}\).

    **Direction of the new line.** It must be orthogonal to both \(\vb{d}_1\) and \(\vb{d}_2\); the cross product is such a vector:

    \[
    \begin{aligned}
    \vb{d}_1 \times \vb{d}_2 &= \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ 1 & 5 & 2 \\ 1 & 0 & 3 \end{vmatrix} \\
    &= \begin{vmatrix} 5 & 2 \\ 0 & 3 \end{vmatrix}\vb{i} - \begin{vmatrix} 1 & 2 \\ 1 & 3 \end{vmatrix}\vb{j} + \begin{vmatrix} 1 & 5 \\ 1 & 0 \end{vmatrix}\vb{k} \\
    &= \bigl(5\cdot 3 - 2\cdot 0\bigr)\vb{i} - \bigl(1\cdot 3 - 2\cdot 1\bigr)\vb{j} + \bigl(1\cdot 0 - 5\cdot 1\bigr)\vb{k} \\
    &= \bigl(15 - 0\bigr)\vb{i} - \bigl(3 - 2\bigr)\vb{j} + \bigl(0 - 5\bigr)\vb{k} \\
    &= 15\vb{i} - \vb{j} - 5\vb{k} = \ang{15, -1, -5} .
    \end{aligned}
    \]

    **Check.** \(\ang{15, -1, -5} \cdot \ang{1, 5, 2} = 15 - 5 - 10 = 0\) and \(\ang{15, -1, -5} \cdot \ang{1, 0, 3} = 15 + 0 - 15 = 0\). \(\checkmark\)

    **Line.**

    \[
    \vb{r}(t) = \ang{4, -2, 3} + t\ang{15, -1, -5} = \ang{4 + 15t, -2 - t, 3 - 5t} .
    \]

    \[
    \boxed{\vb{r}(t) = \ang{4 + 15t, -2 - t, 3 - 5t}, \quad t \text{ real}}
    \]

### Exercise 10

**Task.** Find \(\vb{r}(t)\) for the circle of radius \(3\) centered at \((2, 1, 0)\) in the plane \(y = 1\).

??? success "Solution"
    **Formula.** In the plane \(y = 1\) the free coordinates are \(x\) and \(z\). A circle of radius \(3\) about \((x, z) = (2, 0)\) is \(x = 2 + 3\cos t\), \(z = 0 + 3\sin t\).

    \[
    \vb{r}(t) = \ang{2 + 3\cos t, 1, 3\sin t}, \qquad 0 \le t \le 2\pi .
    \]

    **Check.** \(y = 1\) for all \(t\), and the distance to the center is

    \[
    \sqrt{(3\cos t)^2 + 0^2 + (3\sin t)^2} = \sqrt{9} = 3 . \ \checkmark
    \]

    \[
    \boxed{\vb{r}(t) = \ang{2 + 3\cos t, 1, 3\sin t}, \quad 0 \le t \le 2\pi}
    \]

### Exercise 11

**Task.** Find \(\vb{r}(t)\) for the ellipse in the plane \(x = 2\) with \(\frac{y^2}{9} + \frac{z^2}{16} = 1\).

??? success "Solution"
    **Formula.** Put \(\frac{y}{3} = \cos t\) and \(\frac{z}{4} = \sin t\); then \(\frac{y^2}{9} + \frac{z^2}{16} = \cos^2 t + \sin^2 t = 1\). Keep \(x = 2\).

    \[
    \boxed{\vb{r}(t) = \ang{2, 3\cos t, 4\sin t}, \quad 0 \le t \le 2\pi}
    \]

### Exercise 12

**Task.** Find \(\vb{r}(t)\) for the curve whose projection on the \(xy\)-plane is \(y = x^2\) and whose projection on the \(xz\)-plane is \(z = x\).

??? success "Solution"
    **Choose the parameter.** Let \(x = t\). The projection on the \(xy\)-plane forces \(y = x^2 = t^2\); the projection on the \(xz\)-plane forces \(z = x = t\).

    \[
    \vb{r}(t) = \ang{t, t^2, t}, \qquad t \text{ real} .
    \]

    **Check.** Dropping \(z\) gives \(\ang{t, t^2}\), on \(y = x^2\); dropping \(y\) gives \(\ang{t, t}\), on \(z = x\). \(\checkmark\)

    \[
    \boxed{\vb{r}(t) = \ang{t, t^2, t}}
    \]

### Exercise 13

**Task.** Find \(\vb{r}(t)\) for the curve whose projection on the \(xy\)-plane is the unit circle \(x^2 + y^2 = 1\) and whose projection on the \(yz\)-plane is the segment \(z = y\), \(-1 \le y \le 1\).

??? success "Solution"
    **Choose the parameter.** Use the unit circle: \(x = \cos t\), \(y = \sin t\), \(0 \le t \le 2\pi\). The projection on the \(yz\)-plane forces \(z = y = \sin t\).

    \[
    \vb{r}(t) = \ang{\cos t, \sin t, \sin t}, \qquad 0 \le t \le 2\pi .
    \]

    **Check.** \(x^2 + y^2 = \cos^2 t + \sin^2 t = 1\); \(z = y\); and \(y = \sin t\) takes every value in \([-1, 1]\), so the whole segment is the projection. \(\checkmark\) (The curve is an ellipse in the plane \(z = y\).)

    \[
    \boxed{\vb{r}(t) = \ang{\cos t, \sin t, \sin t}, \quad 0 \le t \le 2\pi}
    \]

### Method for Exercises 14–15

Eliminate one variable between the two equations, parameterize the projection that remains, and get the last coordinate from one of the surfaces. Check the result in the other surface.

### Exercise 14

**Task.** Find \(\vb{r}(t)\) for the curve where \(z = x^2 - 5y^2\) and \(z = 10x^2 + 4y^2 - 36\) meet.

??? success "Solution"
    **Eliminate \(z\).** Set the two expressions for \(z\) equal:

    \[
    \begin{aligned}
    x^2 - 5y^2 &= 10x^2 + 4y^2 - 36 \\
    36 &= 9x^2 + 9y^2 \\
    x^2 + y^2 &= 4 .
    \end{aligned}
    \]

    The projection on the \(xy\)-plane is the circle of radius \(2\): \(x = 2\cos t\), \(y = 2\sin t\).

    **Third coordinate** from the first surface:

    \[
    z = x^2 - 5y^2 = 4\cos^2 t - 20\sin^2 t .
    \]

    **Check in the second surface.** \(10x^2 + 4y^2 - 36 = 40\cos^2 t + 16\sin^2 t - 36(\cos^2 t + \sin^2 t) = 4\cos^2 t - 20\sin^2 t\). \(\checkmark\)

    ![The curve of intersection (red) lies on the cylinder x² + y² = 4 (light gray); it rises to z = 4 above the x-axis and drops to z = −20 above the y-axis. The z-axis is drawn to a smaller scale.](../figures/14-review-ex14.svg){ .figure }

    \[
    \boxed{\vb{r}(t) = \ang{2\cos t, 2\sin t, 4\cos^2 t - 20\sin^2 t}, \quad 0 \le t \le 2\pi}
    \]

### Exercise 15

**Task.** Find \(\vb{r}(t)\) for the curve where \(x^2 + 7y^2 + 2z^2 = 9\) and \(z = y\) meet.

??? success "Solution"
    **Eliminate \(z\).** Put \(z = y\) into the first equation:

    \[
    x^2 + 7y^2 + 2y^2 = 9 \quad\Longrightarrow\quad x^2 + 9y^2 = 9 \quad\Longrightarrow\quad \frac{x^2}{9} + y^2 = 1 .
    \]

    The projection on the \(xy\)-plane is an ellipse: \(x = 3\cos t\), \(y = \sin t\).

    **Third coordinate.** \(z = y = \sin t\).

    **Check.** \(x^2 + 7y^2 + 2z^2 = 9\cos^2 t + 7\sin^2 t + 2\sin^2 t = 9(\cos^2 t + \sin^2 t) = 9\). \(\checkmark\)

    \[
    \boxed{\vb{r}(t) = \ang{3\cos t, \sin t, \sin t}, \quad 0 \le t \le 2\pi}
    \]

### Steps for Exercises 16–19

For each function: (a) find \(\lim_{t \to 0}\vb{r}(t)\) and \(\lim_{t \to \infty}\vb{r}(t)\), if they exist; (b) find \(\vb{r}'(t)\) and \(\vb{r}'(0)\); (c) find \(\vb{r}''(t)\); (d) find \(\int \vb{r}(t)\dd t\). Everything is done component by component.

### Exercise 16

**Task.** Carry out steps (a)–(d) for \(\vb{r}(t) = \ang{t + 1, t^2 - 3}\).

??? success "Solution"
    **(a)** Both components are polynomials, hence continuous, so the limit at \(0\) is the value there:

    \[
    \lim_{t \to 0}\vb{r}(t) = \ang{0 + 1, 0 - 3} = \ang{1, -3} .
    \]

    As \(t \to \infty\), \(t + 1 \to \infty\) (and \(t^2 - 3 \to \infty\)), so \(\lim_{t \to \infty}\vb{r}(t)\) does not exist.

    \[
    \boxed{\lim_{t \to 0}\vb{r}(t) = \ang{1, -3}, \quad \lim_{t \to \infty}\vb{r}(t) \text{ does not exist}}
    \]

    **(b)** \(\frac{d}{dt}(t + 1) = 1\) and \(\frac{d}{dt}(t^2 - 3) = 2t\):

    \[
    \boxed{\vb{r}'(t) = \ang{1, 2t}, \quad \vb{r}'(0) = \ang{1, 0}}
    \]

    **(c)** Differentiate again:

    \[
    \boxed{\vb{r}''(t) = \ang{0, 2}}
    \]

    **(d)** \(\int (t + 1)\dd t = \frac{t^2}{2} + t\) and \(\int (t^2 - 3)\dd t = \frac{t^3}{3} - 3t\):

    \[
    \boxed{\int \vb{r}(t)\dd t = \ang{\frac{t^2}{2} + t, \frac{t^3}{3} - 3t} + \vb{C}}
    \]

### Exercise 17

**Task.** Carry out steps (a)–(d) for \(\vb{r}(t) = \ang{\dfrac{1}{2t + 1}, \dfrac{t}{t + 1}}\).

??? success "Solution"
    The domain is \(t \ne -\frac12\), \(t \ne -1\).

    **(a)** Both components are continuous at \(t = 0\):

    \[
    \lim_{t \to 0}\vb{r}(t) = \ang{\frac{1}{1}, \frac{0}{1}} = \ang{1, 0} .
    \]

    As \(t \to \infty\): \(\frac{1}{2t + 1} \to 0\), and dividing numerator and denominator by \(t\), \(\frac{t}{t + 1} = \frac{1}{1 + 1/t} \to \frac{1}{1 + 0} = 1\).

    \[
    \boxed{\lim_{t \to 0}\vb{r}(t) = \ang{1, 0}, \quad \lim_{t \to \infty}\vb{r}(t) = \ang{0, 1}}
    \]

    **(b)** First component, Chain Rule on \((2t + 1)^{-1}\): \(-(2t + 1)^{-2}\cdot 2 = -\frac{2}{(2t + 1)^2}\). Second component, Quotient Rule:

    \[
    \frac{d}{dt}\frac{t}{t + 1} = \frac{1\cdot(t + 1) - t\cdot 1}{(t + 1)^2} = \frac{1}{(t + 1)^2} .
    \]

    At \(t = 0\): \(-\frac{2}{1} = -2\) and \(\frac{1}{1} = 1\).

    \[
    \boxed{\vb{r}'(t) = \ang{-\frac{2}{(2t + 1)^2}, \frac{1}{(t + 1)^2}}, \quad \vb{r}'(0) = \ang{-2, 1}}
    \]

    **(c)** \(\frac{d}{dt}\big(-2(2t + 1)^{-2}\big) = -2\cdot(-2)(2t + 1)^{-3}\cdot 2 = \frac{8}{(2t + 1)^3}\) and \(\frac{d}{dt}(t + 1)^{-2} = -2(t + 1)^{-3}\).

    \[
    \boxed{\vb{r}''(t) = \ang{\frac{8}{(2t + 1)^3}, -\frac{2}{(t + 1)^3}}}
    \]

    **(d)** First component: substitute \(u = 2t + 1\), \(du = 2\dd t\):

    \[
    \int \frac{dt}{2t + 1} = \frac12\int\frac{du}{u} = \frac12\ln\norm{u} = \frac12\ln\norm{2t + 1} .
    \]

    Second component: write \(\frac{t}{t + 1} = \frac{(t + 1) - 1}{t + 1} = 1 - \frac{1}{t + 1}\), so

    \[
    \int \frac{t}{t + 1}\dd t = t - \ln\norm{t + 1} .
    \]

    \[
    \boxed{\int \vb{r}(t)\dd t = \ang{\frac12\ln\norm{2t + 1}, t - \ln\norm{t + 1}} + \vb{C}}
    \]

### Exercise 18

**Task.** Carry out steps (a)–(d) for \(\vb{r}(t) = \ang{e^{-2t}, te^{-t}, \tan^{-1} t}\).

??? success "Solution"
    **(a)** All three components are continuous at \(0\):

    \[
    \lim_{t \to 0}\vb{r}(t) = \ang{e^0, 0\cdot e^0, \tan^{-1} 0} = \ang{1, 0, 0} .
    \]

    As \(t \to \infty\): \(e^{-2t} \to 0\); \(te^{-t} = \frac{t}{e^t}\) has the form \(\frac{\infty}{\infty}\), and l'Hôpital's Rule gives \(\lim_{t \to \infty}\frac{1}{e^t} = 0\); \(\tan^{-1} t \to \frac{\pi}{2}\).

    \[
    \boxed{\lim_{t \to 0}\vb{r}(t) = \ang{1, 0, 0}, \quad \lim_{t \to \infty}\vb{r}(t) = \ang{0, 0, \frac{\pi}{2}}}
    \]

    **(b)** Chain Rule: \(\frac{d}{dt}e^{-2t} = -2e^{-2t}\). Product Rule: \(\frac{d}{dt}(te^{-t}) = 1\cdot e^{-t} + t\cdot(-e^{-t}) = (1 - t)e^{-t}\). And \(\frac{d}{dt}\tan^{-1} t = \frac{1}{1 + t^2}\). At \(t = 0\): \(-2\), \(1\), \(1\).

    \[
    \boxed{\vb{r}'(t) = \ang{-2e^{-2t}, (1 - t)e^{-t}, \frac{1}{1 + t^2}}, \quad \vb{r}'(0) = \ang{-2, 1, 1}}
    \]

    **(c)** \(\frac{d}{dt}(-2e^{-2t}) = 4e^{-2t}\). Product Rule: \(\frac{d}{dt}\big((1 - t)e^{-t}\big) = -e^{-t} + (1 - t)(-e^{-t}) = (t - 2)e^{-t}\). Chain Rule on \((1 + t^2)^{-1}\): \(-(1 + t^2)^{-2}\cdot 2t\).

    \[
    \boxed{\vb{r}''(t) = \ang{4e^{-2t}, (t - 2)e^{-t}, -\frac{2t}{(1 + t^2)^2}}}
    \]

    **(d)** First component: \(\int e^{-2t}\dd t = -\frac12 e^{-2t}\).

    Second component, integration by parts with \(u = t\), \(dv = e^{-t}\dd t\), \(du = dt\), \(v = -e^{-t}\):

    \[
    \int te^{-t}\dd t = -te^{-t} - \int (-e^{-t})\dd t = -te^{-t} - e^{-t} = -(t + 1)e^{-t} .
    \]

    Third component, integration by parts with \(u = \tan^{-1} t\), \(dv = dt\), \(du = \frac{dt}{1 + t^2}\), \(v = t\), then \(w = 1 + t^2\), \(dw = 2t\dd t\):

    \[
    \int \tan^{-1} t\dd t = t\tan^{-1} t - \int \frac{t}{1 + t^2}\dd t = t\tan^{-1} t - \frac12\int\frac{dw}{w} = t\tan^{-1} t - \frac12\ln(1 + t^2) .
    \]

    \[
    \boxed{\int \vb{r}(t)\dd t = \ang{-\frac12 e^{-2t}, -(t + 1)e^{-t}, t\tan^{-1} t - \frac12\ln(1 + t^2)} + \vb{C}}
    \]

### Exercise 19

**Task.** Carry out steps (a)–(d) for \(\vb{r}(t) = \ang{\sin 2t, 3\cos 4t, t}\).

??? success "Solution"
    **(a)** The components are continuous:

    \[
    \lim_{t \to 0}\vb{r}(t) = \ang{\sin 0, 3\cos 0, 0} = \ang{0, 3, 0} .
    \]

    As \(t \to \infty\), \(\sin 2t\) keeps oscillating between \(-1\) and \(1\) (and \(t \to \infty\)), so \(\lim_{t \to \infty}\vb{r}(t)\) does not exist.

    \[
    \boxed{\lim_{t \to 0}\vb{r}(t) = \ang{0, 3, 0}, \quad \lim_{t \to \infty}\vb{r}(t) \text{ does not exist}}
    \]

    **(b)** Chain Rule: \(\frac{d}{dt}\sin 2t = 2\cos 2t\), \(\frac{d}{dt}3\cos 4t = -12\sin 4t\), \(\frac{d}{dt}t = 1\). At \(t = 0\): \(2\), \(0\), \(1\).

    \[
    \boxed{\vb{r}'(t) = \ang{2\cos 2t, -12\sin 4t, 1}, \quad \vb{r}'(0) = \ang{2, 0, 1}}
    \]

    **(c)** \(\frac{d}{dt}2\cos 2t = -4\sin 2t\), \(\frac{d}{dt}(-12\sin 4t) = -48\cos 4t\), \(\frac{d}{dt}1 = 0\).

    \[
    \boxed{\vb{r}''(t) = \ang{-4\sin 2t, -48\cos 4t, 0}}
    \]

    **(d)** \(\int \sin 2t\dd t = -\frac12\cos 2t\), \(\int 3\cos 4t\dd t = \frac34\sin 4t\), \(\int t\dd t = \frac{t^2}{2}\).

    \[
    \boxed{\int \vb{r}(t)\dd t = \ang{-\frac12\cos 2t, \frac34\sin 4t, \frac{t^2}{2}} + \vb{C}}
    \]

### Exercise 20

**Task.** Evaluate \(\displaystyle\int_1^3 \left(6t^2\vb{i} + 4t\vb{j} + \frac{1}{t}\vb{k}\right)dt\).

??? success "Solution"
    **Antiderivatives.** \(\int 6t^2\dd t = 2t^3\), \(\int 4t\dd t = 2t^2\), \(\int \frac1t\dd t = \ln t\) (for \(t > 0\)).

    **Evaluate.**

    \[
    \begin{aligned}
    \int_1^3 6t^2\dd t &= 2\cdot 27 - 2\cdot 1 = 52, \\
    \int_1^3 4t\dd t &= 2\cdot 9 - 2\cdot 1 = 16, \\
    \int_1^3 \frac1t\dd t &= \ln 3 - \ln 1 = \ln 3 .
    \end{aligned}
    \]

    \[
    \boxed{52\,\vb{i} + 16\,\vb{j} + \ln 3\,\vb{k} = \ang{52, 16, \ln 3}}
    \]

### Exercise 21

**Task.** Evaluate \(\displaystyle\int_{-1}^1 \left(\sin\pi t\,\vb{i} + \vb{j} + \frac{2}{1 + t^2}\vb{k}\right)dt\).

??? success "Solution"
    **Antiderivatives.** \(\int \sin\pi t\dd t = -\frac{1}{\pi}\cos\pi t\), \(\int 1\dd t = t\), \(\int \frac{2}{1 + t^2}\dd t = 2\tan^{-1} t\).

    **Evaluate.**

    \[
    \begin{aligned}
    \int_{-1}^1 \sin\pi t\dd t &= -\frac{1}{\pi}\cos\pi + \frac{1}{\pi}\cos(-\pi) = \frac{1}{\pi} - \frac{1}{\pi} = 0, \\
    \int_{-1}^1 1\dd t &= 1 - (-1) = 2, \\
    \int_{-1}^1 \frac{2}{1 + t^2}\dd t &= 2\tan^{-1} 1 - 2\tan^{-1}(-1) = 2\cdot\frac{\pi}{4} + 2\cdot\frac{\pi}{4} = \pi .
    \end{aligned}
    \]

    (The first integral is also \(0\) because \(\sin\pi t\) is odd and the interval is symmetric.)

    \[
    \boxed{2\,\vb{j} + \pi\,\vb{k} = \ang{0, 2, \pi}}
    \]

### Data for Exercises 22–24

\(\vb{u}\) and \(\vb{v}\) are differentiable at \(t = 0\) with \(\vb{u}(0) = \ang{2, 7, 0}\), \(\vb{u}'(0) = \ang{3, 1, 2}\), \(\vb{v}(0) = \ang{3, -1, 0}\), \(\vb{v}'(0) = \ang{5, 0, 3}\). Each exercise uses one rule from the box "Derivative rules".

### Exercise 22

**Task.** Evaluate \(\dfrac{d}{dt}(\vb{u} \cdot \vb{v})\Big|_{t = 0}\) for the data above.

??? success "Solution"
    **Rule.** Dot Product Rule: \(\frac{d}{dt}(\vb{u} \cdot \vb{v}) = \vb{u}' \cdot \vb{v} + \vb{u} \cdot \vb{v}'\).

    **Substitute** \(t = 0\):

    \[
    \begin{aligned}
    \vb{u}'(0) \cdot \vb{v}(0) &= \ang{3, 1, 2} \cdot \ang{3, -1, 0} = 9 - 1 + 0 = 8, \\
    \vb{u}(0) \cdot \vb{v}'(0) &= \ang{2, 7, 0} \cdot \ang{5, 0, 3} = 10 + 0 + 0 = 10 .
    \end{aligned}
    \]

    \[
    \boxed{\frac{d}{dt}(\vb{u} \cdot \vb{v})\Big|_{t = 0} = 8 + 10 = 18}
    \]

### Exercise 23

**Task.** Evaluate \(\dfrac{d}{dt}(\vb{u} \times \vb{v})\Big|_{t = 0}\) for the data above.

??? success "Solution"
    **Rule.** Cross Product Rule: \(\frac{d}{dt}(\vb{u} \times \vb{v}) = \vb{u}' \times \vb{v} + \vb{u} \times \vb{v}'\), keeping the order of the factors.

    **First term.**

    \[
    \begin{aligned}
    \vb{u}'(0) \times \vb{v}(0) &= \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ 3 & 1 & 2 \\ 3 & -1 & 0 \end{vmatrix} \\
    &= \begin{vmatrix} 1 & 2 \\ -1 & 0 \end{vmatrix}\vb{i} - \begin{vmatrix} 3 & 2 \\ 3 & 0 \end{vmatrix}\vb{j} + \begin{vmatrix} 3 & 1 \\ 3 & -1 \end{vmatrix}\vb{k} \\
    &= \bigl(1\cdot 0 - 2\cdot (-1)\bigr)\vb{i} - \bigl(3\cdot 0 - 2\cdot 3\bigr)\vb{j} + \bigl(3\cdot (-1) - 1\cdot 3\bigr)\vb{k} \\
    &= \bigl(0 - (-2)\bigr)\vb{i} - \bigl(0 - 6\bigr)\vb{j} + \bigl(-3 - 3\bigr)\vb{k} \\
    &= 2\vb{i} + 6\vb{j} - 6\vb{k} = \ang{2, 6, -6} .
    \end{aligned}
    \]

    **Second term.**

    \[
    \begin{aligned}
    \vb{u}(0) \times \vb{v}'(0) &= \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ 2 & 7 & 0 \\ 5 & 0 & 3 \end{vmatrix} \\
    &= \begin{vmatrix} 7 & 0 \\ 0 & 3 \end{vmatrix}\vb{i} - \begin{vmatrix} 2 & 0 \\ 5 & 3 \end{vmatrix}\vb{j} + \begin{vmatrix} 2 & 7 \\ 5 & 0 \end{vmatrix}\vb{k} \\
    &= \bigl(7\cdot 3 - 0\cdot 0\bigr)\vb{i} - \bigl(2\cdot 3 - 0\cdot 5\bigr)\vb{j} + \bigl(2\cdot 0 - 7\cdot 5\bigr)\vb{k} \\
    &= \bigl(21 - 0\bigr)\vb{i} - \bigl(6 - 0\bigr)\vb{j} + \bigl(0 - 35\bigr)\vb{k} \\
    &= 21\vb{i} - 6\vb{j} - 35\vb{k} = \ang{21, -6, -35} .
    \end{aligned}
    \]

    **Add.**

    \[
    \ang{2, 6, -6} + \ang{21, -6, -35} = \ang{23, 0, -41} .
    \]

    \[
    \boxed{\frac{d}{dt}(\vb{u} \times \vb{v})\Big|_{t = 0} = \ang{23, 0, -41}}
    \]

### Exercise 24

**Task.** Evaluate \(\dfrac{d}{dt}\big(\vb{u}(e^{5t} - 1)\big)\Big|_{t = 0}\) for the data above.

??? success "Solution"
    **Rule.** Chain Rule with the inner function \(f(t) = e^{5t} - 1\), \(f'(t) = 5e^{5t}\):

    \[
    \frac{d}{dt}\vb{u}(f(t)) = \vb{u}'(f(t))\,f'(t) = \vb{u}'(e^{5t} - 1)\cdot 5e^{5t} .
    \]

    **Substitute** \(t = 0\): \(f(0) = e^0 - 1 = 0\) and \(f'(0) = 5\), so the value is \(5\,\vb{u}'(0) = 5\ang{3, 1, 2}\). (This uses \(\vb{u}'\) at \(0\), which is given.)

    \[
    \boxed{\frac{d}{dt}\big(\vb{u}(e^{5t} - 1)\big)\Big|_{t = 0} = \ang{15, 5, 10}}
    \]

### Method for Exercises 25–27

Integrate each component of \(\vb{r}'\), add one constant per component, and choose the constants so that \(\vb{r}\) has the given value.

### Exercise 25

**Task.** Find \(\vb{r}\) with \(\vb{r}'(t) = \ang{1, \sin 2t, \sec^2 t}\) and \(\vb{r}(0) = \ang{2, 2, 2}\).

??? success "Solution"
    **Integrate.** \(\int 1\dd t = t\), \(\int \sin 2t\dd t = -\frac12\cos 2t\), \(\int \sec^2 t\dd t = \tan t\):

    \[
    \vb{r}(t) = \ang{t + C_1, -\tfrac12\cos 2t + C_2, \tan t + C_3} .
    \]

    **Initial condition.** At \(t = 0\): \(\cos 0 = 1\), \(\tan 0 = 0\), so

    \[
    \ang{C_1, -\tfrac12 + C_2, C_3} = \ang{2, 2, 2} \quad\Longrightarrow\quad C_1 = 2, \quad C_2 = \tfrac52, \quad C_3 = 2 .
    \]

    **Domain.** \(\sec^2 t\) is defined on \(-\frac{\pi}{2} < t < \frac{\pi}{2}\), the interval that contains \(0\).

    \[
    \boxed{\vb{r}(t) = \ang{t + 2, \frac{5 - \cos 2t}{2}, \tan t + 2}, \quad -\tfrac{\pi}{2} < t < \tfrac{\pi}{2}}
    \]

### Exercise 26

**Task.** Find \(\vb{r}\) with \(\vb{r}'(t) = \ang{e^t, 2e^{2t}, 6e^{3t}}\) and \(\vb{r}(0) = \ang{1, 3, -1}\).

??? success "Solution"
    **Integrate.** \(\int e^t\dd t = e^t\), \(\int 2e^{2t}\dd t = e^{2t}\), \(\int 6e^{3t}\dd t = 2e^{3t}\):

    \[
    \vb{r}(t) = \ang{e^t + C_1, e^{2t} + C_2, 2e^{3t} + C_3} .
    \]

    **Initial condition.** At \(t = 0\) all exponentials equal \(1\):

    \[
    \ang{1 + C_1, 1 + C_2, 2 + C_3} = \ang{1, 3, -1} \quad\Longrightarrow\quad C_1 = 0, \quad C_2 = 2, \quad C_3 = -3 .
    \]

    \[
    \boxed{\vb{r}(t) = \ang{e^t, e^{2t} + 2, 2e^{3t} - 3}}
    \]

### Exercise 27

**Task.** Find \(\vb{r}\) with \(\vb{r}'(t) = \ang{\dfrac{4}{1 + t^2}, 2t + 1, 3t^2}\) and \(\vb{r}(1) = \ang{0, 0, 0}\).

??? success "Solution"
    **Integrate.** \(\int \frac{4}{1 + t^2}\dd t = 4\tan^{-1} t\), \(\int (2t + 1)\dd t = t^2 + t\), \(\int 3t^2\dd t = t^3\):

    \[
    \vb{r}(t) = \ang{4\tan^{-1} t + C_1, t^2 + t + C_2, t^3 + C_3} .
    \]

    **Initial condition.** At \(t = 1\): \(4\tan^{-1} 1 = 4\cdot\frac{\pi}{4} = \pi\), \(1 + 1 = 2\), \(1^3 = 1\):

    \[
    \ang{\pi + C_1, 2 + C_2, 1 + C_3} = \ang{0, 0, 0} \quad\Longrightarrow\quad C_1 = -\pi, \quad C_2 = -2, \quad C_3 = -1 .
    \]

    \[
    \boxed{\vb{r}(t) = \ang{4\tan^{-1} t - \pi, t^2 + t - 2, t^3 - 1}}
    \]

### Exercise 28

**Task.** Find \(\vb{T}(t)\) for \(\vb{r}(t) = \ang{8, 3\sin 2t, 3\cos 2t}\), \(0 \le t \le \pi\), and its value at \(t = \frac{\pi}{4}\).

??? success "Solution"
    **Tangent vector.**

    \[
    \vb{r}'(t) = \ang{0, 6\cos 2t, -6\sin 2t}, \qquad \norm{\vb{r}'(t)} = \sqrt{36\cos^2 2t + 36\sin^2 2t} = 6 .
    \]

    It is never \(\vb{0}\), so \(\vb{T}\) is defined everywhere.

    **Unit tangent.**

    \[
    \vb{T}(t) = \frac{\vb{r}'(t)}{\norm{\vb{r}'(t)}} = \ang{0, \cos 2t, -\sin 2t} .
    \]

    **At** \(t = \frac{\pi}{4}\): \(\cos\frac{\pi}{2} = 0\), \(\sin\frac{\pi}{2} = 1\).

    \[
    \boxed{\vb{T}(t) = \ang{0, \cos 2t, -\sin 2t}, \quad \vb{T}(\tfrac{\pi}{4}) = \ang{0, 0, -1}}
    \]

### Exercise 29

**Task.** Find \(\vb{T}(t)\) for \(\vb{r}(t) = \ang{2e^t, e^{2t}, t}\), \(0 \le t \le 2\pi\), and its value at \(t = 0\).

??? success "Solution"
    **Tangent vector.** \(\vb{r}'(t) = \ang{2e^t, 2e^{2t}, 1}\). Its length:

    \[
    \norm{\vb{r}'(t)}^2 = 4e^{2t} + 4e^{4t} + 1 = (2e^{2t})^2 + 2\cdot 2e^{2t}\cdot 1 + 1^2 = (2e^{2t} + 1)^2,
    \]

    so \(\norm{\vb{r}'(t)} = 2e^{2t} + 1\) (positive).

    **Unit tangent.**

    \[
    \vb{T}(t) = \frac{\ang{2e^t, 2e^{2t}, 1}}{2e^{2t} + 1} .
    \]

    **At** \(t = 0\): \(\frac{\ang{2, 2, 1}}{3}\), and indeed \(\norm{\ang{2, 2, 1}} = \sqrt{4 + 4 + 1} = 3\).

    \[
    \boxed{\vb{T}(t) = \frac{\ang{2e^t, 2e^{2t}, 1}}{2e^{2t} + 1}, \quad \vb{T}(0) = \ang{\frac23, \frac23, \frac13}}
    \]

### Exercise 30

**Task.** For \(\vb{r}(t) = \ang{\frac53 t^3 + 1, t^2 + 10t}\), \(t \ge 0\): (a) find the velocity and speed; (b) find the acceleration.

??? success "Solution"
    **(a)** Differentiate each component: \(\frac{d}{dt}\left(\frac53 t^3 + 1\right) = 5t^2\) and \(\frac{d}{dt}(t^2 + 10t) = 2t + 10\).

    \[
    \vb{v}(t) = \ang{5t^2, 2t + 10} .
    \]

    Speed: \((2t + 10)^2 = 4t^2 + 40t + 100\), so

    \[
    \norm{\vb{v}(t)} = \sqrt{25t^4 + 4t^2 + 40t + 100} .
    \]

    \[
    \boxed{\vb{v}(t) = \ang{5t^2, 2t + 10}, \quad \norm{\vb{v}(t)} = \sqrt{25t^4 + 4t^2 + 40t + 100}}
    \]

    **(b)** Differentiate \(\vb{v}\):

    \[
    \boxed{\vb{a}(t) = \ang{10t, 2}}
    \]

### Exercise 31

**Task.** For \(\vb{r}(t) = \ang{e^{4t} + 1, e^{4t}, \frac12 e^{4t} + 1}\), \(t \ge 0\): (a) find the velocity and speed; (b) find the acceleration.

??? success "Solution"
    **(a)** \(\frac{d}{dt}e^{4t} = 4e^{4t}\) (Chain Rule), so

    \[
    \vb{v}(t) = \ang{4e^{4t}, 4e^{4t}, 2e^{4t}} = 2e^{4t}\ang{2, 2, 1} .
    \]

    Speed: \(\norm{\vb{v}(t)} = 2e^{4t}\sqrt{4 + 4 + 1} = 2e^{4t}\cdot 3 = 6e^{4t}\).

    \[
    \boxed{\vb{v}(t) = \ang{4e^{4t}, 4e^{4t}, 2e^{4t}}, \quad \norm{\vb{v}(t)} = 6e^{4t}}
    \]

    **(b)**

    \[
    \boxed{\vb{a}(t) = \ang{16e^{4t}, 16e^{4t}, 8e^{4t}}}
    \]

    (The velocity always points in the direction \(\ang{2, 2, 1}\): the object moves along a straight line, speeding up.)

### Method for Exercises 32–33

\(\vb{v}(t) = \int \vb{a}(t)\dd t\) with the constants fixed by \(\vb{v}(0) = \ang{u_0, v_0}\); then \(\vb{r}(t) = \int \vb{v}(t)\dd t\) with the constants fixed by \(\vb{r}(0) = \ang{x_0, y_0}\).

### Exercise 32

**Task.** Find \(\vb{v}\) and \(\vb{r}\) for \(t \ge 0\) if \(\vb{a}(t) = \ang{1, 4}\), \(\vb{v}(0) = \ang{4, 3}\), \(\vb{r}(0) = \ang{0, 2}\).

??? success "Solution"
    **Velocity.** \(\vb{v}(t) = \ang{t + C_1, 4t + C_2}\); at \(t = 0\): \(\ang{C_1, C_2} = \ang{4, 3}\).

    \[
    \vb{v}(t) = \ang{t + 4, 4t + 3} .
    \]

    **Position.** \(\int (t + 4)\dd t = \frac{t^2}{2} + 4t\) and \(\int (4t + 3)\dd t = 2t^2 + 3t\), so

    \[
    \vb{r}(t) = \ang{\frac{t^2}{2} + 4t + D_1, 2t^2 + 3t + D_2};
    \]

    at \(t = 0\): \(\ang{D_1, D_2} = \ang{0, 2}\).

    \[
    \boxed{\vb{v}(t) = \ang{t + 4, 4t + 3}, \quad \vb{r}(t) = \ang{\frac{t^2}{2} + 4t, 2t^2 + 3t + 2}}
    \]

### Exercise 33

**Task.** Find \(\vb{v}\) and \(\vb{r}\) for \(t \ge 0\) if \(\vb{a}(t) = \ang{\cos t, 2\sin t}\), \(\vb{v}(0) = \ang{2, 1}\), \(\vb{r}(0) = \ang{1, 2}\).

??? success "Solution"
    **Velocity.** \(\int \cos t\dd t = \sin t\) and \(\int 2\sin t\dd t = -2\cos t\):

    \[
    \vb{v}(t) = \ang{\sin t + C_1, -2\cos t + C_2} .
    \]

    At \(t = 0\): \(\ang{0 + C_1, -2 + C_2} = \ang{2, 1}\), so \(C_1 = 2\), \(C_2 = 3\):

    \[
    \vb{v}(t) = \ang{\sin t + 2, 3 - 2\cos t} .
    \]

    **Position.** \(\int (\sin t + 2)\dd t = -\cos t + 2t\) and \(\int (3 - 2\cos t)\dd t = 3t - 2\sin t\):

    \[
    \vb{r}(t) = \ang{-\cos t + 2t + D_1, 3t - 2\sin t + D_2} .
    \]

    At \(t = 0\): \(\ang{-1 + D_1, D_2} = \ang{1, 2}\), so \(D_1 = 2\), \(D_2 = 2\).

    \[
    \boxed{\vb{v}(t) = \ang{2 + \sin t, 3 - 2\cos t}, \quad \vb{r}(t) = \ang{2t + 2 - \cos t, 3t - 2\sin t + 2}}
    \]

### Exercise 34

**Task.** Find all points on the ellipse \(\vb{r}(t) = \ang{1, 8\sin t, \cos t}\), \(0 \le t \le 2\pi\), where \(\vb{r}(t)\) and \(\vb{r}'(t)\) are orthogonal, and sketch the curve with tangent vectors.

??? success "Solution"
    **Derivative.** \(\vb{r}'(t) = \ang{0, 8\cos t, -\sin t}\).

    **Orthogonality condition.**

    \[
    \vb{r}(t) \cdot \vb{r}'(t) = 1\cdot 0 + 8\sin t\cdot 8\cos t + \cos t\cdot(-\sin t) = 64\sin t\cos t - \sin t\cos t = 63\sin t\cos t .
    \]

    **Solve** \(63\sin t\cos t = 0\): \(\sin t = 0\) gives \(t = 0, \pi, 2\pi\); \(\cos t = 0\) gives \(t = \frac{\pi}{2}, \frac{3\pi}{2}\).

    **Points.**

    \[
    \begin{gathered}
    t = 0 \text{ or } 2\pi: (1, 0, 1), \qquad t = \tfrac{\pi}{2}: (1, 8, 0), \\
    t = \pi: (1, 0, -1), \qquad t = \tfrac{3\pi}{2}: (1, -8, 0) .
    \end{gathered}
    \]

    **Why these points.** \(\frac{d}{dt}\norm{\vb{r}}^2 = 2\,\vb{r} \cdot \vb{r}'\), so orthogonality happens exactly where the distance from the origin has a critical point. These are the ends of the axes of the ellipse \(\frac{y^2}{64} + z^2 = 1\) in the plane \(x = 1\).

    **Sketch.** The \(x\)-component of \(\vb{r}'\) is \(0\), so \(\vb{r} \cdot \vb{r}'\) equals the dot product of the \(yz\)-parts. The figure shows the ellipse in the plane \(x = 1\) with the \(yz\)-part of \(\vb{r}\) (blue) and the tangent vector \(\vb{r}'\) (red, drawn at half length) at the four points, where they meet at right angles, and at \(t = \frac{\pi}{4}\), where they do not.

    ![The ellipse y²/64 + z² = 1 in the plane x = 1, with y to the right and z up. At (1, 8, 0), (1, 0, 1), (1, −8, 0) and (1, 0, −1) the position part (blue) and the tangent vector (red, half length) are perpendicular; at t = π/4 they are not.](../figures/14-review-ex34.svg){ .figure }

    \[
    \boxed{(1, 0, 1), \quad (1, 8, 0), \quad (1, 0, -1), \quad (1, -8, 0)}
    \]

### Setting for Exercises 35–36

The \(x\)-axis is horizontal, the \(y\)-axis points up, the ground is \(y = 0\), and only gravity acts (box "Motion in a gravitational field"). Each exercise asks for (a) the velocity and position vectors, (b) the time of flight and the range, (c) the maximum height.

### Exercise 35

**Task.** A baseball starts at \(\ang{x_0, y_0} = \ang{0, 3}\) ft, hit at \(60^\circ\) with initial speed \(80\) ft/s.

??? success "Solution"
    **Setup.** \(\vb{a} = \ang{0, -32}\), \(\vb{v}(0) = \ang{80\cos 60^\circ, 80\sin 60^\circ} = \ang{40, 40\sqrt3}\), \(\vb{r}(0) = \ang{0, 3}\).

    **(a)** Integrate \(\vb{a}\) and use \(\vb{v}(0)\); then integrate \(\vb{v}\) and use \(\vb{r}(0)\):

    \[
    \boxed{\vb{v}(t) = \ang{40, 40\sqrt3 - 32t}, \quad \vb{r}(t) = \ang{40t, 3 + 40\sqrt3\,t - 16t^2}}
    \]

    **(b)** Time of flight: \(y(t) = 0\), that is \(16t^2 - 40\sqrt3\,t - 3 = 0\). Quadratic formula, with \((40\sqrt3)^2 = 4800\) and \(4\cdot 16\cdot 3 = 192\):

    \[
    t = \frac{40\sqrt3 \pm \sqrt{4800 + 192}}{32} = \frac{40\sqrt3 \pm \sqrt{4992}}{32} = \frac{40\sqrt3 \pm 8\sqrt{78}}{32} = \frac{5\sqrt3 \pm \sqrt{78}}{4} .
    \]

    The minus sign gives a negative time; the positive root is \(T = \frac{5\sqrt3 + \sqrt{78}}{4} \approx 4.37\) s. Range: \(x(T) = 40T = 10\big(5\sqrt3 + \sqrt{78}\big)\).

    \[
    \boxed{T = \frac{5\sqrt3 + \sqrt{78}}{4} \approx 4.37 \text{ s}, \quad \text{range} = 10\big(5\sqrt3 + \sqrt{78}\big) \approx 174.9 \text{ ft}}
    \]

    **(c)** Vertical velocity \(40\sqrt3 - 32t = 0\) at \(t = \frac{40\sqrt3}{32} = \frac{5\sqrt3}{4}\). Then

    \[
    y = 3 + 40\sqrt3\cdot\frac{5\sqrt3}{4} - 16\cdot\frac{75}{16} = 3 + 150 - 75 = 78 .
    \]

    \[
    \boxed{\text{maximum height } 78 \text{ ft}}
    \]

### Exercise 36

**Task.** A rock is thrown from \(\ang{x_0, y_0} = \ang{0, 2}\) m at \(30^\circ\) above the horizontal with speed \(6\) m/s.

??? success "Solution"
    **Setup.** \(\vb{a} = \ang{0, -9.8}\), \(\vb{v}(0) = \ang{6\cos 30^\circ, 6\sin 30^\circ} = \ang{3\sqrt3, 3}\), \(\vb{r}(0) = \ang{0, 2}\).

    **(a)** Integrating twice with these initial values:

    \[
    \boxed{\vb{v}(t) = \ang{3\sqrt3, 3 - 9.8t}, \quad \vb{r}(t) = \ang{3\sqrt3\,t, 2 + 3t - 4.9t^2}}
    \]

    **(b)** Time of flight: \(4.9t^2 - 3t - 2 = 0\), so

    \[
    t = \frac{3 \pm \sqrt{9 + 4\cdot 4.9\cdot 2}}{9.8} = \frac{3 \pm \sqrt{48.2}}{9.8} .
    \]

    The positive root is \(T = \frac{3 + \sqrt{48.2}}{9.8} \approx 1.01\) s. Range: \(3\sqrt3\,T \approx 5.196\cdot 1.0146 \approx 5.27\) m.

    \[
    \boxed{T = \frac{3 + \sqrt{48.2}}{9.8} \approx 1.01 \text{ s}, \quad \text{range} \approx 5.27 \text{ m}}
    \]

    **(c)** \(3 - 9.8t = 0\) at \(t = \frac{3}{9.8}\). Then

    \[
    y = 2 + 3\cdot\frac{3}{9.8} - 4.9\cdot\frac{9}{9.8^2} = 2 + \frac{9}{9.8} - \frac{9}{2\cdot 9.8} = 2 + \frac{9}{19.6} = \frac{241}{98} .
    \]

    \[
    \boxed{\text{maximum height } \frac{241}{98} \approx 2.46 \text{ m}}
    \]

### Exercise 37

**Task.** A baseball is hit from \(2\) ft above home plate (the origin) with initial velocity \(\ang{40, 20, 40}\) ft/s; spin gives a horizontal acceleration of \(4\) ft/s\(^2\) to the east. The \(x\)-axis points east, the \(y\)-axis north, the \(z\)-axis up. (a) Find \(\vb{v}\) and \(\vb{r}\). (b) When does the ball land (three decimals)? (c) How far from home plate does it land (nearest foot)?

??? success "Solution"
    **Setup.** Gravity and spin give \(\vb{a} = \ang{4, 0, -32}\); \(\vb{v}(0) = \ang{40, 20, 40}\); \(\vb{r}(0) = \ang{0, 0, 2}\).

    **(a)** Integrate \(\vb{a}\): \(\vb{v}(t) = \ang{4t + 40, 20, -32t + 40}\) (the constants are the components of \(\vb{v}(0)\)). Integrate \(\vb{v}\): \(\int (4t + 40)\dd t = 2t^2 + 40t\), \(\int 20\dd t = 20t\), \(\int (40 - 32t)\dd t = 40t - 16t^2\); the constants come from \(\vb{r}(0)\).

    \[
    \boxed{\vb{v}(t) = \ang{40 + 4t, 20, 40 - 32t}, \quad \vb{r}(t) = \ang{40t + 2t^2, 20t, 2 + 40t - 16t^2}}
    \]

    **(b)** The ball lands when \(z = 0\): \(16t^2 - 40t - 2 = 0\), or \(8t^2 - 20t - 1 = 0\):

    \[
    t = \frac{20 \pm \sqrt{400 + 32}}{16} = \frac{20 \pm 12\sqrt3}{16} = \frac{5 \pm 3\sqrt3}{4} .
    \]

    The positive root is \(T = \frac{5 + 3\sqrt3}{4} \approx 2.549\) s.

    \[
    \boxed{T = \frac{5 + 3\sqrt3}{4} \approx 2.549 \text{ s}}
    \]

    **(c)** At \(T\): \(x = 40T + 2T^2 \approx 101.96 + 13.00 = 114.96\) ft and \(y = 20T \approx 50.98\) ft. Distance from home plate:

    \[
    \sqrt{x^2 + y^2} \approx \sqrt{114.96^2 + 50.98^2} \approx \sqrt{13215 + 2599} \approx 125.75 .
    \]

    \[
    \boxed{\approx 126 \text{ ft from home plate}}
    \]

### Exercise 38

**Task.** A projectile is fired from horizontal ground with initial speed \(40\) m/s. Which firing angles give a range of \(100\) m?

??? success "Solution"
    **Range formula.** With \(\vb{r}(0) = \ang{0, 0}\), speed \(V\), angle \(\alpha\): \(x = V\cos\alpha\,t\) and \(y = V\sin\alpha\,t - \frac12 g t^2\). Setting \(y = 0\) gives \(t\big(V\sin\alpha - \frac12 g t\big) = 0\), so the flight ends at \(T = \frac{2V\sin\alpha}{g}\), and

    \[
    \text{range} = V\cos\alpha\cdot\frac{2V\sin\alpha}{g} = \frac{V^2\cdot 2\sin\alpha\cos\alpha}{g} = \frac{V^2\sin 2\alpha}{g} .
    \]

    **Substitute** \(V = 40\), \(g = 9.8\), range \(100\):

    \[
    \frac{1600\sin 2\alpha}{9.8} = 100 \quad\Longrightarrow\quad \sin 2\alpha = \frac{980}{1600} = 0.6125 .
    \]

    **Solve** for \(0 < \alpha < 90^\circ\), so \(0 < 2\alpha < 180^\circ\): \(2\alpha = \sin^{-1} 0.6125 \approx 37.77^\circ\) or \(2\alpha = 180^\circ - 37.77^\circ = 142.23^\circ\).

    \[
    \boxed{\alpha = \tfrac12\sin^{-1} 0.6125 \approx 18.9^\circ \quad\text{or}\quad \alpha \approx 71.1^\circ}
    \]

    (The two angles add up to \(90^\circ\), as complementary angles give the same range.)

### Exercise 39

**Task.** A projectile is launched from the origin, \(50\) ft from a \(30\)-ft vertical cliff, with speed \(50\sqrt2\) ft/s at \(45^\circ\); the top of the cliff is horizontal and only gravity acts. (a) Where does it land on top of the cliff? (b) Maximum height? (c) Time of flight? (d) Integral for the length of the trajectory. (e) Approximate that length. (f) Which launch angles clear the edge of the cliff?

??? success "Solution"
    **Setup.** \(\vb{v}(0) = \ang{50\sqrt2\cos 45^\circ, 50\sqrt2\sin 45^\circ} = \ang{50, 50}\), \(\vb{a} = \ang{0, -32}\), \(\vb{r}(0) = \ang{0, 0}\). Integrating twice:

    \[
    \vb{v}(t) = \ang{50, 50 - 32t}, \qquad \vb{r}(t) = \ang{50t, 50t - 16t^2} .
    \]

    The cliff face is the segment \(x = 50\), \(0 \le y \le 30\), and the top is \(y = 30\) for \(x \ge 50\).

    ![My drawing of the setting: the cliff (gray) is 30 ft high with its face at x = 50; the trajectory (red) leaves the origin at 45°, passes the edge at height 34 ft, peaks at (78.1, 39.1) and lands on top at (115.8, 30).](../figures/14-review-ex39.svg){ .figure }

    **Does it clear the edge?** \(x = 50\) when \(t = 1\); then \(y = 50 - 16 = 34 > 30\). It passes above the edge.

    **(a)** It lands where \(y = 30\) on the way down: \(50t - 16t^2 = 30\), or \(16t^2 - 50t + 30 = 0\):

    \[
    t = \frac{50 \pm \sqrt{2500 - 1920}}{32} = \frac{50 \pm \sqrt{580}}{32} = \frac{25 \pm \sqrt{145}}{16} .
    \]

    The smaller root, \(t \approx 0.81\), has \(x \approx 40.5 < 50\) (the rising projectile at height \(30\), before the cliff). The landing time is the larger root, \(T = \frac{25 + \sqrt{145}}{16} \approx 2.315\) s, with \(x = 50T = \frac{25(25 + \sqrt{145})}{8} \approx 115.75\).

    \[
    \boxed{\text{lands at } \left(\tfrac{25(25 + \sqrt{145})}{8}, 30\right) \approx (115.8, 30)}
    \]

    **(b)** \(50 - 32t = 0\) at \(t = \frac{25}{16}\) (then \(x \approx 78.1 > 50\), above the top of the cliff):

    \[
    y = 50\cdot\frac{25}{16} - 16\cdot\frac{625}{256} = \frac{1250}{16} - \frac{625}{16} = \frac{625}{16} .
    \]

    \[
    \boxed{\text{maximum height } \frac{625}{16} \approx 39.1 \text{ ft}}
    \]

    **(c)** From part (a):

    \[
    \boxed{T = \frac{25 + \sqrt{145}}{16} \approx 2.315 \text{ s}}
    \]

    **(d)** Arc length theorem: \(\vb{r}'(t) = \ang{50, 50 - 32t}\) is continuous and the path is traced once (\(x\) increases), so

    \[
    \boxed{L = \int_0^{(25 + \sqrt{145})/16} \sqrt{2500 + (50 - 32t)^2}\dd t}
    \]

    **(e)** Numerical integration (Simpson's rule with many subintervals, confirmed by an adaptive method in the check script) gives

    \[
    \boxed{L \approx 128.7 \text{ ft}}
    \]

    **(f)** For a launch angle \(\alpha\) at the same speed: \(x = 50\sqrt2\cos\alpha\,t\), \(y = 50\sqrt2\sin\alpha\,t - 16t^2\). Since \(x\) increases, the projectile reaches \(x = 50\) once, at \(t = \frac{50}{50\sqrt2\cos\alpha} = \frac{1}{\sqrt2\cos\alpha}\). Its height there is

    \[
    y = 50\sqrt2\sin\alpha\cdot\frac{1}{\sqrt2\cos\alpha} - 16\cdot\frac{1}{2\cos^2\alpha} = 50\tan\alpha - 8\sec^2\alpha = 50\tan\alpha - 8(1 + \tan^2\alpha) .
    \]

    It clears the edge when this is at least \(30\). With \(u = \tan\alpha\):

    \[
    \begin{aligned}
    50u - 8 - 8u^2 &\ge 30 \\
    8u^2 - 50u + 38 &\le 0 \\
    4u^2 - 25u + 19 &\le 0 .
    \end{aligned}
    \]

    The roots are \(u = \frac{25 \pm \sqrt{625 - 304}}{8} = \frac{25 \pm \sqrt{321}}{8}\), about \(0.8854\) and \(5.3646\); the quadratic (opening upward) is \(\le 0\) between them. So \(\tan^{-1} 0.8854 \le \alpha \le \tan^{-1} 5.3646\).

    \[
    \boxed{\tan^{-1}\frac{25 - \sqrt{321}}{8} \le \alpha \le \tan^{-1}\frac{25 + \sqrt{321}}{8}, \quad\text{about } 41.5^\circ \le \alpha \le 79.4^\circ}
    \]

    (At the endpoints the projectile just touches the edge. \(45^\circ\) lies in this range, matching the check above.)

### Exercise 40

**Task.** A toddler on level ground throws a ball at \(30^\circ\) from a height of \(2\) ft; it lands \(10\) ft away. Find the initial speed.

??? success "Solution"
    **Setup.** Let \(V\) be the initial speed. With \(\vb{r}(0) = \ang{0, 2}\), \(\vb{v}(0) = \ang{V\cos 30^\circ, V\sin 30^\circ} = \ang{\frac{\sqrt3}{2}V, \frac12 V}\) and \(\vb{a} = \ang{0, -32}\):

    \[
    x(t) = \frac{\sqrt3}{2}Vt, \qquad y(t) = 2 + \frac12 Vt - 16t^2 .
    \]

    **Landing time.** \(x = 10\) when \(t = \frac{20}{\sqrt3\,V}\).

    **Height there is zero.**

    \[
    2 + \frac12 V\cdot\frac{20}{\sqrt3\,V} - 16\cdot\frac{400}{3V^2} = 0 \quad\Longrightarrow\quad 2 + \frac{10}{\sqrt3} = \frac{6400}{3V^2} .
    \]

    **Solve for** \(V\):

    \[
    V^2 = \frac{6400}{3\left(2 + \frac{10}{\sqrt3}\right)} = \frac{6400}{6 + 10\sqrt3}, \qquad V = \frac{80}{\sqrt{6 + 10\sqrt3}} \approx \frac{80}{4.829} \approx 16.6 .
    \]

    \[
    \boxed{V = \frac{80}{\sqrt{6 + 10\sqrt3}} \approx 16.6 \text{ ft/s}}
    \]

### Exercise 41

**Task.** Find approximately the point on \(\vb{r}(t) = \ang{t, t^2 + 1, 3t}\) closest to \(P(3, 1, 6)\).

??? success "Solution"
    **Distance squared.** The distance is smallest where its square is smallest:

    \[
    \begin{aligned}
    D(t) &= (t - 3)^2 + (t^2 + 1 - 1)^2 + (3t - 6)^2 \\
    &= t^2 - 6t + 9 + t^4 + 9t^2 - 36t + 36 \\
    &= t^4 + 10t^2 - 42t + 45 .
    \end{aligned}
    \]

    **Critical points.** \(D'(t) = 4t^3 + 20t - 42 = 0\), or \(2t^3 + 10t - 21 = 0\). The left side has derivative \(6t^2 + 10 > 0\), so it is increasing and has exactly one real root. \(D'' = 12t^2 + 20 > 0\), so that root gives the minimum, and since \(D \to \infty\) as \(t \to \pm\infty\) it is the absolute minimum.

    **Locate the root.** At \(t = 1.4\): \(2(2.744) + 14 - 21 = -1.512\); at \(t = 1.5\): \(6.75 + 15 - 21 = 0.75\). Newton's method from \(t = 1.5\) with \(f(t) = 2t^3 + 10t - 21\), \(f'(t) = 6t^2 + 10\):

    \[
    \begin{aligned}
    t_1 &= 1.5 - \frac{0.75}{23.5} \approx 1.46809, \\
    t_2 &= 1.46809 - \frac{f(1.46809)}{f'(1.46809)} \approx 1.46809 - \frac{0.0092}{22.932} \approx 1.46769 .
    \end{aligned}
    \]

    **Point.** \(t \approx 1.4677\): \(\big(1.4677, 1.4677^2 + 1, 3\cdot 1.4677\big) \approx (1.468, 3.154, 4.403)\). The distance is \(\sqrt{D(1.4677)} \approx 3.09\).

    \[
    \boxed{\approx (1.468, 3.154, 4.403), \quad \text{at distance} \approx 3.09}
    \]

### Exercise 42

**Task.** A basketball is shot at \(45^\circ\) from \(A(0, 8)\) and passes through the center \(B(18, 10)\) of the hoop (feet; only gravity acts). (a) Initial speed? (b) \(\vb{v}(0)\)? (c) \(\vb{r}(t)\) with \(\vb{r}(0) = \ang{0, 8}\). (d) The distance \(s(t)\) from the ball's center to the front of the hoop (hoop diameter \(18\) in). (e) The smallest such distance, in inches. (f) Is "the ball does not hit the front of the hoop" valid, for a ball of diameter \(9.23\) in?

??? success "Solution"
    **Setup.** Let \(V\) be the initial speed and \(w = V\cos 45^\circ = V\sin 45^\circ = \frac{V}{\sqrt2}\). Then \(\vb{v}(0) = \ang{w, w}\), \(\vb{a} = \ang{0, -32}\), and

    \[
    x(t) = wt, \qquad y(t) = 8 + wt - 16t^2 .
    \]

    **(a)** The ball reaches \(x = 18\) at \(t = \frac{18}{w}\) and must then have \(y = 10\):

    \[
    8 + w\cdot\frac{18}{w} - 16\cdot\frac{324}{w^2} = 10 \quad\Longrightarrow\quad 26 - \frac{5184}{w^2} = 10 \quad\Longrightarrow\quad w^2 = \frac{5184}{16} = 324 .
    \]

    So \(w = 18\) and \(V = 18\sqrt2\).

    \[
    \boxed{V = 18\sqrt2 \approx 25.5 \text{ ft/s}}
    \]

    **(b)**

    \[
    \boxed{\vb{v}(0) = \ang{18, 18}}
    \]

    **(c)**

    \[
    \boxed{\vb{r}(t) = \ang{18t, 8 + 18t - 16t^2}}
    \]

    The ball reaches \(B\) at \(t = 1\): \(\vb{r}(1) = \ang{18, 10}\). \(\checkmark\)

    ![My drawing of the shot: the path of the ball's center (red) from A(0, 8) through B(18, 10); the hoop is the segment from the front F(17.25, 10) to the back (18.75, 10). The hoop is drawn orange.](../figures/14-review-ex42.svg){ .figure }

    **(d)** The hoop has diameter \(18\) in \(= 1.5\) ft, so its front (the side toward the shooter) is \(0.75\) ft before the center: \(F(17.25, 10)\).

    \[
    \boxed{s(t) = \sqrt{(18t - 17.25)^2 + (8 + 18t - 16t^2 - 10)^2} = \sqrt{(18t - 17.25)^2 + (18t - 16t^2 - 2)^2}}
    \]

    **(e)** Minimize \(s^2\). Its derivative:

    \[
    \begin{aligned}
    \frac{d}{dt}s^2 &= 2(18t - 17.25)\cdot 18 + 2(18t - 16t^2 - 2)(18 - 32t) \\
    &= (648t - 621) + (1024t^3 - 1728t^2 + 776t - 72) \\
    &= 1024t^3 - 1728t^2 + 1424t - 693 .
    \end{aligned}
    \]

    (The middle line uses \((18t - 16t^2 - 2)(18 - 32t) = 512t^3 - 864t^2 + 388t - 36\).) This cubic has derivative \(3072t^2 - 3456t + 1424\), whose discriminant \(3456^2 - 4\cdot 3072\cdot 1424 < 0\), so the cubic is increasing and has one root. Newton's method from \(t = 1\) (value \(27\), slope \(1040\)) gives \(t \approx 0.974\), then \(t \approx 0.9731\). There

    \[
    s(0.9731) \approx \sqrt{(0.2658)^2 + (0.3650)^2} \approx 0.4515 \text{ ft} \approx 5.42 \text{ in} .
    \]

    \[
    \boxed{\text{closest distance} \approx 5.42 \text{ in}}
    \]

    **(f)** The ball's radius is \(\frac{9.23}{2} = 4.615\) in. The center never comes closer than about \(5.42\) in to the front of the hoop, more than the radius.

    \[
    \boxed{\text{Yes, valid: } 5.42 \text{ in} > 4.615 \text{ in (by about } 0.8 \text{ in)}}
    \]

### Method for Exercises 43–46

Check the hypotheses of the arc length theorem (continuous derivatives, curve traced once), compute \(\vb{r}'(t)\), simplify \(\norm{\vb{r}'(t)}\) (often to a perfect square), and integrate, showing every substitution and the new limits.

### Exercise 43

**Task.** Find the arc length of \(\vb{r}(t) = \ang{t^2, \frac{4\sqrt2}{3}t^{3/2}, 2t}\), \(1 \le t \le 3\).

??? success "Solution"
    **Hypotheses.** For \(t > 0\) all three components have continuous derivatives, and the curve is traced once because \(z = 2t\) increases.

    **Derivative.** \(\frac{d}{dt}\frac{4\sqrt2}{3}t^{3/2} = \frac{4\sqrt2}{3}\cdot\frac32 t^{1/2} = 2\sqrt2\,t^{1/2}\), so

    \[
    \vb{r}'(t) = \ang{2t, 2\sqrt2\,t^{1/2}, 2} .
    \]

    **Speed.**

    \[
    \norm{\vb{r}'(t)}^2 = 4t^2 + 8t + 4 = 4(t + 1)^2, \qquad \norm{\vb{r}'(t)} = 2(t + 1) = 2t + 2 \quad (t > 0) .
    \]

    **Integrate.**

    \[
    L = \int_1^3 (2t + 2)\dd t = \Big[t^2 + 2t\Big]_1^3 = (9 + 6) - (1 + 2) = 12 .
    \]

    \[
    \boxed{L = 12}
    \]

### Exercise 44

**Task.** Find the arc length of \(\vb{r}(t) = \ang{2t^{9/2}, t^3}\), \(0 \le t \le 2\).

??? success "Solution"
    **Hypotheses.** \(\vb{r}'\) (below) is continuous on \([0, 2]\), and the curve is traced once because \(y = t^3\) increases.

    **Derivative.** \(\vb{r}'(t) = \ang{2\cdot\frac92 t^{7/2}, 3t^2} = \ang{9t^{7/2}, 3t^2}\).

    **Speed.** Factor out \(9t^4\):

    \[
    \norm{\vb{r}'(t)} = \sqrt{81t^7 + 9t^4} = \sqrt{9t^4(9t^3 + 1)} = 3t^2\sqrt{9t^3 + 1} \quad (t \ge 0) .
    \]

    **Integrate.** Substitute \(u = 1 + 9t^3\), \(du = 27t^2\dd t\), so \(3t^2\dd t = \frac19\dd u\); \(t = 0 \to u = 1\), \(t = 2 \to u = 73\):

    \[
    L = \int_0^2 3t^2\sqrt{1 + 9t^3}\dd t = \frac19\int_1^{73} u^{1/2}\dd u = \frac19\cdot\frac23\Big[u^{3/2}\Big]_1^{73} = \frac{2}{27}\big(73^{3/2} - 1\big) .
    \]

    \[
    \boxed{L = \frac{2}{27}\big(73\sqrt{73} - 1\big) \approx 46.13}
    \]

### Exercise 45

**Task.** Find the arc length of \(\vb{r}(t) = \ang{\sin t, t + \cos t, 4t}\), \(0 \le t \le \frac{\pi}{2}\).

??? success "Solution"
    **Hypotheses.** \(\vb{r}'\) is continuous and \(z = 4t\) increases, so the curve is traced once.

    **Derivative.** \(\vb{r}'(t) = \ang{\cos t, 1 - \sin t, 4}\).

    **Speed.**

    \[
    \begin{aligned}
    \norm{\vb{r}'(t)}^2 &= \cos^2 t + (1 - 2\sin t + \sin^2 t) + 16 \\
    &= (\cos^2 t + \sin^2 t) + 1 - 2\sin t + 16 = 18 - 2\sin t .
    \end{aligned}
    \]

    **Integral.**

    \[
    L = \int_0^{\pi/2} \sqrt{18 - 2\sin t}\dd t .
    \]

    This integral has no elementary antiderivative (it is an elliptic integral), so it is evaluated numerically (Simpson's rule, confirmed with an adaptive method in the check script). As a rough check, the integrand runs from \(\sqrt{18} \approx 4.24\) down to \(\sqrt{16} = 4\), so \(L\) lies between \(4\cdot\frac{\pi}{2} \approx 6.28\) and \(4.24\cdot\frac{\pi}{2} \approx 6.66\).

    \[
    \boxed{L = \int_0^{\pi/2}\sqrt{18 - 2\sin t}\dd t \approx 6.42}
    \]

### Exercise 46

**Task.** Find the arc length of \(\vb{r}(t) = \ang{t, \ln\sec t, \ln(\sec t + \tan t)}\), \(0 \le t \le \frac{\pi}{4}\).

??? success "Solution"
    **Hypotheses.** On \([0, \frac{\pi}{4}]\), \(\sec t \ge 1\) and \(\sec t + \tan t \ge 1\), so the logarithms are defined and differentiable; \(x = t\) increases, so the curve is traced once.

    **Derivative.** Chain Rule:

    \[
    \begin{aligned}
    \frac{d}{dt}\ln\sec t &= \frac{\sec t\tan t}{\sec t} = \tan t, \\
    \frac{d}{dt}\ln(\sec t + \tan t) &= \frac{\sec t\tan t + \sec^2 t}{\sec t + \tan t} = \frac{\sec t(\tan t + \sec t)}{\sec t + \tan t} = \sec t .
    \end{aligned}
    \]

    So \(\vb{r}'(t) = \ang{1, \tan t, \sec t}\).

    **Speed.** Using \(1 + \tan^2 t = \sec^2 t\):

    \[
    \norm{\vb{r}'(t)}^2 = 1 + \tan^2 t + \sec^2 t = 2\sec^2 t, \qquad \norm{\vb{r}'(t)} = \sqrt2\sec t \quad (\sec t > 0) .
    \]

    **Integrate.** \(\int \sec t\dd t = \ln\norm{\sec t + \tan t}\):

    \[
    L = \sqrt2\int_0^{\pi/4}\sec t\dd t = \sqrt2\Big[\ln(\sec t + \tan t)\Big]_0^{\pi/4} = \sqrt2\big(\ln(\sqrt2 + 1) - \ln(1 + 0)\big) = \sqrt2\ln(1 + \sqrt2) .
    \]

    \[
    \boxed{L = \sqrt2\ln(1 + \sqrt2) \approx 1.246}
    \]

### Exercise 47

**Task.** A firework has acceleration \(\vb{a}(t) = \sqrt2\,\vb{j} + 2t\,\vb{k}\), \(0 \le t \le 3\), and \(\vb{v}(0) = \vb{i}\). (a) Find its velocity. (b) Find the length of its trajectory for \(0 \le t \le 3\).

??? success "Solution"
    **(a)** Integrate \(\vb{a} = \ang{0, \sqrt2, 2t}\): \(\vb{v}(t) = \ang{C_1, \sqrt2\,t + C_2, t^2 + C_3}\). At \(t = 0\): \(\ang{C_1, C_2, C_3} = \ang{1, 0, 0}\).

    \[
    \boxed{\vb{v}(t) = \ang{1, \sqrt2\,t, t^2}}
    \]

    **(b)** The length is the integral of the speed (arc length theorem; \(\vb{v}\) is continuous and the \(x\)-coordinate increases, so the path is traced once):

    \[
    \norm{\vb{v}(t)}^2 = 1 + 2t^2 + t^4 = (1 + t^2)^2, \qquad \norm{\vb{v}(t)} = 1 + t^2 .
    \]

    \[
    L = \int_0^3 (1 + t^2)\dd t = \Big[t + \frac{t^3}{3}\Big]_0^3 = 3 + 9 = 12 .
    \]

    \[
    \boxed{L = 12}
    \]

### Method for Exercises 48–49

Compute \(s(t) = \int_a^t \norm{\vb{r}'(u)}\dd u\) from the starting value \(a\) of \(t\), solve for \(t\) in terms of \(s\), and substitute. Check that the new function has speed \(1\).

### Exercise 48

**Task.** Write \(\vb{r}(t) = (1 + 4t)\vb{i} - 3t\,\vb{j}\), \(t \ge 1\), with arc length as the parameter.

??? success "Solution"
    **Speed.** \(\vb{r}'(t) = \ang{4, -3}\), \(\norm{\vb{r}'(t)} = \sqrt{16 + 9} = 5\).

    **Arc length from** \(t = 1\):

    \[
    s = \int_1^t 5\dd u = 5(t - 1) \quad\Longrightarrow\quad t = 1 + \frac{s}{5} .
    \]

    **Substitute.**

    \[
    \vb{r}_1(s) = \ang{1 + 4\left(1 + \frac{s}{5}\right), -3\left(1 + \frac{s}{5}\right)} = \ang{5 + \frac{4s}{5}, -3 - \frac{3s}{5}}, \qquad s \ge 0 .
    \]

    **Check.** \(\vb{r}_1'(s) = \ang{\frac45, -\frac35}\) has length \(\sqrt{\frac{16}{25} + \frac{9}{25}} = 1\), and \(\vb{r}_1(0) = \ang{5, -3} = \vb{r}(1)\). \(\checkmark\)

    \[
    \boxed{\vb{r}_1(s) = \ang{5 + \frac45 s, -3 - \frac35 s}, \quad s \ge 0}
    \]

### Exercise 49

**Task.** Write \(\vb{r}(t) = \ang{t^2, \frac{4\sqrt2}{3}t^{3/2}, 2t}\), \(t \ge 0\), with arc length as the parameter.

??? success "Solution"
    **Speed.** From Exercise 43, \(\norm{\vb{r}'(t)} = 2t + 2\) for \(t > 0\) (and the formula is continuous at \(0\)).

    **Arc length from** \(t = 0\):

    \[
    s = \int_0^t (2u + 2)\dd u = t^2 + 2t .
    \]

    **Solve for** \(t\): \(t^2 + 2t - s = 0\), so \(t = -1 \pm\sqrt{1 + s}\); since \(t \ge 0\), \(t = \sqrt{1 + s} - 1\).

    **Substitute.**

    \[
    \boxed{\vb{r}_1(s) = \ang{\big(\sqrt{1 + s} - 1\big)^2, \frac{4\sqrt2}{3}\big(\sqrt{1 + s} - 1\big)^{3/2}, 2\big(\sqrt{1 + s} - 1\big)}, \quad s \ge 0}
    \]

    **Check.** Chain Rule: \(\frac{dt}{ds} = \frac{1}{2\sqrt{1 + s}}\), so \(\norm{\vb{r}_1'(s)} = \norm{\vb{r}'(t)}\frac{dt}{ds} = (2t + 2)\cdot\frac{1}{2\sqrt{1 + s}} = \frac{2\sqrt{1 + s}}{2\sqrt{1 + s}} = 1\), using \(t + 1 = \sqrt{1 + s}\). \(\checkmark\)

### Exercise 50

**Task.** For the ellipse \(\vb{r}(t) = \ang{3\cos t, 4\sin t}\), \(0 \le t \le 2\pi\): (a) find \(\vb{r}'\), \(\vb{T}\), \(\vb{N}\); (b) where is \(\norm{\vb{r}'}\) largest and smallest? (c) where is the curvature largest and smallest, and how does this relate to (b)? (d) where are \(\vb{r}\) and \(\vb{N}\) parallel?

??? success "Solution"
    **(a)** Tangent vector and speed:

    \[
    \vb{r}'(t) = \ang{-3\sin t, 4\cos t}, \qquad \norm{\vb{r}'(t)} = \sqrt{9\sin^2 t + 16\cos^2 t} = \sqrt{9 + 7\cos^2 t} .
    \]

    Write \(D = 9 + 7\cos^2 t\), so \(\vb{T} = \vb{w}\,D^{-1/2}\) with \(\vb{w} = \ang{-3\sin t, 4\cos t}\), \(\vb{w}' = \ang{-3\cos t, -4\sin t}\), \(D' = -14\sin t\cos t\). By the "Useful step" (Product and Chain Rules), \(\vb{T}' = D^{-3/2}\big(D\,\vb{w}' - \frac12 D'\,\vb{w}\big)\), with \(-\frac12 D' = 7\sin t\cos t\):

    \[
    \begin{aligned}
    x\text{-part:}&\quad -3\cos t\,(9 + 7\cos^2 t) + 7\sin t\cos t\,(-3\sin t) \\
    &\quad = -27\cos t - 21\cos t(\cos^2 t + \sin^2 t) = -48\cos t, \\
    y\text{-part:}&\quad -4\sin t\,(9 + 7\cos^2 t) + 7\sin t\cos t\,(4\cos t) \\
    &\quad = -36\sin t - 28\sin t\cos^2 t + 28\sin t\cos^2 t = -36\sin t .
    \end{aligned}
    \]

    So \(\vb{T}'(t) = D^{-3/2}\ang{-48\cos t, -36\sin t} = 12D^{-3/2}\ang{-4\cos t, -3\sin t}\). Its length uses \(16\cos^2 t + 9\sin^2 t = 9 + 7\cos^2 t = D\): \(\norm{\vb{T}'(t)} = 12D^{-3/2}D^{1/2} = \frac{12}{D}\). Hence

    \[
    \boxed{\vb{r}' = \ang{-3\sin t, 4\cos t}, \quad \vb{T} = \frac{\ang{-3\sin t, 4\cos t}}{\sqrt{9 + 7\cos^2 t}}, \quad \vb{N} = \frac{\ang{-4\cos t, -3\sin t}}{\sqrt{9 + 7\cos^2 t}}}
    \]

    Checks: \(\norm{\vb{N}}^2 = \frac{16\cos^2 t + 9\sin^2 t}{D} = 1\) and \(\vb{T} \cdot \vb{N} = \frac{12\sin t\cos t - 12\sin t\cos t}{D} = 0\). \(\checkmark\)

    **(b)** \(\norm{\vb{r}'} = \sqrt{9 + 7\cos^2 t}\) is largest when \(\cos^2 t = 1\) (\(t = 0, \pi\)) and smallest when \(\cos t = 0\) (\(t = \frac{\pi}{2}, \frac{3\pi}{2}\)).

    \[
    \boxed{\text{max } \norm{\vb{r}'} = 4 \text{ at } (\pm 3, 0), \quad \text{min } \norm{\vb{r}'} = 3 \text{ at } (0, \pm 4)}
    \]

    **(c)** Curvature:

    \[
    \kappa(t) = \frac{\norm{\vb{T}'(t)}}{\norm{\vb{r}'(t)}} = \frac{12/D}{D^{1/2}} = \frac{12}{(9 + 7\cos^2 t)^{3/2}} .
    \]

    It is largest when \(D\) is smallest (\(D = 9\), \(\cos t = 0\)) and smallest when \(D = 16\) (\(\cos^2 t = 1\)): \(\frac{12}{27} = \frac49\) and \(\frac{12}{64} = \frac{3}{16}\).

    \[
    \boxed{\text{max } \kappa = \tfrac49 \text{ at } (0, \pm 4), \quad \text{min } \kappa = \tfrac{3}{16} \text{ at } (\pm 3, 0)}
    \]

    *Interpretation:* the sharpest bends are at the ends of the long axis \((0, \pm 4)\), and there the point moves most slowly; on the flattest parts \((\pm 3, 0)\) it moves fastest. A point moving along this parameterization slows down in the tight turns, like a car on a road.

    **(d)** Two plane vectors are parallel when \(pn - qm = 0\) for \(\ang{p, q}\), \(\ang{m, n}\). With \(\vb{r} = \ang{3\cos t, 4\sin t}\) and \(\vb{N}\) a positive multiple of \(\ang{-4\cos t, -3\sin t}\):

    \[
    3\cos t\,(-3\sin t) - 4\sin t\,(-4\cos t) = -9\sin t\cos t + 16\sin t\cos t = 7\sin t\cos t = 0 .
    \]

    So \(\sin t = 0\) or \(\cos t = 0\): \(t = 0, \frac{\pi}{2}, \pi, \frac{3\pi}{2}\).

    \[
    \boxed{(3, 0), \quad (0, 4), \quad (-3, 0), \quad (0, -4) \quad\text{(the vertices; } \vb{N} \text{ points opposite to } \vb{r}\text{)}}
    \]

    ![The ellipse x²/9 + y²/16 = 1 (red) with T (green) and N (blue) at the four vertices, where N points along the position vector toward the center.](../figures/14-review-ex50.svg){ .figure }

### Steps for Exercises 51–54

(a) Find \(\vb{r}'\) and \(\vb{T}\). (b) Find \(\kappa\). (c) Find \(\vb{N}\). (d) Verify \(\norm{\vb{N}} = 1\) and \(\vb{T} \cdot \vb{N} = 0\). (e) Graph the curve with \(\vb{T}\) and \(\vb{N}\) at two points. In the figures the curve is red, \(\vb{T}\) green and \(\vb{N}\) blue (both drawn at their true unit length unless the caption says otherwise).

### Exercise 51

**Task.** Carry out steps (a)–(e) for \(\vb{r}(t) = \ang{6\cos t, 3\sin t}\), \(0 \le t \le 2\pi\).

??? success "Solution"
    **(a)** \(\vb{r}'(t) = \ang{-6\sin t, 3\cos t}\) and

    \[
    \norm{\vb{r}'(t)} = \sqrt{36\sin^2 t + 9\cos^2 t} = 3\sqrt{4\sin^2 t + \cos^2 t} = 3\sqrt{1 + 3\sin^2 t} .
    \]

    Let \(E = 1 + 3\sin^2 t\). Then

    \[
    \boxed{\vb{r}'(t) = \ang{-6\sin t, 3\cos t}, \quad \vb{T}(t) = \frac{\ang{-2\sin t, \cos t}}{\sqrt{1 + 3\sin^2 t}}}
    \]

    **(b)** \(\vb{T} = \vb{w}E^{-1/2}\) with \(\vb{w} = \ang{-2\sin t, \cos t}\), \(\vb{w}' = \ang{-2\cos t, -\sin t}\), \(E' = 6\sin t\cos t\), so \(-\frac12 E' = -3\sin t\cos t\). Then \(\vb{T}' = E^{-3/2}\big(E\,\vb{w}' - \frac12 E'\,\vb{w}\big)\):

    \[
    \begin{aligned}
    x\text{-part:}&\quad -2\cos t\,(1 + 3\sin^2 t) - 3\sin t\cos t\,(-2\sin t) \\
    &\quad = -2\cos t - 6\sin^2 t\cos t + 6\sin^2 t\cos t = -2\cos t, \\
    y\text{-part:}&\quad -\sin t\,(1 + 3\sin^2 t) - 3\sin t\cos t\,(\cos t) \\
    &\quad = -\sin t - 3\sin t(\sin^2 t + \cos^2 t) = -4\sin t .
    \end{aligned}
    \]

    So \(\vb{T}' = E^{-3/2}\ang{-2\cos t, -4\sin t} = 2E^{-3/2}\ang{-\cos t, -2\sin t}\), and since \(\cos^2 t + 4\sin^2 t = E\), \(\norm{\vb{T}'} = 2E^{-3/2}E^{1/2} = \frac{2}{E}\). Then

    \[
    \kappa = \frac{\norm{\vb{T}'}}{\norm{\vb{r}'}} = \frac{2/E}{3E^{1/2}} = \frac{2}{3E^{3/2}} .
    \]

    \[
    \boxed{\kappa(t) = \frac{2}{3(1 + 3\sin^2 t)^{3/2}}}
    \]

    (At \((6, 0)\), \(\kappa = \frac23\); at \((0, 3)\), \(\kappa = \frac{2}{3\cdot 8} = \frac{1}{12}\).)

    **(c)** \(\vb{N} = \frac{\vb{T}'}{\norm{\vb{T}'}} = \frac{2E^{-3/2}\ang{-\cos t, -2\sin t}}{2E^{-1}}\):

    \[
    \boxed{\vb{N}(t) = \frac{\ang{-\cos t, -2\sin t}}{\sqrt{1 + 3\sin^2 t}}}
    \]

    **(d)**

    \[
    \norm{\vb{N}}^2 = \frac{\cos^2 t + 4\sin^2 t}{1 + 3\sin^2 t} = \frac{1 + 3\sin^2 t}{1 + 3\sin^2 t} = 1, \qquad \vb{T} \cdot \vb{N} = \frac{2\sin t\cos t - 2\sin t\cos t}{E} = 0 . \ \checkmark
    \]

    **(e)** At \(t = 0\): point \((6, 0)\), \(\vb{T} = \ang{0, 1}\), \(\vb{N} = \ang{-1, 0}\). At \(t = \frac{\pi}{2}\): point \((0, 3)\), \(E = 4\), \(\vb{T} = \frac{\ang{-2, 0}}{2} = \ang{-1, 0}\), \(\vb{N} = \frac{\ang{0, -2}}{2} = \ang{0, -1}\).

    ![The ellipse x²/36 + y²/9 = 1 traced counterclockwise; at (6, 0) T = ⟨0, 1⟩ and N = ⟨−1, 0⟩, at (0, 3) T = ⟨−1, 0⟩ and N = ⟨0, −1⟩. Both normals point into the ellipse.](../figures/14-review-ex51.svg){ .figure }

### Exercise 52

**Task.** Carry out steps (a)–(e) for \(\vb{r}(t) = \cos t\,\vb{i} + 2\sin t\,\vb{j} + \vb{k}\), \(0 \le t \le 2\pi\).

??? success "Solution"
    **(a)** \(\vb{r}'(t) = \ang{-\sin t, 2\cos t, 0}\) and \(\norm{\vb{r}'(t)} = \sqrt{\sin^2 t + 4\cos^2 t} = \sqrt{1 + 3\cos^2 t}\). Let \(G = 1 + 3\cos^2 t\).

    \[
    \boxed{\vb{r}'(t) = \ang{-\sin t, 2\cos t, 0}, \quad \vb{T}(t) = \frac{\ang{-\sin t, 2\cos t, 0}}{\sqrt{1 + 3\cos^2 t}}}
    \]

    **(b)** \(\vb{T} = \vb{w}G^{-1/2}\) with \(\vb{w} = \ang{-\sin t, 2\cos t, 0}\), \(\vb{w}' = \ang{-\cos t, -2\sin t, 0}\), \(G' = -6\sin t\cos t\), so \(-\frac12 G' = 3\sin t\cos t\):

    \[
    \begin{aligned}
    x\text{-part:}&\quad -\cos t\,(1 + 3\cos^2 t) + 3\sin t\cos t\,(-\sin t) \\
    &\quad = -\cos t - 3\cos t(\cos^2 t + \sin^2 t) = -4\cos t, \\
    y\text{-part:}&\quad -2\sin t\,(1 + 3\cos^2 t) + 3\sin t\cos t\,(2\cos t) \\
    &\quad = -2\sin t - 6\sin t\cos^2 t + 6\sin t\cos^2 t = -2\sin t,
    \end{aligned}
    \]

    and the \(z\)-part is \(0\). So \(\vb{T}' = 2G^{-3/2}\ang{-2\cos t, -\sin t, 0}\); with \(4\cos^2 t + \sin^2 t = G\), \(\norm{\vb{T}'} = \frac{2}{G}\), and

    \[
    \boxed{\kappa(t) = \frac{2/G}{G^{1/2}} = \frac{2}{(1 + 3\cos^2 t)^{3/2}}}
    \]

    **(c)**

    \[
    \boxed{\vb{N}(t) = \frac{\ang{-2\cos t, -\sin t, 0}}{\sqrt{1 + 3\cos^2 t}}}
    \]

    **(d)** \(\norm{\vb{N}}^2 = \frac{4\cos^2 t + \sin^2 t}{G} = \frac{G}{G} = 1\) and \(\vb{T} \cdot \vb{N} = \frac{2\sin t\cos t - 2\sin t\cos t + 0}{G} = 0\). \(\checkmark\)

    **(e)** The curve is the ellipse \(x^2 + \frac{y^2}{4} = 1\) in the plane \(z = 1\). At \(t = 0\): \((1, 0, 1)\), \(G = 4\), \(\vb{T} = \ang{0, 1, 0}\), \(\vb{N} = \ang{-1, 0, 0}\). At \(t = \frac{\pi}{2}\): \((0, 2, 1)\), \(G = 1\), \(\vb{T} = \ang{-1, 0, 0}\), \(\vb{N} = \ang{0, -1, 0}\).

    ![The ellipse x² + y²/4 = 1 in the plane z = 1, with T (green) and N (blue) at (1, 0, 1) and (0, 2, 1); N points toward the center (0, 0, 1).](../figures/14-review-ex52.svg){ .figure }

### Exercise 53

**Task.** Carry out steps (a)–(e) for \(\vb{r}(t) = \cos t\,\vb{i} + 2\cos t\,\vb{j} + \sqrt5\sin t\,\vb{k}\), \(0 \le t \le 2\pi\).

??? success "Solution"
    **(a)** \(\vb{r}'(t) = \ang{-\sin t, -2\sin t, \sqrt5\cos t}\) and

    \[
    \norm{\vb{r}'(t)}^2 = \sin^2 t + 4\sin^2 t + 5\cos^2 t = 5, \qquad \norm{\vb{r}'(t)} = \sqrt5 .
    \]

    \[
    \boxed{\vb{r}'(t) = \ang{-\sin t, -2\sin t, \sqrt5\cos t}, \quad \vb{T}(t) = \frac{1}{\sqrt5}\ang{-\sin t, -2\sin t, \sqrt5\cos t}}
    \]

    **(b)** \(\vb{T}'(t) = \frac{1}{\sqrt5}\ang{-\cos t, -2\cos t, -\sqrt5\sin t}\), with \(\norm{\vb{T}'}^2 = \frac{\cos^2 t + 4\cos^2 t + 5\sin^2 t}{5} = 1\). So

    \[
    \boxed{\kappa = \frac{\norm{\vb{T}'}}{\norm{\vb{r}'}} = \frac{1}{\sqrt5}}
    \]

    **(c)**

    \[
    \boxed{\vb{N}(t) = \frac{1}{\sqrt5}\ang{-\cos t, -2\cos t, -\sqrt5\sin t} = -\frac{\vb{r}(t)}{\sqrt5}}
    \]

    **(d)** \(\norm{\vb{N}} = 1\) from (b), and

    \[
    \vb{T} \cdot \vb{N} = \frac15\big(\sin t\cos t + 4\sin t\cos t - 5\sin t\cos t\big) = 0 . \ \checkmark
    \]

    **(e)** \(\norm{\vb{r}}^2 = \cos^2 t + 4\cos^2 t + 5\sin^2 t = 5\) and \(y = 2x\): the curve is the circle of radius \(\sqrt5\) centered at the origin in the plane \(y = 2x\), which matches \(\kappa = \frac{1}{\sqrt5}\) and \(\vb{N}\) pointing to the center. At \(t = 0\): \((1, 2, 0)\), \(\vb{T} = \ang{0, 0, 1}\), \(\vb{N} = \frac{1}{\sqrt5}\ang{-1, -2, 0}\). At \(t = \frac{\pi}{2}\): \((0, 0, \sqrt5)\), \(\vb{T} = \frac{1}{\sqrt5}\ang{-1, -2, 0}\), \(\vb{N} = \ang{0, 0, -1}\).

    ![The circle of radius √5 about the origin in the plane y = 2x, with T (green) and N (blue) at (1, 2, 0) and (0, 0, √5); N points to the origin.](../figures/14-review-ex53.svg){ .figure }

### Exercise 54

**Task.** Carry out steps (a)–(e) for \(\vb{r}(t) = t\,\vb{i} + 2\cos t\,\vb{j} + 2\sin t\,\vb{k}\), \(0 \le t \le 2\pi\).

??? success "Solution"
    **(a)** \(\vb{r}'(t) = \ang{1, -2\sin t, 2\cos t}\), \(\norm{\vb{r}'(t)} = \sqrt{1 + 4\sin^2 t + 4\cos^2 t} = \sqrt5\).

    \[
    \boxed{\vb{r}'(t) = \ang{1, -2\sin t, 2\cos t}, \quad \vb{T}(t) = \frac{1}{\sqrt5}\ang{1, -2\sin t, 2\cos t}}
    \]

    **(b)** \(\vb{T}'(t) = \frac{1}{\sqrt5}\ang{0, -2\cos t, -2\sin t}\), \(\norm{\vb{T}'} = \frac{2}{\sqrt5}\).

    \[
    \boxed{\kappa = \frac{2/\sqrt5}{\sqrt5} = \frac25}
    \]

    **(c)**

    \[
    \boxed{\vb{N}(t) = \frac{\vb{T}'}{\norm{\vb{T}'}} = \ang{0, -\cos t, -\sin t}}
    \]

    **(d)** \(\norm{\vb{N}}^2 = \cos^2 t + \sin^2 t = 1\) and \(\vb{T} \cdot \vb{N} = \frac{1}{\sqrt5}\big(0 + 2\sin t\cos t - 2\sin t\cos t\big) = 0\). \(\checkmark\)

    **(e)** The curve is a helix of radius \(2\) around the \(x\)-axis (\(y^2 + z^2 = 4\)); \(\vb{N}\) points straight at the \(x\)-axis. At \(t = 0\): \((0, 2, 0)\), \(\vb{T} = \frac{1}{\sqrt5}\ang{1, 0, 2}\), \(\vb{N} = \ang{0, -1, 0}\). At \(t = \pi\): \((\pi, -2, 0)\), \(\vb{T} = \frac{1}{\sqrt5}\ang{1, 0, -2}\), \(\vb{N} = \ang{0, 1, 0}\).

    ![The helix x = t, y = 2 cos t, z = 2 sin t around the x-axis for 0 ≤ t ≤ 2π, with T (green) and N (blue) at (0, 2, 0) and (π, −2, 0); N points to the x-axis. Seen from a slightly turned view.](../figures/14-review-ex54.svg){ .figure }

### Method for Exercises 55–58

(a) Compute \(\vb{v}\), \(\vb{a}\), \(\norm{\vb{v}}\), then \(a_T = \frac{\vb{v} \cdot \vb{a}}{\norm{\vb{v}}}\) and \(a_N = \frac{\norm{\vb{v} \times \vb{a}}}{\norm{\vb{v}}}\) (a third component \(0\) is added for plane curves), and check \(a_T^2 + a_N^2 = \norm{\vb{a}}^2\). (b) Find \(\vb{T}\) and \(\vb{N}\), and show \(a_T\vb{T} + a_N\vb{N} = \vb{a}\). In the figures the path is red, \(\vb{a}\) black, \(a_T\vb{T}\) green and \(a_N\vb{N}\) blue.

### Exercise 55

**Task.** Find \(a_T\) and \(a_N\) for \(\vb{r}(t) = 2\cos t\,\vb{i} + 2\sin t\,\vb{j}\), \(0 \le t \le 2\pi\), and show the split of \(\vb{a}\) at two points.

??? success "Solution"
    **(a)** \(\vb{v} = \ang{-2\sin t, 2\cos t}\), \(\vb{a} = \ang{-2\cos t, -2\sin t}\), \(\norm{\vb{v}} = \sqrt{4\sin^2 t + 4\cos^2 t} = 2\).

    \[
    \vb{v} \cdot \vb{a} = 4\sin t\cos t - 4\sin t\cos t = 0, \qquad a_T = \frac{0}{2} = 0 .
    \]

    With third components \(0\), \(\vb{v} \times \vb{a} = \big((-2\sin t)(-2\sin t) - (2\cos t)(-2\cos t)\big)\vb{k} = (4\sin^2 t + 4\cos^2 t)\vb{k} = 4\vb{k}\), so

    \[
    a_N = \frac{4}{2} = 2 .
    \]

    Check: \(0^2 + 2^2 = 4 = \norm{\vb{a}}^2 = 4\cos^2 t + 4\sin^2 t\). \(\checkmark\)

    \[
    \boxed{a_T = 0, \quad a_N = 2}
    \]

    **(b)** \(\vb{T} = \frac{\vb{v}}{2} = \ang{-\sin t, \cos t}\), \(\vb{T}' = \ang{-\cos t, -\sin t}\) has length \(1\), so \(\vb{N} = \ang{-\cos t, -\sin t}\). Then

    \[
    a_T\vb{T} + a_N\vb{N} = 0 + 2\ang{-\cos t, -\sin t} = \ang{-2\cos t, -2\sin t} = \vb{a} . \ \checkmark
    \]

    At \(t = 0\), \((2, 0)\): \(\vb{a} = a_N\vb{N} = \ang{-2, 0}\). At \(t = \frac{\pi}{2}\), \((0, 2)\): \(\vb{a} = \ang{0, -2}\). Uniform circular motion: all the acceleration points to the center.

    ![The circle of radius 2 traced counterclockwise. At (2, 0) and (0, 2) the acceleration a (black, dashed) lies on top of a_N N (blue) and points to the center; a_T T is zero.](../figures/14-review-ex55.svg){ .figure }

### Exercise 56

**Task.** Find \(a_T\) and \(a_N\) for \(\vb{r}(t) = 3t\,\vb{i} + (4 - t)\vb{j} + t\,\vb{k}\), \(t \ge 0\), and show the split of \(\vb{a}\) at two points.

??? success "Solution"
    **(a)** \(\vb{v} = \ang{3, -1, 1}\) (constant), \(\norm{\vb{v}} = \sqrt{9 + 1 + 1} = \sqrt{11}\), and \(\vb{a} = \vb{v}' = \ang{0, 0, 0}\). Then

    \[
    a_T = \frac{\vb{v} \cdot \vb{0}}{\sqrt{11}} = 0, \qquad a_N = \frac{\norm{\vb{v} \times \vb{0}}}{\sqrt{11}} = \frac{0}{\sqrt{11}} = 0 .
    \]

    \[
    \boxed{a_T = 0, \quad a_N = 0}
    \]

    **(b)** The path is the ray from \((0, 4, 0)\) in the direction \(\ang{3, -1, 1}\), traveled at constant speed \(\sqrt{11}\). \(\vb{T} = \frac{\ang{3, -1, 1}}{\sqrt{11}}\) is constant, so \(\vb{T}' = \vb{0}\) and \(\kappa = 0\): \(\vb{N}\) is not defined (the hypothesis \(\kappa \ne 0\) of the decomposition fails). Nothing needs to be split: at every point, for example at \(t = 0\), \((0, 4, 0)\), and \(t = 1\), \((3, 3, 1)\), the acceleration is \(\vb{0} = 0\,\vb{T}\), the sum of two zero components.

    ![The ray from (0, 4, 0) in the direction ⟨3, −1, 1⟩. At the points for t = 0 and t = 1 (dots) the acceleration and both of its components are zero, so no arrows are drawn.](../figures/14-review-ex56.svg){ .figure }

### Exercise 57

**Task.** Find \(a_T\) and \(a_N\) for \(\vb{r}(t) = (t^2 + 1)\vb{i} + 2t\,\vb{j}\), \(t \ge 0\), and show the split of \(\vb{a}\) at two points.

??? success "Solution"
    **(a)** \(\vb{v} = \ang{2t, 2}\), \(\vb{a} = \ang{2, 0}\), \(\norm{\vb{v}} = \sqrt{4t^2 + 4} = 2\sqrt{t^2 + 1}\).

    \[
    a_T = \frac{\vb{v} \cdot \vb{a}}{\norm{\vb{v}}} = \frac{4t}{2\sqrt{t^2 + 1}} = \frac{2t}{\sqrt{t^2 + 1}} .
    \]

    With third components \(0\): \(\vb{v} \times \vb{a} = (2t\cdot 0 - 2\cdot 2)\vb{k} = -4\vb{k}\), \(\norm{\vb{v} \times \vb{a}} = 4\), so

    \[
    a_N = \frac{4}{2\sqrt{t^2 + 1}} = \frac{2}{\sqrt{t^2 + 1}} .
    \]

    Check: \(a_T^2 + a_N^2 = \frac{4t^2 + 4}{t^2 + 1} = 4 = \norm{\vb{a}}^2\). \(\checkmark\)

    \[
    \boxed{a_T = \frac{2t}{\sqrt{t^2 + 1}}, \quad a_N = \frac{2}{\sqrt{t^2 + 1}}}
    \]

    **(b)** \(\vb{T} = \frac{\ang{2t, 2}}{2\sqrt{t^2 + 1}} = \ang{t, 1}(t^2 + 1)^{-1/2}\). Product and Chain Rules:

    \[
    \vb{T}' = \ang{1, 0}(t^2 + 1)^{-1/2} - t\ang{t, 1}(t^2 + 1)^{-3/2} = (t^2 + 1)^{-3/2}\ang{t^2 + 1 - t^2, -t} = (t^2 + 1)^{-3/2}\ang{1, -t},
    \]

    so \(\vb{N} = \frac{\ang{1, -t}}{\sqrt{t^2 + 1}}\). Then

    \[
    a_T\vb{T} + a_N\vb{N} = \frac{2t}{t^2 + 1}\ang{t, 1} + \frac{2}{t^2 + 1}\ang{1, -t} = \frac{1}{t^2 + 1}\ang{2t^2 + 2, 2t - 2t} = \ang{2, 0} = \vb{a} . \ \checkmark
    \]

    At \(t = 0\), \((1, 0)\): \(a_T = 0\), \(a_N\vb{N} = 2\ang{1, 0} = \vb{a}\). At \(t = 1\), \((2, 2)\): \(a_T\vb{T} = \sqrt2\cdot\frac{\ang{1, 1}}{\sqrt2} = \ang{1, 1}\) and \(a_N\vb{N} = \sqrt2\cdot\frac{\ang{1, -1}}{\sqrt2} = \ang{1, -1}\), whose sum is \(\ang{2, 0}\).

    ![The parabola x = y²/4 + 1 traced upward from (1, 0). At (1, 0) the acceleration ⟨2, 0⟩ (black, dashed) lies on top of a_N N (blue); at (2, 2) it splits into a_T T = ⟨1, 1⟩ (green) and a_N N = ⟨1, −1⟩ (blue).](../figures/14-review-ex57.svg){ .figure }

### Exercise 58

**Task.** Find \(a_T\) and \(a_N\) for \(\vb{r}(t) = 2\cos t\,\vb{i} + 2\sin t\,\vb{j} + 10t\,\vb{k}\), \(0 \le t \le 2\pi\), and show the split of \(\vb{a}\) at two points.

??? success "Solution"
    **(a)** \(\vb{v} = \ang{-2\sin t, 2\cos t, 10}\), \(\vb{a} = \ang{-2\cos t, -2\sin t, 0}\), \(\norm{\vb{v}} = \sqrt{4 + 100} = 2\sqrt{26}\).

    \[
    \vb{v} \cdot \vb{a} = 4\sin t\cos t - 4\sin t\cos t + 0 = 0, \qquad a_T = 0 .
    \]

    Cross product:

    \[
    \begin{aligned}
    \vb{v} \times \vb{a} &= \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ -2\sin t & 2\cos t & 10 \\ -2\cos t & -2\sin t & 0 \end{vmatrix} \\
    &= \big(2\cos t\cdot 0 - 10(-2\sin t)\big)\vb{i} - \big(-2\sin t\cdot 0 - 10(-2\cos t)\big)\vb{j} + \big(4\sin^2 t + 4\cos^2 t\big)\vb{k} \\
    &= \ang{20\sin t, -20\cos t, 4} .
    \end{aligned}
    \]

    \(\norm{\vb{v} \times \vb{a}} = \sqrt{400 + 16} = \sqrt{416} = 4\sqrt{26}\), so \(a_N = \frac{4\sqrt{26}}{2\sqrt{26}} = 2\). Check: \(0 + 4 = \norm{\vb{a}}^2 = 4\). \(\checkmark\)

    \[
    \boxed{a_T = 0, \quad a_N = 2}
    \]

    **(b)** \(\vb{T} = \frac{\vb{v}}{2\sqrt{26}}\) and \(\vb{T}' = \frac{\ang{-2\cos t, -2\sin t, 0}}{2\sqrt{26}}\), so

    \[
    \vb{N} = \ang{-\cos t, -\sin t, 0}, \qquad a_T\vb{T} + a_N\vb{N} = 2\ang{-\cos t, -\sin t, 0} = \vb{a} . \ \checkmark
    \]

     At \(t = 0\), \((2, 0, 0)\): \(\vb{a} = \ang{-2, 0, 0}\). At \(t = \frac{\pi}{2}\), \((0, 2, 5\pi)\): \(\vb{a} = \ang{0, -2, 0}\). The helix is climbed at constant speed, and the acceleration points horizontally at the \(z\)-axis.

    ![The helix x = 2 cos t, y = 2 sin t, z = 10t (z-axis drawn to a smaller scale). At (2, 0, 0) and (0, 2, 5π) the acceleration (black, dashed) lies on top of a_N N (blue) and points horizontally to the z-axis.](../figures/14-review-ex58.svg){ .figure }

### Exercise 59

**Task.** Find the unit binormal vector \(\vb{B}\) and the torsion of \(\vb{r}(t) = \ang{t, t^2, t^3}\) at \(t = 1\).

??? success "Solution"
    **Velocity and acceleration.** \(\vb{v} = \ang{1, 2t, 3t^2}\), \(\vb{a} = \ang{0, 2, 6t}\). The curve is smooth (first component of \(\vb{v}\) is \(1\)).

    **Cross product** for general \(t\):

    \[
    \begin{aligned}
    \vb{v} \times \vb{a} &= \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ 1 & 2t & 3t^2 \\ 0 & 2 & 6t \end{vmatrix} = (12t^2 - 6t^2)\vb{i} - (6t - 0)\vb{j} + (2 - 0)\vb{k} \\
    &= \ang{6t^2, -6t, 2} = 2\ang{3t^2, -3t, 1}, \qquad \norm{\vb{v} \times \vb{a}} = 2\sqrt{9t^4 + 9t^2 + 1} .
    \end{aligned}
    \]

    It is never \(\vb{0}\), so \(\kappa \ne 0\) and \(\vb{B}\) exists.

    **Binormal.** Using \(\vb{B} = \frac{\vb{v} \times \vb{a}}{\norm{\vb{v} \times \vb{a}}}\), with \(W = 9t^4 + 9t^2 + 1\):

    \[
    \vb{B}(t) = \frac{\ang{3t^2, -3t, 1}}{\sqrt{W}}, \qquad \vb{B}(1) = \frac{\ang{3, -3, 1}}{\sqrt{19}} .
    \]

    \[
    \boxed{\vb{B}(1) = \frac{1}{\sqrt{19}}\ang{3, -3, 1}}
    \]

    **Unit tangent and normal at** \(t = 1\). \(\vb{v}(1) = \ang{1, 2, 3}\), \(\norm{\vb{v}(1)} = \sqrt{14}\), \(\vb{T}(1) = \frac{\ang{1, 2, 3}}{\sqrt{14}}\). Since \(\vb{T}, \vb{N}, \vb{B}\) form a right-handed frame, \(\vb{N} = \vb{B} \times \vb{T}\):

    \[
    \begin{aligned}
    \ang{3, -3, 1} \times \ang{1, 2, 3} &= \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ 3 & -3 & 1 \\ 1 & 2 & 3 \end{vmatrix} \\
    &= \begin{vmatrix} -3 & 1 \\ 2 & 3 \end{vmatrix}\vb{i} - \begin{vmatrix} 3 & 1 \\ 1 & 3 \end{vmatrix}\vb{j} + \begin{vmatrix} 3 & -3 \\ 1 & 2 \end{vmatrix}\vb{k} \\
    &= \bigl((-3)\cdot 3 - 1\cdot 2\bigr)\vb{i} - \bigl(3\cdot 3 - 1\cdot 1\bigr)\vb{j} + \bigl(3\cdot 2 - (-3)\cdot 1\bigr)\vb{k} \\
    &= \bigl(-9 - 2\bigr)\vb{i} - \bigl(9 - 1\bigr)\vb{j} + \bigl(6 - (-3)\bigr)\vb{k} \\
    &= -11\vb{i} - 8\vb{j} + 9\vb{k} = \ang{-11, -8, 9} .
    \end{aligned}
    \]

    \(\norm{\ang{-11, -8, 9}} = \sqrt{121 + 64 + 81} = \sqrt{266} = \sqrt{19}\sqrt{14}\), so \(\vb{N}(1) = \frac{\ang{-11, -8, 9}}{\sqrt{266}}\).

    **Derivative of B.** \(\vb{B} = \ang{3t^2, -3t, 1}W^{-1/2}\) with \(W' = 36t^3 + 18t\). Product and Chain Rules:

    \[
    \vb{B}'(t) = \ang{6t, -3, 0}W^{-1/2} - \frac12\ang{3t^2, -3t, 1}W'\,W^{-3/2} .
    \]

    At \(t = 1\): \(W = 19\), \(W' = 54\):

    \[
    \vb{B}'(1) = \frac{19\ang{6, -3, 0} - 27\ang{3, -3, 1}}{19^{3/2}} = \frac{\ang{114 - 81, -57 + 81, -27}}{19^{3/2}} = \frac{\ang{33, 24, -27}}{19^{3/2}} .
    \]

    **Torsion.** \(\tau = -\frac{1}{\norm{\vb{v}}}\vb{B}' \cdot \vb{N}\):

    \[
    \vb{B}'(1) \cdot \vb{N}(1) = \frac{33(-11) + 24(-8) + (-27)(9)}{19^{3/2}\sqrt{266}} = \frac{-363 - 192 - 243}{19^{3/2}\sqrt{266}} = \frac{-798}{19^{3/2}\sqrt{266}} .
    \]

    Since \(798 = 3\cdot 266\), this is \(\frac{-3\sqrt{266}}{19^{3/2}} = \frac{-3\sqrt{14}\sqrt{19}}{19\sqrt{19}} = -\frac{3\sqrt{14}}{19}\). Then

    \[
    \tau(1) = -\frac{1}{\sqrt{14}}\left(-\frac{3\sqrt{14}}{19}\right) = \frac{3}{19} .
    \]

    **Check** with the other formula: \(\vb{a}' = \ang{0, 0, 6}\), \((\vb{v} \times \vb{a}) \cdot \vb{a}'\) at \(t = 1\) is \(\ang{6, -6, 2} \cdot \ang{0, 0, 6} = 12\), and \(\norm{\vb{v} \times \vb{a}}^2 = 36 + 36 + 4 = 76\); \(\frac{12}{76} = \frac{3}{19}\). \(\checkmark\)

    \[
    \boxed{\tau(1) = \frac{3}{19}}
    \]

### Steps for Exercises 60–61

(a) \(\vb{T}(t)\). (b) \(\vb{N}(t)\) and \(\kappa\). (c) Sketch the curve with \(\vb{T}\) and \(\vb{N}\) at \(t = 0\) and \(t = \frac{\pi}{2}\). (d) Do (a) and (b) agree with the graph? (e) \(\vb{B}(t)\). (f) Add \(\vb{B}\) at the same points. (g) Three calculations that check (a)–(f). (h) The torsion, and what it means. In the figures the curve is red, \(\vb{T}\) green, \(\vb{N}\) blue and \(\vb{B}\) black, drawn at twice their length so that they are visible.

### Exercise 60

**Task.** Carry out steps (a)–(h) for \(C\colon \vb{r}(t) = \ang{3\sin t, 4\sin t, 5\cos t}\), \(0 \le t \le 2\pi\).

??? success "Solution"
    **(a)** \(\vb{v} = \vb{r}' = \ang{3\cos t, 4\cos t, -5\sin t}\), \(\norm{\vb{v}}^2 = 9\cos^2 t + 16\cos^2 t + 25\sin^2 t = 25\), so \(\norm{\vb{v}} = 5\).

    \[
    \boxed{\vb{T}(t) = \frac15\ang{3\cos t, 4\cos t, -5\sin t}}
    \]

    **(b)** \(\vb{T}'(t) = \frac15\ang{-3\sin t, -4\sin t, -5\cos t}\), \(\norm{\vb{T}'}^2 = \frac{9\sin^2 t + 16\sin^2 t + 25\cos^2 t}{25} = 1\).

    \[
    \boxed{\vb{N}(t) = \frac15\ang{-3\sin t, -4\sin t, -5\cos t} = -\frac{\vb{r}(t)}{5}, \quad \kappa = \frac{\norm{\vb{T}'}}{\norm{\vb{v}}} = \frac15}
    \]

    **(c), (f)** At \(t = 0\): point \((0, 0, 5)\), \(\vb{T} = \ang{\frac35, \frac45, 0}\), \(\vb{N} = \ang{0, 0, -1}\). At \(t = \frac{\pi}{2}\): point \((3, 4, 0)\), \(\vb{T} = \ang{0, 0, -1}\), \(\vb{N} = \ang{-\frac35, -\frac45, 0}\). \(\vb{B}\) from part (e) is \(\ang{-\frac45, \frac35, 0}\) at both.

    ![The circle of radius 5 about the origin in the plane 4x − 3y = 0, with T (green), N (blue) and B (black) at (0, 0, 5) and (3, 4, 0). N points to the origin; B is the same at both points. Vectors are drawn at twice their length.](../figures/14-review-ex60.svg){ .figure }

    **(d)** \(\norm{\vb{r}}^2 = 9\sin^2 t + 16\sin^2 t + 25\cos^2 t = 25\) and \(4x - 3y = 12\sin t - 12\sin t = 0\): \(C\) is a circle of radius \(5\) about the origin in the plane \(4x - 3y = 0\). A circle of radius \(5\) has \(\kappa = \frac15\), and its normal points to the center, as \(\vb{N} = -\frac{\vb{r}}{5}\) does. \(\vb{T}\) is tangent in the figure. The results are consistent.

    **(e)** \(\vb{B} = \vb{T} \times \vb{N}\), with \(c = \cos t\), \(s = \sin t\):

    \[
    \begin{aligned}
    \vb{B} &= \frac{1}{25}\begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ 3c & 4c & -5s \\ -3s & -4s & -5c \end{vmatrix} \\
    &= \frac{1}{25}\Big(\big(4c(-5c) - (-5s)(-4s)\big)\vb{i} - \big(3c(-5c) - (-5s)(-3s)\big)\vb{j} + \big(3c(-4s) - 4c(-3s)\big)\vb{k}\Big) \\
    &= \frac{1}{25}\big((-20c^2 - 20s^2)\vb{i} - (-15c^2 - 15s^2)\vb{j} + (-12cs + 12cs)\vb{k}\big) = \frac{1}{25}\ang{-20, 15, 0} .
    \end{aligned}
    \]

    \[
    \boxed{\vb{B}(t) = \ang{-\frac45, \frac35, 0} \text{ (constant)}}
    \]

    **(g)** Three checks.

    - *Unit and orthogonal:* \(\norm{\vb{T}} = \norm{\vb{N}} = 1\) (from (a), (b)), \(\norm{\vb{B}}^2 = \frac{16}{25} + \frac{9}{25} = 1\); \(\vb{T} \cdot \vb{N} = \frac{1}{25}(-9cs - 16cs + 25cs) = 0\), \(\vb{T} \cdot \vb{B} = \frac{1}{25}(-12c + 12c + 0) = 0\), \(\vb{N} \cdot \vb{B} = \frac{1}{25}(12s - 12s + 0) = 0\).
    - *Curvature by another formula:* \(\vb{a} = \vb{v}' = \ang{-3s, -4s, -5c}\). The determinant with rows \(\ang{3c, 4c, -5s}\) and \(\ang{-3s, -4s, -5c}\) gives the cross product below, of length \(25\). So \(\kappa = \frac{\norm{\vb{v} \times \vb{a}}}{\norm{\vb{v}}^3} = \frac{25}{125} = \frac15\) \(\checkmark\), and \(\frac{\vb{v} \times \vb{a}}{25} = \vb{B}\). \(\checkmark\)

    \[
    \begin{aligned}
    \vb{v} \times \vb{a} &= \big(4c(-5c) - (-5s)(-4s)\big)\vb{i} - \big(3c(-5c) - (-5s)(-3s)\big)\vb{j} + \big(3c(-4s) - 4c(-3s)\big)\vb{k} \\
    &= (-20c^2 - 20s^2)\vb{i} + (15c^2 + 15s^2)\vb{j} + 0\,\vb{k} = \ang{-20, 15, 0} .
    \end{aligned}
    \]

    - *B against the plane:* \(\vb{B}\) should be a unit normal of the plane \(4x - 3y = 0\), whose normal is \(\ang{4, -3, 0}\); indeed \(\vb{B} = -\frac15\ang{4, -3, 0}\). \(\checkmark\)

    **(h)** \(\vb{B}\) is constant, so \(\frac{d\vb{B}}{dt} = \vb{0}\) and

    \[
    \tau = -\frac{1}{\norm{\vb{v}}}\frac{d\vb{B}}{dt} \cdot \vb{N} = 0 .
    \]

    \[
    \boxed{\tau = 0 \text{ for all } t: \ C \text{ lies in a plane and does not twist out of it}}
    \]

### Exercise 61

**Task.** Carry out steps (a)–(h) for \(C\colon \vb{r}(t) = \ang{3\sin t, 3\cos t, 4t}\), \(0 \le t \le 2\pi\).

??? success "Solution"
    **(a)** \(\vb{v} = \ang{3\cos t, -3\sin t, 4}\), \(\norm{\vb{v}} = \sqrt{9\cos^2 t + 9\sin^2 t + 16} = 5\).

    \[
    \boxed{\vb{T}(t) = \frac15\ang{3\cos t, -3\sin t, 4}}
    \]

    **(b)** \(\vb{T}'(t) = \frac15\ang{-3\sin t, -3\cos t, 0}\), \(\norm{\vb{T}'} = \frac35\).

    \[
    \boxed{\vb{N}(t) = \ang{-\sin t, -\cos t, 0}, \quad \kappa = \frac{3/5}{5} = \frac{3}{25}}
    \]

    **(c), (f)** At \(t = 0\): point \((0, 3, 0)\), \(\vb{T} = \ang{\frac35, 0, \frac45}\), \(\vb{N} = \ang{0, -1, 0}\), \(\vb{B} = \ang{\frac45, 0, -\frac35}\). At \(t = \frac{\pi}{2}\): point \((3, 0, 2\pi)\), \(\vb{T} = \ang{0, -\frac35, \frac45}\), \(\vb{N} = \ang{-1, 0, 0}\), \(\vb{B} = \ang{0, -\frac45, -\frac35}\) (from part (e)).

    ![The helix x = 3 sin t, y = 3 cos t, z = 4t, which turns clockwise seen from above while rising, with T (green), N (blue) and B (black) at (0, 3, 0) and (3, 0, 2π). N points horizontally to the z-axis; B points downward. Vectors are drawn at twice their length; the z-axis is drawn to a smaller scale.](../figures/14-review-ex61.svg){ .figure }

    **(d)** \(x^2 + y^2 = 9\): \(C\) is a helix on the cylinder of radius \(3\) about the \(z\)-axis, rising \(8\pi\) per turn. \(\vb{N}\) is horizontal and points to the axis, as it should for a helix. The curvature \(\frac{3}{25}\) is smaller than \(\frac13\), the curvature of the circle of radius \(3\), because the helix is stretched upward. The results are consistent.

    **(e)** \(\vb{B} = \vb{T} \times \vb{N}\), with \(c = \cos t\), \(s = \sin t\):

    \[
    \begin{aligned}
    \vb{B} &= \frac15\begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ 3c & -3s & 4 \\ -s & -c & 0 \end{vmatrix} \\
    &= \frac15\Big(\big((-3s)\cdot 0 - 4(-c)\big)\vb{i} - \big(3c\cdot 0 - 4(-s)\big)\vb{j} + \big(3c(-c) - (-3s)(-s)\big)\vb{k}\Big) \\
    &= \frac15\ang{4c, -4s, -3c^2 - 3s^2} = \frac15\ang{4\cos t, -4\sin t, -3} .
    \end{aligned}
    \]

    \[
    \boxed{\vb{B}(t) = \frac15\ang{4\cos t, -4\sin t, -3}}
    \]

    **(g)** Three checks.

    - *Unit and orthogonal:* \(\norm{\vb{B}}^2 = \frac{16 + 9}{25} = 1\); \(\vb{T} \cdot \vb{N} = \frac15(-3cs + 3cs + 0) = 0\), \(\vb{T} \cdot \vb{B} = \frac{1}{25}(12c^2 + 12s^2 - 12) = 0\), \(\vb{N} \cdot \vb{B} = \frac15(-4cs + 4cs + 0) = 0\).
    - *Curvature by another formula:* \(\vb{a} = \ang{-3\sin t, -3\cos t, 0}\),

    \[
    \vb{v} \times \vb{a} = \big((-3s)\cdot 0 - 4(-3c)\big)\vb{i} - \big(3c\cdot 0 - 4(-3s)\big)\vb{j} + \big(3c(-3c) - (-3s)(-3s)\big)\vb{k} = \ang{12c, -12s, -9},
    \]

    \(\norm{\vb{v} \times \vb{a}} = \sqrt{144 + 81} = 15\), so \(\kappa = \frac{15}{125} = \frac{3}{25}\) \(\checkmark\), and \(\frac{\vb{v} \times \vb{a}}{15} = \frac15\ang{4c, -4s, -3} = \vb{B}\). \(\checkmark\)
    - *Right-handed frame:* \(\vb{N} \times \vb{B}\) should equal \(\vb{T}\): \(\frac15\big((-c)(-3) - 0,\ -((-s)(-3) - 0),\ (-s)(-4s) - (-c)(4c)\big) = \frac15\ang{3c, -3s, 4} = \vb{T}\). \(\checkmark\)

    **(h)** \(\frac{d\vb{B}}{dt} = \frac15\ang{-4\sin t, -4\cos t, 0}\), and

    \[
    \frac{d\vb{B}}{dt} \cdot \vb{N} = \frac15\big(4\sin^2 t + 4\cos^2 t + 0\big) = \frac45, \qquad \tau = -\frac{1}{\norm{\vb{v}}}\frac{d\vb{B}}{dt} \cdot \vb{N} = -\frac15\cdot\frac45 = -\frac{4}{25} .
    \]

    Check: \(\vb{a}' = \ang{-3\cos t, 3\sin t, 0}\), \((\vb{v} \times \vb{a}) \cdot \vb{a}' = -36\cos^2 t - 36\sin^2 t = -36\), and \(\frac{-36}{225} = -\frac{4}{25}\). \(\checkmark\)

    \[
    \boxed{\tau = -\frac{4}{25} \text{ for all } t}
    \]

    *Interpretation:* the torsion is constant and nonzero, so the curve twists out of its osculating plane at a steady rate, as a helix does. The negative sign means the helix is left-handed: seen from above it turns clockwise (\(x = 3\sin t\), \(y = 3\cos t\)) while rising. The mirror image \(\ang{3\cos t, 3\sin t, 4t}\) has \(\tau = +\frac{4}{25}\).

### Exercise 62

**Task.** \(\vb{r}(t) = \ang{f(t), g(t), h(t)}\) with \(f(t) = a_1 t^2 + b_1 t + c_1\), \(g(t) = a_2 t^2 + b_2 t + c_2\), \(h(t) = a_3 t^2 + b_3 t + c_3\), at least one \(a_i \ne 0\). (a) Show directly that \(\vb{v} \times \vb{a}\) is constant; explain why \(\vb{B}\) is constant and what that says about the torsion. (b) Compute \(\vb{a}'(t)\) and explain why \(\tau = 0\) wherever it is defined.

??? success "Solution"
    **(a)** Velocity and acceleration:

    \[
    \vb{v} = \ang{2a_1 t + b_1, 2a_2 t + b_2, 2a_3 t + b_3}, \qquad \vb{a} = \ang{2a_1, 2a_2, 2a_3} .
    \]

    The components of \(\vb{v} \times \vb{a}\), one at a time:

    \[
    \begin{aligned}
    \vb{i}:&\quad (2a_2 t + b_2)(2a_3) - (2a_3 t + b_3)(2a_2) = 4a_2a_3 t + 2a_3b_2 - 4a_2a_3 t - 2a_2b_3 = 2(a_3b_2 - a_2b_3), \\
    \vb{j}:&\quad -\big((2a_1 t + b_1)(2a_3) - (2a_3 t + b_3)(2a_1)\big) = -\big(2a_3b_1 - 2a_1b_3\big) = 2(a_1b_3 - a_3b_1), \\
    \vb{k}:&\quad (2a_1 t + b_1)(2a_2) - (2a_2 t + b_2)(2a_1) = 2a_2b_1 - 2a_1b_2 = 2(a_2b_1 - a_1b_2) .
    \end{aligned}
    \]

    The terms with \(t\) cancel in each line, so

    \[
    \boxed{\vb{v} \times \vb{a} = 2\ang{a_3b_2 - a_2b_3,\ a_1b_3 - a_3b_1,\ a_2b_1 - a_1b_2} \text{ is constant}}
    \]

    (It equals \(2\,\vb{b} \times \vb{A}\) with \(\vb{b} = \ang{b_1, b_2, b_3}\), \(\vb{A} = \ang{a_1, a_2, a_3}\).)

    *Binormal.* Outside the degenerate cases this constant vector is not \(\vb{0}\), and then \(\vb{B} = \frac{\vb{v} \times \vb{a}}{\norm{\vb{v} \times \vb{a}}}\) is a constant unit vector. (The degenerate cases are those with \(\vb{v} \times \vb{a} = \vb{0}\), that is \(\vb{b}\) parallel to \(\vb{A}\) or \(\vb{b} = \vb{0}\), as in \(\ang{t^2, t^2, t^2}\): then \(\vb{v}\) and \(\vb{a}\) are parallel, the graph is part of a line, \(\kappa = 0\), and \(\vb{B}\) is not defined.)

    *Torsion.* \(\vb{B}\) constant gives \(\frac{d\vb{B}}{ds} = \vb{0}\); since \(\frac{d\vb{B}}{ds} = -\tau\vb{N}\) with \(\norm{\vb{N}} = 1\), this forces \(\tau = 0\): the curve does not twist out of a plane.

    **(b)** Differentiating the constant vector \(\vb{a}\):

    \[
    \boxed{\vb{a}'(t) = \ang{0, 0, 0}}
    \]

    The torsion is defined where \(\vb{v} \times \vb{a} \ne \vb{0}\), and there

    \[
    \tau = \frac{(\vb{v} \times \vb{a}) \cdot \vb{a}'}{\norm{\vb{v} \times \vb{a}}^2} = \frac{(\vb{v} \times \vb{a}) \cdot \vb{0}}{\norm{\vb{v} \times \vb{a}}^2} = 0 .
    \]

    \[
    \boxed{\tau = 0 \text{ wherever it is defined}}
    \]

### Exercise 63

**Task.** \(f\), \(g\) are continuous on an interval \(I\), and \(C\colon \vb{r}(t) = \ang{x(t), y(t), z(t)}\) with \(x = a_1 f(t) + a_2 g(t) + a_3\), \(y = b_1 f(t) + b_2 g(t) + b_3\), \(z = c_1 f(t) + c_2 g(t) + c_3\) for \(t\) in \(I\), with real \(a_i\), \(b_i\), \(c_i\). (a) Show that, in general, \(C\) lies in a plane. (b) Explain why the torsion is zero wherever it is defined.

??? success "Solution"
    **Rewrite.** Group the terms by \(f\), \(g\) and the constants. With \(\vb{p} = \ang{a_3, b_3, c_3}\), \(\vb{u} = \ang{a_1, b_1, c_1}\), \(\vb{w} = \ang{a_2, b_2, c_2}\):

    \[
    \vb{r}(t) = \vb{p} + f(t)\,\vb{u} + g(t)\,\vb{w} .
    \]

    **(a)** Suppose \(\vb{u}\) and \(\vb{w}\) are not parallel (the general case), so \(\vb{n} = \vb{u} \times \vb{w} \ne \vb{0}\). The cross product is orthogonal to both factors: \(\vb{u} \cdot \vb{n} = 0\) and \(\vb{w} \cdot \vb{n} = 0\). Hence, for every \(t\) in \(I\),

    \[
    \big(\vb{r}(t) - \vb{p}\big) \cdot \vb{n} = f(t)\,\vb{u} \cdot \vb{n} + g(t)\,\vb{w} \cdot \vb{n} = 0 .
    \]

    So every point of \(C\) lies on the plane through \((a_3, b_3, c_3)\) with normal vector \(\vb{u} \times \vb{w}\). (If \(\vb{u}\) and \(\vb{w}\) are parallel or zero, \(C\) lies on a line or is a single point, and then it lies in many planes.)

    \[
    \boxed{C \text{ lies in the plane } (\vb{x} - \vb{p}) \cdot (\vb{u} \times \vb{w}) = 0}
    \]

    **(b)** The torsion needs \(\vb{v}\), \(\vb{a}\) and \(\vb{a}'\), so at the points where it is defined \(f\) and \(g\) have three derivatives, and \(\vb{v} \times \vb{a} \ne \vb{0}\). There, by the derivative rules (\(\vb{p}\), \(\vb{u}\), \(\vb{w}\) are constant):

    \[
    \vb{v} = f'\vb{u} + g'\vb{w}, \qquad \vb{a} = f''\vb{u} + g''\vb{w}, \qquad \vb{a}' = f'''\vb{u} + g'''\vb{w} .
    \]

    Expand the cross product, using \(\vb{u} \times \vb{u} = \vb{w} \times \vb{w} = \vb{0}\) and \(\vb{w} \times \vb{u} = -\vb{u} \times \vb{w}\):

    \[
    \vb{v} \times \vb{a} = f'g''\,\vb{u} \times \vb{w} + g'f''\,\vb{w} \times \vb{u} = (f'g'' - g'f'')\,\vb{u} \times \vb{w} .
    \]

    Then

    \[
    (\vb{v} \times \vb{a}) \cdot \vb{a}' = (f'g'' - g'f'')\big(f'''\,(\vb{u} \times \vb{w}) \cdot \vb{u} + g'''\,(\vb{u} \times \vb{w}) \cdot \vb{w}\big) = (f'g'' - g'f'')(0 + 0) = 0,
    \]

    so \(\tau = \frac{(\vb{v} \times \vb{a}) \cdot \vb{a}'}{\norm{\vb{v} \times \vb{a}}^2} = 0\). In words: \(\vb{B} = \pm\frac{\vb{u} \times \vb{w}}{\norm{\vb{u} \times \vb{w}}}\) is the unit normal of the plane of part (a), so \(\vb{B}\) does not change, and a curve whose binormal does not change has no torsion.

    \[
    \boxed{\tau = 0 \text{ wherever it is defined}}
    \]

### Exercise 64

**Task.** DVD groove. (a) For the spiral \(r = \frac{t\theta}{2\pi}\), \(0 \le \theta \le 2\pi N\), explain why it has \(N\) loops, \(t\) units apart, and outer radius \(R = Nt\); sketch three loops. (b) Write an integral for its length \(L\). (c) Explain why \(\theta^2 + 1 \approx \theta^2\) for large \(N\) and use it to show \(L \approx t\pi N^2 = \frac{\pi R^2}{t}\). (d) For a DVD with inner radius \(2.5\) cm, outer radius \(5.9\) cm and \(t = 1.5\) microns \(= 1.5\times 10^{-6}\) m, what are the limits of integration? (e) Use (c) to find the length of the groove in centimeters and in miles.

??? success "Solution"
    Here \(t\) is a fixed positive number (the spacing), not a parameter; the parameter is \(\theta\).

    **(a)** As \(\theta\) increases by \(2\pi\), the point turns once around the origin and \(r\) increases by \(\frac{t\cdot 2\pi}{2\pi} = t\). So each turn is a loop, and consecutive loops are \(t\) units apart along every ray. From \(\theta = 0\) to \(\theta = 2\pi N\) there are \(\frac{2\pi N}{2\pi} = N\) full turns, so \(N\) loops. At the end, \(r = \frac{t\cdot 2\pi N}{2\pi} = Nt\).

    \[
    \boxed{N \text{ loops}, \quad R = r(2\pi N) = Nt}
    \]

    ![Three loops of the spiral r = tθ/(2π) for 0 ≤ θ ≤ 6π, drawn with t = 1: each loop is 1 unit farther out, and the spiral ends at radius 3.](../figures/14-review-ex64.svg){ .figure }

    **(b)** Polar arc length with \(f(\theta) = \frac{t\theta}{2\pi}\), \(f'(\theta) = \frac{t}{2\pi}\):

    \[
    L = \int_0^{2\pi N}\sqrt{\left(\frac{t\theta}{2\pi}\right)^2 + \left(\frac{t}{2\pi}\right)^2}\dd\theta .
    \]

    \[
    \boxed{L = \frac{t}{2\pi}\int_0^{2\pi N}\sqrt{\theta^2 + 1}\dd\theta}
    \]

    **(c)** For \(\theta \ge 1\), \(\sqrt{\theta^2 + 1} - \theta = \frac{1}{\sqrt{\theta^2 + 1} + \theta} \le \frac{1}{2\theta}\), which is tiny when \(\theta\) is large. When \(N\) is large, almost the whole interval \([0, 2\pi N]\) has large \(\theta\), so replacing \(\sqrt{\theta^2 + 1}\) by \(\theta\) changes the integral very little (relatively). Then

    \[
    L \approx \frac{t}{2\pi}\int_0^{2\pi N}\theta\dd\theta = \frac{t}{2\pi}\cdot\frac{(2\pi N)^2}{2} = \frac{t}{2\pi}\cdot 2\pi^2N^2 = t\pi N^2 .
    \]

    With \(N = \frac{R}{t}\) from part (a):

    \[
    \boxed{L \approx t\pi N^2 = t\pi\frac{R^2}{t^2} = \frac{\pi R^2}{t}}
    \]

    **(d)** Work in centimeters: \(t = 1.5\times 10^{-6}\) m \(= 1.5\times 10^{-4}\) cm. The groove starts where \(r = 2.5\) and ends where \(r = 5.9\); solving \(\frac{t\theta}{2\pi} = r\) gives \(\theta = \frac{2\pi r}{t}\):

    \[
    \theta_1 = \frac{2\pi(2.5)}{1.5\times 10^{-4}} = \frac{10^5\pi}{3} \approx 104{,}720, \qquad \theta_2 = \frac{2\pi(5.9)}{1.5\times 10^{-4}} = \frac{236{,}000\pi}{3} \approx 247{,}139 .
    \]

    \[
    \boxed{L = \frac{t}{2\pi}\int_{\theta_1}^{\theta_2}\sqrt{\theta^2 + 1}\dd\theta, \quad \theta_1 = \frac{2\pi(2.5)}{t} \approx 1.047\times 10^5, \quad \theta_2 = \frac{2\pi(5.9)}{t} \approx 2.471\times 10^5}
    \]

    **(e)** With \(\sqrt{\theta^2 + 1} \approx \theta\) (excellent here, since \(\theta > 10^5\)):

    \[
    L \approx \frac{t}{2\pi}\cdot\frac{\theta_2^2 - \theta_1^2}{2} = \frac{t}{4\pi}\cdot\frac{4\pi^2}{t^2}\big(5.9^2 - 2.5^2\big) = \frac{\pi\,(34.81 - 6.25)}{t} = \frac{28.56\,\pi}{1.5\times 10^{-4}} \text{ cm} = 190{,}400\,\pi \text{ cm} .
    \]

    That is about \(598{,}159\) cm. One mile is \(5280\cdot 12\cdot 2.54 = 160{,}934.4\) cm, so the length is \(\frac{598{,}159}{160{,}934.4} \approx 3.72\) miles.

    \[
    \boxed{L \approx 190{,}400\pi \text{ cm} \approx 5.98\times 10^5 \text{ cm} \approx 3.72 \text{ miles}}
    \]
