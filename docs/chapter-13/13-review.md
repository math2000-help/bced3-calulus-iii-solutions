# Chapter 13 Review Exercises

## Key formulas

!!! abstract "Vector operations in components"
    For \(\vb{u} = \ang{u_1, u_2, u_3}\), \(\vb{v} = \ang{v_1, v_2, v_3}\) and a scalar \(c\) (drop the third component in the plane):

    \[
    \begin{gathered}
    \vb{u} + \vb{v} = \ang{u_1 + v_1, u_2 + v_2, u_3 + v_3}, \qquad c\vb{u} = \ang{c u_1, c u_2, c u_3}, \\
    \norm{\vb{u}} = \sqrt{u_1^2 + u_2^2 + u_3^2} .
    \end{gathered}
    \]

    The vector from \(P(x_1, y_1, z_1)\) to \(Q(x_2, y_2, z_2)\) is \(\overrightarrow{PQ} = \ang{x_2 - x_1, y_2 - y_1, z_2 - z_1}\), and the midpoint of \(PQ\) is \(\left(\frac{x_1 + x_2}{2}, \frac{y_1 + y_2}{2}, \frac{z_1 + z_2}{2}\right)\).

    *When to use:* Exercises 2–11, 16, 18, 26–30.

!!! note "Properties of vector addition and scalar multiplication"
    For vectors \(\vb{u}\), \(\vb{v}\), \(\vb{w}\) and scalars \(a\), \(c\):

    - \(\vb{u} + \vb{v} = \vb{v} + \vb{u}\) (commutative) and \((\vb{u} + \vb{v}) + \vb{w} = \vb{u} + (\vb{v} + \vb{w})\) (associative);
    - \(\vb{u} + \vb{0} = \vb{u}\) and \(\vb{u} + (-\vb{u}) = \vb{0}\);
    - \(c(\vb{u} + \vb{v}) = c\vb{u} + c\vb{v}\), \((a + c)\vb{u} = a\vb{u} + c\vb{u}\), \(a(c\vb{u}) = (ac)\vb{u}\), \(\norm{c\vb{u}} = \norm{c}\,\norm{\vb{u}}\).

    Two nonzero vectors are **parallel** when one is a scalar multiple of the other: \(\vb{v} = c\vb{u}\) for some \(c \neq 0\).

    *When to use:* Exercises 1(a), 1(c), 15.

!!! abstract "Unit vectors and prescribed lengths"
    For \(\vb{v} \neq \vb{0}\), the unit vector in the direction of \(\vb{v}\) is \(\dfrac{\vb{v}}{\norm{\vb{v}}}\), and

    \[
    \vb{v} = \norm{\vb{v}} \cdot \frac{\vb{v}}{\norm{\vb{v}}} \qquad \text{(magnitude times direction)}.
    \]

    A vector of length \(L > 0\) in the direction of \(\vb{v}\) is \(L\dfrac{\vb{v}}{\norm{\vb{v}}}\); in the opposite direction it is \(-L\dfrac{\vb{v}}{\norm{\vb{v}}}\).

    In the plane, a vector of length \(L\) that makes the angle \(\theta\) (counterclockwise) with the positive \(x\)-axis is \(L\ang{\cos\theta, \sin\theta}\).

    *When to use:* Exercises 1(b), 8–11, 17, 18(c), 26–30.

!!! abstract "Spheres and balls"
    The sphere with center \((a, b, c)\) and radius \(r\) is

    \[
    (x - a)^2 + (y - b)^2 + (z - c)^2 = r^2 .
    \]

    Replacing \(=\) by \(<\) (or \(\le\)) gives the points inside (the open or closed ball); \(>\) gives the points outside. An equation \(x^2 + y^2 + z^2 + Dx + Ey + Fz + G = 0\) is put in this form by **completing the square** in each variable: \(x^2 + Dx = \left(x + \frac{D}{2}\right)^2 - \frac{D^2}{4}\). If the right side comes out positive the set is a sphere, zero a single point, negative the empty set.

    *When to use:* Exercises 19–25.

!!! abstract "Dot product, angle and projections"
    For nonzero \(\vb{u}\), \(\vb{v}\) with angle \(\theta\) between them (\(0 \le \theta \le \pi\)):

    \[
    \vb{u} \cdot \vb{v} = u_1 v_1 + u_2 v_2 + u_3 v_3 = \norm{\vb{u}}\,\norm{\vb{v}} \cos\theta, \qquad \cos\theta = \frac{\vb{u} \cdot \vb{v}}{\norm{\vb{u}}\,\norm{\vb{v}}} .
    \]

    \(\vb{u}\) and \(\vb{v}\) are orthogonal exactly when \(\vb{u} \cdot \vb{v} = 0\). The scalar component and the projection of \(\vb{u}\) onto \(\vb{v}\) are

    \[
    \operatorname{scal}_{\vb{v}}\vb{u} = \frac{\vb{u} \cdot \vb{v}}{\norm{\vb{v}}}, \qquad \operatorname{proj}_{\vb{v}}\vb{u} = \frac{\vb{u} \cdot \vb{v}}{\vb{v} \cdot \vb{v}}\,\vb{v} .
    \]

    *When to use:* Exercises 12, 14, 32, 33, 37, 42(a).

!!! abstract "Work"
    A constant force \(\vb{F}\) that moves an object along the displacement vector \(\vb{d}\) does the work

    \[
    W = \vb{F} \cdot \vb{d} = \norm{\vb{F}}\,\norm{\vb{d}} \cos\theta ,
    \]

    where \(\theta\) is the angle between \(\vb{F}\) and \(\vb{d}\). Units: foot-pounds (ft-lb) or newton-meters (joules, J).

    *When to use:* Exercises 35, 36, 38.

!!! abstract "Cross product"
    For \(\vb{u} = \ang{u_1, u_2, u_3}\) and \(\vb{v} = \ang{v_1, v_2, v_3}\):

    \[
    \vb{u} \times \vb{v} = \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ u_1 & u_2 & u_3 \\ v_1 & v_2 & v_3 \end{vmatrix} = \begin{vmatrix} u_2 & u_3 \\ v_2 & v_3 \end{vmatrix}\vb{i} - \begin{vmatrix} u_1 & u_3 \\ v_1 & v_3 \end{vmatrix}\vb{j} + \begin{vmatrix} u_1 & u_2 \\ v_1 & v_2 \end{vmatrix}\vb{k} .
    \]

    \(\vb{u} \times \vb{v}\) is orthogonal to both \(\vb{u}\) and \(\vb{v}\) (right-hand rule), and \(\norm{\vb{u} \times \vb{v}} = \norm{\vb{u}}\,\norm{\vb{v}} \sin\theta\).

    - Area of the parallelogram with sides \(\vb{u}\), \(\vb{v}\): \(\norm{\vb{u} \times \vb{v}}\). Area of the triangle with sides \(\vb{u}\), \(\vb{v}\): \(\frac12 \norm{\vb{u} \times \vb{v}}\).
    - Torque of a force \(\vb{F}\) applied at the end of \(\vb{r}\): \(\boldsymbol{\tau} = \vb{r} \times \vb{F}\), with \(\norm{\boldsymbol{\tau}} = \norm{\vb{r}}\,\norm{\vb{F}} \sin\theta\).

    *When to use:* Exercises 13, 39–45, 49–53, 55, 57, 58.

!!! abstract "Volume of a parallelepiped"
    The parallelepiped with edges \(\vb{u}\), \(\vb{v}\), \(\vb{w}\) from one corner has volume

    \[
    V = \norm{\vb{u} \cdot (\vb{v} \times \vb{w})} ,
    \]

    the absolute value of the scalar triple product.

    *When to use:* Exercise 34.

!!! abstract "Lines in space"
    The line through \(P_0(x_0, y_0, z_0)\) with direction \(\vb{v} = \ang{a, b, c} \neq \vb{0}\) is

    \[
    \vb{r}(t) = \ang{x_0, y_0, z_0} + t\ang{a, b, c} = \ang{x_0 + at, y_0 + bt, z_0 + ct}, \quad -\infty < t < \infty .
    \]

    The segment from \(P_0\) to \(P_1\) is \(\vb{r}(t) = \overrightarrow{OP_0} + t\,\overrightarrow{P_0 P_1}\) for \(0 \le t \le 1\). Two lines are parallel when their direction vectors are parallel. A direction orthogonal to two nonparallel vectors \(\vb{a}\), \(\vb{b}\) is \(\vb{a} \times \vb{b}\).

    *When to use:* Exercises 1(d), 46–50, 52, 53, 55.

!!! abstract "Planes"
    The plane through \(P_0(x_0, y_0, z_0)\) with normal vector \(\vb{n} = \ang{a, b, c} \neq \vb{0}\) is

    \[
    a(x - x_0) + b(y - y_0) + c(z - z_0) = 0, \quad \text{that is,} \quad ax + by + cz = d \ \text{ with } d = a x_0 + b y_0 + c z_0 .
    \]

    - Through three points \(P\), \(Q\), \(R\) not on one line: \(\vb{n} = \overrightarrow{PQ} \times \overrightarrow{PR}\).
    - Parallel planes have parallel normals; orthogonal planes have orthogonal normals.
    - A line with direction \(\vb{v}\) is parallel to (or lies in) a plane with normal \(\vb{n}\) exactly when \(\vb{v} \cdot \vb{n} = 0\).
    - Two nonparallel planes meet in a line with direction \(\vb{n}_1 \times \vb{n}_2\).
    - Intercepts: put the other two variables equal to \(0\).

    *When to use:* Exercises 1(e), 1(f), 51–57.

!!! abstract "Distances"
    From a point \(Q\) to the line through \(P\) with direction \(\vb{v}\):

    \[
    d = \frac{\norm{\vb{v} \times \overrightarrow{PQ}}}{\norm{\vb{v}}} .
    \]

    From a point \((x_0, y_0, z_0)\) to the plane \(ax + by + cz = d\):

    \[
    \text{distance} = \frac{\norm{a x_0 + b y_0 + c z_0 - d}}{\sqrt{a^2 + b^2 + c^2}} .
    \]

    *When to use:* Exercises 58, 59.

!!! abstract "Cylinders and traces"
    An equation that does not contain one of the variables is a **cylinder** parallel to the axis of the missing variable: its trace in every plane perpendicular to that axis is the same curve.

    The **trace** of a surface in a coordinate plane comes from setting the third variable equal to \(0\) (\(xy\)-trace: \(z = 0\); \(xz\)-trace: \(y = 0\); \(yz\)-trace: \(x = 0\)). The **intercepts** on an axis come from setting the other two variables equal to \(0\).

    *When to use:* Exercises 31, 60–74, 76.

!!! abstract "The six standard quadric surfaces"
    Written with the \(z\)-axis as the axis (\(a, b, c > 0\)); exchanging the roles of the variables moves the axis.

    - **Ellipsoid:** \(\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} + \dfrac{z^2}{c^2} = 1\). All traces ellipses.
    - **Elliptic paraboloid:** \(z = \dfrac{x^2}{a^2} + \dfrac{y^2}{b^2}\). Horizontal traces ellipses, vertical traces parabolas.
    - **Hyperboloid of one sheet:** \(\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} - \dfrac{z^2}{c^2} = 1\). Horizontal traces ellipses, vertical traces hyperbolas.
    - **Hyperboloid of two sheets:** \(-\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} + \dfrac{z^2}{c^2} = 1\). Exists only for \(\norm{z} \ge c\); horizontal traces ellipses there, vertical traces hyperbolas.
    - **Elliptic cone:** \(\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = \dfrac{z^2}{c^2}\). Horizontal traces ellipses, traces in vertical planes through the axis pairs of lines.
    - **Hyperbolic paraboloid:** \(z = \dfrac{x^2}{a^2} - \dfrac{y^2}{b^2}\). Saddle; traces in the planes \(x = 0\) and \(y = 0\) are parabolas opening in opposite directions, horizontal traces hyperbolas (two lines for \(z = 0\)).

!!! note "Recognizing a quadric surface"
    Move every term to the form above (divide by the constant so that the right side is \(1\), or solve for the variable that appears only to the first power).

    - Three squared variables and a constant: count the minus signs on the left of "\(= 1\)": none gives an ellipsoid, one gives a hyperboloid of one sheet, two give a hyperboloid of two sheets. The axis is the variable with the odd sign.
    - Three squared variables and no constant: an elliptic cone; its axis is the variable alone on one side.
    - One variable to the first power and two squared: an elliptic paraboloid if the squares have the same sign, a hyperbolic paraboloid if they have opposite signs. The axis is the first-power variable.

    *When to use:* Exercises 60–76.

## Solutions

### Exercise 1

**Task.** True or false? Explain or give a counterexample. (a) \(2\vb{u} + \vb{v} = \vb{v} + 2\vb{u}\) for all vectors \(\vb{u}\), \(\vb{v}\). (b) The vector with the direction of \(\vb{u}\) and the length of \(\vb{v}\) equals the vector with the direction of \(\vb{v}\) and the length of \(\vb{u}\). (c) If \(\vb{u} \neq \vb{0}\) and \(\vb{u} + \vb{v} = \vb{0}\), then \(\vb{u}\) and \(\vb{v}\) are parallel. (d) The lines \(x = 3 + t\), \(y = 4 + 2t\), \(z = 2 - t\) and \(x = 2t\), \(y = 4t\), \(z = t\) are parallel. (e) The first line in (d) is parallel to the plane \(x + 2y + 5z = 3\). (f) Two distinct planes that intersect always have a plane orthogonal to both.

??? success "Solution"
    **(a) True.** Vector addition is commutative (box "Properties of vector addition and scalar multiplication"). Apply it to the two vectors \(2\vb{u}\) and \(\vb{v}\): \(2\vb{u} + \vb{v} = \vb{v} + 2\vb{u}\). In components, with \(\vb{u} = \ang{u_1, u_2, u_3}\) and \(\vb{v} = \ang{v_1, v_2, v_3}\), both sides equal \(\ang{2u_1 + v_1, 2u_2 + v_2, 2u_3 + v_3}\), because addition of real numbers is commutative.

    **(b) False.** The first vector is \(\norm{\vb{v}}\dfrac{\vb{u}}{\norm{\vb{u}}}\), which points along \(\vb{u}\); the second is \(\norm{\vb{u}}\dfrac{\vb{v}}{\norm{\vb{v}}}\), which points along \(\vb{v}\). Counterexample: \(\vb{u} = \ang{1, 0}\), \(\vb{v} = \ang{0, 2}\), so \(\norm{\vb{u}} = 1\) and \(\norm{\vb{v}} = 2\):

    \[
    \norm{\vb{v}}\frac{\vb{u}}{\norm{\vb{u}}} = 2\cdot\frac{\ang{1, 0}}{1} = \ang{2, 0}, \qquad \norm{\vb{u}}\frac{\vb{v}}{\norm{\vb{v}}} = 1\cdot\frac{\ang{0, 2}}{2} = \ang{0, 1} .
    \]

    These are different vectors. (The two vectors agree only when \(\vb{u} = \vb{v}\).)

    **(c) True.** From \(\vb{u} + \vb{v} = \vb{0}\), add \(-\vb{u}\) to both sides: \(\vb{v} = -\vb{u} = (-1)\vb{u}\). So \(\vb{v}\) is the scalar multiple \(c\vb{u}\) with \(c = -1 \neq 0\); since \(\vb{u} \neq \vb{0}\), also \(\vb{v} \neq \vb{0}\), and the two vectors are parallel (they point in opposite directions).

    **(d) False.** Reading off the coefficients of \(t\), the direction vectors are \(\vb{v}_1 = \ang{1, 2, -1}\) and \(\vb{v}_2 = \ang{2, 4, 1}\). If \(\vb{v}_2 = c\vb{v}_1\), the first components give \(c = 2\), but then the third component would be \(2\cdot(-1) = -2 \neq 1\). So the directions are not parallel, and neither are the lines.

    **(e) True.** The line has direction \(\vb{v} = \ang{1, 2, -1}\) and the plane has normal \(\vb{n} = \ang{1, 2, 5}\) (coefficients of \(x, y, z\)). Then

    \[
    \vb{v} \cdot \vb{n} = 1\cdot 1 + 2\cdot 2 + (-1)\cdot 5 = 1 + 4 - 5 = 0,
    \]

    so the direction of the line is orthogonal to the normal, and the line is parallel to the plane or lies in it. The point \((3, 4, 2)\) of the line (\(t = 0\)) gives \(3 + 2\cdot 4 + 5\cdot 2 = 21 \neq 3\), so the line is not in the plane: it is parallel to the plane and never meets it.

    **(f) True.** Let the planes have normals \(\vb{n}_1\), \(\vb{n}_2\). They intersect and are distinct, so they are not parallel, and \(\vb{n}_1\), \(\vb{n}_2\) are not parallel. Then \(\vb{m} = \vb{n}_1 \times \vb{n}_2 \neq \vb{0}\), and \(\vb{m}\) is orthogonal to \(\vb{n}_1\) and to \(\vb{n}_2\). Take any plane with normal \(\vb{m}\) (for example through a point of the line of intersection). Its normal is orthogonal to each of the other normals, so it is orthogonal to both planes. (Its direction \(\vb{m}\) is the direction of the line where the two planes meet.)

    \[
    \boxed{\text{(a) True} \quad \text{(b) False} \quad \text{(c) True} \quad \text{(d) False} \quad \text{(e) True} \quad \text{(f) True}}
    \]

### Vectors for Exercises 2–5

In Exercises 2–5, \(\vb{u} = \ang{3, -4}\) and \(\vb{v} = \ang{-1, 2}\). Each computation uses "Vector operations in components": multiply each component by the scalar, then add or subtract component by component.

### Exercise 2

**Task.** Evaluate \(\vb{u} - \vb{v}\) for \(\vb{u} = \ang{3, -4}\), \(\vb{v} = \ang{-1, 2}\).

??? success "Solution"
    Subtract component by component:

    \[
    \vb{u} - \vb{v} = \ang{3 - (-1), -4 - 2} = \ang{3 + 1, -6} = \ang{4, -6} .
    \]

    \[
    \boxed{\vb{u} - \vb{v} = \ang{4, -6}}
    \]

### Exercise 3

**Task.** Evaluate \(-3\vb{v}\) for \(\vb{v} = \ang{-1, 2}\).

??? success "Solution"
    Multiply each component by \(-3\):

    \[
    -3\vb{v} = \ang{-3\cdot(-1), -3\cdot 2} = \ang{3, -6} .
    \]

    \[
    \boxed{-3\vb{v} = \ang{3, -6}}
    \]

### Exercise 4

**Task.** Evaluate \(\vb{u} + 2\vb{v}\) for \(\vb{u} = \ang{3, -4}\), \(\vb{v} = \ang{-1, 2}\).

??? success "Solution"
    First \(2\vb{v} = \ang{2\cdot(-1), 2\cdot 2} = \ang{-2, 4}\). Then

    \[
    \vb{u} + 2\vb{v} = \ang{3 + (-2), -4 + 4} = \ang{1, 0} .
    \]

    \[
    \boxed{\vb{u} + 2\vb{v} = \ang{1, 0}}
    \]

### Exercise 5

**Task.** Evaluate \(2\vb{v} - \vb{u}\) for \(\vb{u} = \ang{3, -4}\), \(\vb{v} = \ang{-1, 2}\).

??? success "Solution"
    With \(2\vb{v} = \ang{-2, 4}\) from Exercise 4:

    \[
    2\vb{v} - \vb{u} = \ang{-2 - 3, 4 - (-4)} = \ang{-5, 8} .
    \]

    \[
    \boxed{2\vb{v} - \vb{u} = \ang{-5, 8}}
    \]

### Vectors for Exercises 6–15

In Exercises 6–15, \(\vb{u} = \ang{2, 4, -5}\), \(\vb{v} = \ang{-6, 10, 2}\) and \(\vb{w} = \ang{4, -8, 8}\). Their lengths, used several times below:

\[
\begin{gathered}
\norm{\vb{u}} = \sqrt{2^2 + 4^2 + (-5)^2} = \sqrt{4 + 16 + 25} = \sqrt{45} = 3\sqrt{5}, \\
\norm{\vb{w}} = \sqrt{4^2 + (-8)^2 + 8^2} = \sqrt{16 + 64 + 64} = \sqrt{144} = 12 .
\end{gathered}
\]

### Exercise 6

**Task.** Compute \(\vb{u} - 3\vb{v}\) for \(\vb{u} = \ang{2, 4, -5}\), \(\vb{v} = \ang{-6, 10, 2}\).

??? success "Solution"
    First \(3\vb{v} = \ang{3\cdot(-6), 3\cdot 10, 3\cdot 2} = \ang{-18, 30, 6}\). Then

    \[
    \vb{u} - 3\vb{v} = \ang{2 - (-18), 4 - 30, -5 - 6} = \ang{20, -26, -11} .
    \]

    \[
    \boxed{\vb{u} - 3\vb{v} = \ang{20, -26, -11}}
    \]

### Exercise 7

**Task.** Compute \(\norm{\vb{u} + \vb{v}}\) for \(\vb{u} = \ang{2, 4, -5}\), \(\vb{v} = \ang{-6, 10, 2}\).

??? success "Solution"
    Add component by component:

    \[
    \vb{u} + \vb{v} = \ang{2 + (-6), 4 + 10, -5 + 2} = \ang{-4, 14, -3} .
    \]

    Then by the magnitude formula

    \[
    \norm{\vb{u} + \vb{v}} = \sqrt{(-4)^2 + 14^2 + (-3)^2} = \sqrt{16 + 196 + 9} = \sqrt{221} \approx 14.87 .
    \]

    \[
    \boxed{\norm{\vb{u} + \vb{v}} = \sqrt{221} \approx 14.87}
    \]

### Exercise 8

**Task.** Find the unit vector with the same direction as \(\vb{u} = \ang{2, 4, -5}\).

??? success "Solution"
    Divide \(\vb{u}\) by its length \(\norm{\vb{u}} = 3\sqrt{5}\) (heading above):

    \[
    \frac{\vb{u}}{\norm{\vb{u}}} = \frac{1}{3\sqrt{5}}\ang{2, 4, -5} = \ang{\frac{2}{3\sqrt{5}}, \frac{4}{3\sqrt{5}}, -\frac{5}{3\sqrt{5}}} = \ang{\frac{2\sqrt{5}}{15}, \frac{4\sqrt{5}}{15}, -\frac{\sqrt{5}}{3}} .
    \]

    (For the last form multiply top and bottom by \(\sqrt{5}\): \(\frac{2}{3\sqrt5} = \frac{2\sqrt5}{15}\), \(\frac{4}{3\sqrt5} = \frac{4\sqrt5}{15}\), \(\frac{5}{3\sqrt5} = \frac{5\sqrt5}{15} = \frac{\sqrt5}{3}\).) Check: \(\frac{4 + 16 + 25}{45} = 1\).

    \[
    \boxed{\frac{\vb{u}}{\norm{\vb{u}}} = \frac{1}{3\sqrt5}\ang{2, 4, -5} = \ang{\frac{2\sqrt5}{15}, \frac{4\sqrt5}{15}, -\frac{\sqrt5}{3}}}
    \]

### Exercise 9

**Task.** Write \(\vb{w} = \ang{4, -8, 8}\) as its magnitude times a unit vector in its direction.

??? success "Solution"
    From the heading, \(\norm{\vb{w}} = 12\). The unit vector is

    \[
    \frac{\vb{w}}{\norm{\vb{w}}} = \frac{1}{12}\ang{4, -8, 8} = \ang{\frac{1}{3}, -\frac{2}{3}, \frac{2}{3}} ,
    \]

    and its length is \(\sqrt{\frac19 + \frac49 + \frac49} = \sqrt{1} = 1\). So

    \[
    \boxed{\vb{w} = 12\ang{\frac{1}{3}, -\frac{2}{3}, \frac{2}{3}}}
    \]

### Exercise 10

**Task.** Find a vector in the direction of \(\vb{w} = \ang{4, -8, 8}\) that is \(10\) times as long as \(\vb{w}\).

??? success "Solution"
    Multiplying by the positive scalar \(10\) keeps the direction and multiplies the length by \(\norm{10} = 10\):

    \[
    10\vb{w} = \ang{10\cdot 4, 10\cdot(-8), 10\cdot 8} = \ang{40, -80, 80}, \qquad \norm{10\vb{w}} = 10\cdot 12 = 120 .
    \]

    \[
    \boxed{10\vb{w} = \ang{40, -80, 80}}
    \]

### Exercise 11

**Task.** Find a vector in the direction of \(\vb{w} = \ang{4, -8, 8}\) with length \(10\).

??? success "Solution"
    Length \(10\) times the unit vector of Exercise 9:

    \[
    10\,\frac{\vb{w}}{\norm{\vb{w}}} = 10\ang{\frac{1}{3}, -\frac{2}{3}, \frac{2}{3}} = \ang{\frac{10}{3}, -\frac{20}{3}, \frac{20}{3}} .
    \]

    Check: \(\sqrt{\frac{100}{9} + \frac{400}{9} + \frac{400}{9}} = \sqrt{\frac{900}{9}} = \sqrt{100} = 10\).

    \[
    \boxed{\ang{\frac{10}{3}, -\frac{20}{3}, \frac{20}{3}}}
    \]

### Exercise 12

**Task.** Compute \(\vb{u} \cdot \vb{v}\) for \(\vb{u} = \ang{2, 4, -5}\), \(\vb{v} = \ang{-6, 10, 2}\).

??? success "Solution"
    Multiply matching components and add:

    \[
    \vb{u} \cdot \vb{v} = 2\cdot(-6) + 4\cdot 10 + (-5)\cdot 2 = -12 + 40 - 10 = 18 .
    \]

    \[
    \boxed{\vb{u} \cdot \vb{v} = 18}
    \]

### Exercise 13

**Task.** Compute \(\vb{u} \times \vb{v}\) for \(\vb{u} = \ang{2, 4, -5}\), \(\vb{v} = \ang{-6, 10, 2}\).

??? success "Solution"
    By the determinant formula (box "Cross product"):

    \[
    \begin{aligned}
    \vb{u} \times \vb{v} &= \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ 2 & 4 & -5 \\ -6 & 10 & 2 \end{vmatrix} \\
    &= \begin{vmatrix} 4 & -5 \\ 10 & 2 \end{vmatrix}\vb{i} - \begin{vmatrix} 2 & -5 \\ -6 & 2 \end{vmatrix}\vb{j} + \begin{vmatrix} 2 & 4 \\ -6 & 10 \end{vmatrix}\vb{k} \\
    &= \bigl(4\cdot 2 - (-5)\cdot 10\bigr)\vb{i} - \bigl(2\cdot 2 - (-5)\cdot (-6)\bigr)\vb{j} + \bigl(2\cdot 10 - 4\cdot (-6)\bigr)\vb{k} \\
    &= \bigl(8 - (-50)\bigr)\vb{i} - \bigl(4 - 30\bigr)\vb{j} + \bigl(20 - (-24)\bigr)\vb{k} \\
    &= 58\vb{i} + 26\vb{j} + 44\vb{k} = \ang{58, 26, 44} .
    \end{aligned}
    \]

    Check that the result is orthogonal to both vectors:

    \[
    \begin{gathered}
    \ang{58, 26, 44} \cdot \vb{u} = 116 + 104 - 220 = 0, \\
    \ang{58, 26, 44} \cdot \vb{v} = -348 + 260 + 88 = 0 .
    \end{gathered}
    \]

    \[
    \boxed{\vb{u} \times \vb{v} = \ang{58, 26, 44}}
    \]

### Exercise 14

**Task.** For what value of \(a\) is \(\vb{v} = \ang{-6, 10, 2}\) orthogonal to \(\vb{y} = \ang{a, 1, -3}\)?

??? success "Solution"
    Two vectors are orthogonal exactly when their dot product is \(0\):

    \[
    \begin{gathered}
    \vb{v} \cdot \vb{y} = -6\cdot a + 10\cdot 1 + 2\cdot(-3) = -6a + 10 - 6 = -6a + 4 , \\
    -6a + 4 = 0 \;\Longrightarrow\; a = \frac{4}{6} = \frac{2}{3} .
    \end{gathered}
    \]

    Check: \(\ang{-6, 10, 2} \cdot \ang{\frac23, 1, -3} = -4 + 10 - 6 = 0\).

    \[
    \boxed{a = \frac{2}{3}}
    \]

### Exercise 15

**Task.** For what value of \(a\) is \(\vb{w} = \ang{4, -8, 8}\) parallel to \(\vb{y} = \ang{a, 6, -6}\)?

??? success "Solution"
    Parallel means \(\vb{y} = c\vb{w}\) for some scalar \(c \neq 0\):

    \[
    \ang{a, 6, -6} = \ang{4c, -8c, 8c} .
    \]

    The second components give \(6 = -8c\), so \(c = -\frac{3}{4}\). The third components must agree with this: \(8c = 8\cdot\left(-\frac34\right) = -6\). They do. The first components then give

    \[
    a = 4c = 4\cdot\left(-\frac{3}{4}\right) = -3 .
    \]

    Check: \(-\frac34\ang{4, -8, 8} = \ang{-3, 6, -6}\).

    \[
    \boxed{a = -3}
    \]

### Exercise 16

**Task.** Find scalars \(a\), \(b\), \(c\) with \(\ang{2, 2, 2} = a\ang{1, 1, 0} + b\ang{0, 1, 1} + c\ang{1, 0, 1}\).

??? success "Solution"
    Combine the right side into one vector:

    \[
    a\ang{1, 1, 0} + b\ang{0, 1, 1} + c\ang{1, 0, 1} = \ang{a + c, a + b, b + c} .
    \]

    Two vectors are equal when their components are equal:

    \[
    a + c = 2, \qquad a + b = 2, \qquad b + c = 2 .
    \]

    Add the three equations: \(2a + 2b + 2c = 6\), so \(a + b + c = 3\). Subtract each equation from this:

    \[
    b = 3 - (a + c) = 3 - 2 = 1, \qquad c = 3 - (a + b) = 1, \qquad a = 3 - (b + c) = 1 .
    \]

    Check: \(\ang{1, 1, 0} + \ang{0, 1, 1} + \ang{1, 0, 1} = \ang{2, 2, 2}\).

    \[
    \boxed{a = 1,\quad b = 1,\quad c = 1}
    \]

### Exercise 17

**Task.** The positive \(x\)-axis points east and the positive \(y\)-axis north. (a) An airliner flies northwest at \(550\) mi/hr in calm air; write its velocity as \(\vb{v} = a\vb{i} + b\vb{j}\). (b) It flies northwest at \(550\) mi/hr relative to the air in a southerly crosswind \(\vb{w} = \ang{0, 40}\). Find its velocity relative to the ground.

??? success "Solution"
    **(a)** Northwest is halfway between north (\(90^\circ\)) and west (\(180^\circ\)), so the direction angle measured counterclockwise from east is \(\theta = 135^\circ\). A vector of length \(550\) at this angle (box "Unit vectors and prescribed lengths") is

    \[
    \vb{v} = 550\ang{\cos 135^\circ, \sin 135^\circ} = 550\ang{-\frac{\sqrt2}{2}, \frac{\sqrt2}{2}} = \ang{-275\sqrt2, 275\sqrt2} .
    \]

    \[
    \boxed{\vb{v} = -275\sqrt2\,\vb{i} + 275\sqrt2\,\vb{j},\quad a = -275\sqrt2 \approx -388.9,\ b = 275\sqrt2 \approx 388.9}
    \]

    **(b)** A southerly wind blows from the south toward the north, which matches \(\vb{w} = \ang{0, 40}\). The ground velocity is the air velocity from (a) plus the wind:

    \[
    \vb{v}_g = \vb{v} + \vb{w} = \ang{-275\sqrt2, 275\sqrt2 + 40} \approx \ang{-388.9, 428.9} .
    \]

    For a picture of the result, its speed and direction are

    \[
    \begin{aligned}
    \norm{\vb{v}_g} &= \sqrt{(275\sqrt2)^2 + (275\sqrt2 + 40)^2} = \sqrt{151250 + 151250 + 22000\sqrt2 + 1600} \\
    &= \sqrt{304100 + 22000\sqrt2} \approx 579.0 \text{ mi/hr},
    \end{aligned}
    \]

    and the angle with the north direction is \(\arctan\dfrac{388.9}{428.9} \approx 42.2^\circ\) toward the west (direction angle \(\approx 132.2^\circ\)).

    ![Air velocity v (red, northwest), wind w (blue, north) and ground velocity v + w (green).](../figures/13-review-ex17.svg){ .figure }

    \[
    \boxed{\vb{v}_g = \ang{-275\sqrt2, 275\sqrt2 + 40} \approx \ang{-388.9, 428.9} \text{ mi/hr}}
    \]

    (speed about \(579\) mi/hr, about \(42.2^\circ\) west of north).

### Exercise 18

**Task.** \(\overrightarrow{PQ}\) goes from \(P(2, 0, 6)\) to \(Q(2, -8, 5)\). (a) Find the position vector equal to \(\overrightarrow{PQ}\). (b) Find the midpoint \(M\) of \(PQ\) and the magnitude of \(\overrightarrow{PM}\). (c) Find a vector of length \(8\) with direction opposite to \(\overrightarrow{PQ}\).

??? success "Solution"
    **(a)** Subtract the coordinates of the initial point from those of the terminal point:

    \[
    \overrightarrow{PQ} = \ang{2 - 2, -8 - 0, 5 - 6} = \ang{0, -8, -1} .
    \]

    The position vector equal to it starts at the origin and ends at \((0, -8, -1)\).

    \[
    \boxed{\overrightarrow{PQ} = \ang{0, -8, -1}}
    \]

    **(b)** Average the coordinates (midpoint formula):

    \[
    M = \left(\frac{2 + 2}{2}, \frac{0 + (-8)}{2}, \frac{6 + 5}{2}\right) = \left(2, -4, \frac{11}{2}\right) .
    \]

    Then

    \[
    \begin{gathered}
    \overrightarrow{PM} = \ang{2 - 2, -4 - 0, \frac{11}{2} - 6} = \ang{0, -4, -\frac{1}{2}}, \\
    \norm{\overrightarrow{PM}} = \sqrt{0 + 16 + \frac14} = \sqrt{\frac{65}{4}} = \frac{\sqrt{65}}{2} \approx 4.03 .
    \end{gathered}
    \]

    (This is half of \(\norm{\overrightarrow{PQ}} = \sqrt{0 + 64 + 1} = \sqrt{65}\), as it should be.)

    \[
    \boxed{M = \left(2, -4, \tfrac{11}{2}\right), \quad \norm{\overrightarrow{PM}} = \frac{\sqrt{65}}{2} \approx 4.03}
    \]

    **(c)** The unit vector in the direction of \(\overrightarrow{PQ}\) is \(\dfrac{\ang{0, -8, -1}}{\sqrt{65}}\). A vector of length \(8\) in the opposite direction is

    \[
    -8\,\frac{\ang{0, -8, -1}}{\sqrt{65}} = \ang{0, \frac{64}{\sqrt{65}}, \frac{8}{\sqrt{65}}} \approx \ang{0, 7.94, 0.99} .
    \]

    Check: \(\sqrt{\frac{64^2 + 8^2}{65}} = \sqrt{\frac{4096 + 64}{65}} = \sqrt{64} = 8\).

    \[
    \boxed{\ang{0, \frac{64}{\sqrt{65}}, \frac{8}{\sqrt{65}}}}
    \]

### Method for Exercises 19–21

Use the box "Spheres and balls": the distance from \((x, y, z)\) to the center \((a, b, c)\) is

\[
\sqrt{(x - a)^2 + (y - b)^2 + (z - c)^2} .
\]

"On the sphere" means this distance equals \(r\), "inside" means it is less than \(r\), "outside" means it is greater than \(r\). Squaring both sides (both are nonnegative) removes the square root.

### Exercise 19

**Task.** Use set notation for the sphere of radius \(4\) centered at \((1, 0, -1)\).

??? success "Solution"
    Here \((a, b, c) = (1, 0, -1)\) and \(r = 4\), so \(r^2 = 16\):

    \[
    \boxed{\{(x, y, z) : (x - 1)^2 + y^2 + (z + 1)^2 = 16\}}
    \]

### Exercise 20

**Task.** Use set notation for the points inside the sphere of radius \(10\) centered at \((2, 4, -3)\).

??? success "Solution"
    Here \((a, b, c) = (2, 4, -3)\), \(r = 10\), \(r^2 = 100\), and "inside" gives a strict inequality:

    \[
    \boxed{\{(x, y, z) : (x - 2)^2 + (y - 4)^2 + (z + 3)^2 < 100\}}
    \]

### Exercise 21

**Task.** Use set notation for the points outside the sphere of radius \(2\) centered at \((0, 1, 0)\).

??? success "Solution"
    Here \((a, b, c) = (0, 1, 0)\), \(r = 2\), \(r^2 = 4\), and "outside" gives the strict inequality \(>\):

    \[
    \boxed{\{(x, y, z) : x^2 + (y - 1)^2 + z^2 > 4\}}
    \]

### Method for Exercises 22–25

Complete the square in each variable (box "Spheres and balls"), move the constants to the right side, and compare with \((x - a)^2 + (y - b)^2 + (z - c)^2 = r^2\).

### Exercise 22

**Task.** Describe the set \(x^2 - 6x + y^2 + 8y + z^2 - 2z - 23 = 0\).

??? success "Solution"
    Complete the squares:

    \[
    x^2 - 6x = (x - 3)^2 - 9, \qquad y^2 + 8y = (y + 4)^2 - 16, \qquad z^2 - 2z = (z - 1)^2 - 1 .
    \]

    Substitute:

    \[
    \begin{gathered}
    (x - 3)^2 - 9 + (y + 4)^2 - 16 + (z - 1)^2 - 1 - 23 = 0 \\
    (x - 3)^2 + (y + 4)^2 + (z - 1)^2 = 9 + 16 + 1 + 23 = 49 = 7^2 .
    \end{gathered}
    \]

    \[
    \boxed{\text{Sphere with center } (3, -4, 1) \text{ and radius } 7}
    \]

### Exercise 23

**Task.** Describe the set \(x^2 - x + y^2 + 4y + z^2 - 6z + 11 \le 0\).

??? success "Solution"
    Complete the squares:

    \[
    x^2 - x = \left(x - \frac12\right)^2 - \frac14, \qquad y^2 + 4y = (y + 2)^2 - 4, \qquad z^2 - 6z = (z - 3)^2 - 9 .
    \]

    Substitute:

    \[
    \begin{gathered}
    \left(x - \frac12\right)^2 - \frac14 + (y + 2)^2 - 4 + (z - 3)^2 - 9 + 11 \le 0 \\
    \left(x - \frac12\right)^2 + (y + 2)^2 + (z - 3)^2 \le \frac14 + 4 + 9 - 11 = \frac94 = \left(\frac32\right)^2 .
    \end{gathered}
    \]

    The points whose distance from \(\left(\frac12, -2, 3\right)\) is at most \(\frac32\):

    \[
    \boxed{\text{Closed ball (sphere and its inside) with center } \left(\tfrac12, -2, 3\right) \text{ and radius } \tfrac32}
    \]

### Exercise 24

**Task.** Describe the set \(x^2 + y^2 - 10y + z^2 - 6z = -34\).

??? success "Solution"
    Complete the squares in \(y\) and \(z\):

    \[
    y^2 - 10y = (y - 5)^2 - 25, \qquad z^2 - 6z = (z - 3)^2 - 9 .
    \]

    Substitute:

    \[
    \begin{gathered}
    x^2 + (y - 5)^2 - 25 + (z - 3)^2 - 9 = -34 \\
    x^2 + (y - 5)^2 + (z - 3)^2 = -34 + 25 + 9 = 0 .
    \end{gathered}
    \]

    A sum of three squares is \(0\) only when each square is \(0\): \(x = 0\), \(y = 5\), \(z = 3\).

    \[
    \boxed{\text{The single point } (0, 5, 3)}
    \]

### Exercise 25

**Task.** Describe the set \(x^2 - 6x + y^2 + z^2 - 20z + 9 > 0\).

??? success "Solution"
    Complete the squares in \(x\) and \(z\):

    \[
    x^2 - 6x = (x - 3)^2 - 9, \qquad z^2 - 20z = (z - 10)^2 - 100 .
    \]

    Substitute:

    \[
    \begin{gathered}
    (x - 3)^2 - 9 + y^2 + (z - 10)^2 - 100 + 9 > 0 \\
    (x - 3)^2 + y^2 + (z - 10)^2 > 100 = 10^2 .
    \end{gathered}
    \]

    \[
    \boxed{\text{All points outside the sphere with center } (3, 0, 10) \text{ and radius } 10}
    \]

### Exercise 26

**Task.** Forces \(\vb{F}_1 = -10\vb{i} + 20\vb{k}\), \(\vb{F}_2 = 40\vb{j} + 10\vb{k}\), \(\vb{F}_3 = -50\vb{i} + 20\vb{j}\) act on an object at the origin. Find the magnitude of the combined force and sketch its direction.

??? success "Solution"
    In components, \(\vb{F}_1 = \ang{-10, 0, 20}\), \(\vb{F}_2 = \ang{0, 40, 10}\), \(\vb{F}_3 = \ang{-50, 20, 0}\). The combined force is their sum:

    \[
    \vb{F} = \ang{-10 + 0 - 50, 0 + 40 + 20, 20 + 10 + 0} = \ang{-60, 60, 30} .
    \]

    Its magnitude:

    \[
    \norm{\vb{F}} = \sqrt{(-60)^2 + 60^2 + 30^2} = \sqrt{3600 + 3600 + 900} = \sqrt{8100} = 90 .
    \]

    The direction is \(\dfrac{\vb{F}}{\norm{\vb{F}}} = \ang{-\frac23, \frac23, \frac13}\): toward negative \(x\), positive \(y\) and positive \(z\), with equal amounts in \(x\) and \(y\) and half as much in \(z\).

    ![The three forces (gray) and the combined force F = <-60, 60, 30> (red) at the origin; the dashed lines show its components.](../figures/13-review-ex26.svg){ .figure }

    \[
    \boxed{\vb{F} = \ang{-60, 60, 30}, \quad \norm{\vb{F}} = 90}
    \]

### Exercise 27

**Task.** A probe falls vertically at \(60\) m/s when it meets a horizontal crosswind blowing north at \(4\) m/s and an updraft of \(10\) m/s. Find the magnitude and direction of its velocity relative to the ground.

??? success "Solution"
    Use \(x\) east, \(y\) north, \(z\) up. Then

    \[
    \text{fall } \ang{0, 0, -60}, \qquad \text{crosswind } \ang{0, 4, 0}, \qquad \text{updraft } \ang{0, 0, 10} .
    \]

    The ground velocity is the sum:

    \[
    \vb{v} = \ang{0, 0 + 4 + 0, -60 + 0 + 10} = \ang{0, 4, -50} .
    \]

    Its magnitude:

    \[
    \norm{\vb{v}} = \sqrt{0 + 4^2 + (-50)^2} = \sqrt{16 + 2500} = \sqrt{2516} = 2\sqrt{629} \approx 50.16 \text{ m/s} .
    \]

    Direction: the unit vector is \(\dfrac{\ang{0, 4, -50}}{\sqrt{2516}} \approx \ang{0, 0.080, -0.997}\): mostly straight down, tilted toward the north. The angle with the downward vertical is \(\arctan\dfrac{4}{50} \approx 4.6^\circ\).

    \[
    \boxed{\vb{v} = \ang{0, 4, -50} \text{ m/s}, \quad \norm{\vb{v}} = \sqrt{2516} \approx 50.2 \text{ m/s}}
    \]

    (downward, about \(4.6^\circ\) from the vertical toward the north).

### Exercise 28

**Task.** A plane flies north at \(250\) mi/hr in calm air, then meets a horizontal crosswind blowing northeast at \(40\) mi/hr and a \(25\) mi/hr downdraft. Find its velocity and speed.

??? success "Solution"
    Use \(x\) east, \(y\) north, \(z\) up. Northeast is the direction angle \(45^\circ\), so

    \[
    \begin{gathered}
    \text{plane } \ang{0, 250, 0}, \qquad \text{downdraft } \ang{0, 0, -25}, \\
    \text{crosswind } 40\ang{\cos 45^\circ, \sin 45^\circ, 0} = 40\ang{\frac{\sqrt2}{2}, \frac{\sqrt2}{2}, 0} = \ang{20\sqrt2, 20\sqrt2, 0} .
    \end{gathered}
    \]

    The resulting velocity is the sum:

    \[
    \vb{v} = \ang{20\sqrt2, 250 + 20\sqrt2, -25} \approx \ang{28.28, 278.28, -25} .
    \]

    Speed: first \((250 + 20\sqrt2)^2 = 62500 + 10000\sqrt2 + 800 = 63300 + 10000\sqrt2\), so

    \[
    \begin{aligned}
    \norm{\vb{v}} &= \sqrt{(20\sqrt2)^2 + 63300 + 10000\sqrt2 + (-25)^2} = \sqrt{800 + 63300 + 625 + 10000\sqrt2} \\
    &= \sqrt{64725 + 10000\sqrt2} \approx 280.8 .
    \end{aligned}
    \]

    \[
    \boxed{\vb{v} = \ang{20\sqrt2, 250 + 20\sqrt2, -25} \approx \ang{28.3, 278.3, -25} \text{ mi/hr}, \quad \text{speed} \approx 280.8 \text{ mi/hr}}
    \]

### Exercise 29

**Task.** Jack pulls east on a camel with a force of \(40\) lb and Jill pulls north with \(30\) lb (both horizontal). Find the magnitude and direction of the net force on the camel.

??? success "Solution"
    With \(x\) east and \(y\) north, Jack's force is \(\ang{40, 0}\) and Jill's is \(\ang{0, 30}\). The net force is the sum:

    \[
    \vb{F} = \ang{40, 0} + \ang{0, 30} = \ang{40, 30} .
    \]

    Magnitude:

    \[
    \norm{\vb{F}} = \sqrt{40^2 + 30^2} = \sqrt{1600 + 900} = \sqrt{2500} = 50 \text{ lb} .
    \]

    Direction: the angle \(\theta\) with east satisfies \(\tan\theta = \dfrac{30}{40} = \dfrac34\), and \(\vb{F}\) is in the first quadrant, so \(\theta = \arctan\dfrac34 \approx 36.9^\circ\) north of east.

    ![Jack's pull (blue, east), Jill's pull (blue, north) and the net force (red), the diagonal of the rectangle they span.](../figures/13-review-ex29.svg){ .figure }

    \[
    \boxed{\norm{\vb{F}} = 50 \text{ lb, at } \arctan\tfrac34 \approx 36.9^\circ \text{ north of east}}
    \]

### Exercise 30

**Task.** A canoe is paddled due west at \(4\) mi/hr relative to the water, in a current flowing northwest at \(2\) mi/hr. Find the speed and direction of the canoe relative to the shore.

??? success "Solution"
    With \(x\) east and \(y\) north, the paddling velocity is \(\ang{-4, 0}\). Northwest is the direction angle \(135^\circ\), so the current is

    \[
    2\ang{\cos 135^\circ, \sin 135^\circ} = 2\ang{-\frac{\sqrt2}{2}, \frac{\sqrt2}{2}} = \ang{-\sqrt2, \sqrt2} .
    \]

    Velocity relative to the shore:

    \[
    \vb{v} = \ang{-4 - \sqrt2, \sqrt2} \approx \ang{-5.414, 1.414} .
    \]

    Speed:

    \[
    \norm{\vb{v}} = \sqrt{(4 + \sqrt2)^2 + (\sqrt2)^2} = \sqrt{16 + 8\sqrt2 + 2 + 2} = \sqrt{20 + 8\sqrt2} \approx 5.60 \text{ mi/hr} .
    \]

    Direction: the canoe moves west and a little north. The angle \(\alpha\) north of west satisfies

    \[
    \tan\alpha = \frac{\sqrt2}{4 + \sqrt2} \approx 0.2612, \qquad \alpha \approx 14.6^\circ .
    \]

    ![Paddling velocity (blue, west), current (blue, northwest) and the canoe's velocity relative to the shore (red).](../figures/13-review-ex30.svg){ .figure }

    \[
    \boxed{\vb{v} = \ang{-4 - \sqrt2, \sqrt2}, \quad \text{speed } \sqrt{20 + 8\sqrt2} \approx 5.60 \text{ mi/hr}, \ \approx 14.6^\circ \text{ north of west}}
    \]

### Exercise 31

**Task.** Describe the set of points that satisfy both \(x^2 + z^2 = 1\) and \(y = 2\).

??? success "Solution"
    The equation \(x^2 + z^2 = 1\) does not contain \(y\), so by itself it is a cylinder parallel to the \(y\)-axis: in every plane \(y = \text{constant}\) its trace is the circle of radius \(1\) centered on the \(y\)-axis (box "Cylinders and traces"). Adding \(y = 2\) keeps only the trace in the plane \(y = 2\). So the set is

    \[
    \{(x, 2, z) : x^2 + z^2 = 1\},
    \]

    the circle of radius \(1\), centered at \((0, 2, 0)\), lying in the plane \(y = 2\) (parallel to the \(xz\)-plane).

    ![The circle x^2 + z^2 = 1 in the plane y = 2 (red), centered at (0, 2, 0); the plane is drawn light gray.](../figures/13-review-ex31.svg){ .figure }

    \[
    \boxed{\text{Circle of radius } 1 \text{ centered at } (0, 2, 0) \text{ in the plane } y = 2}
    \]

### Method for Exercises 32–33

For each pair: (a) \(\cos\theta = \dfrac{\vb{u} \cdot \vb{v}}{\norm{\vb{u}}\,\norm{\vb{v}}}\); (b) \(\operatorname{proj}_{\vb{v}}\vb{u} = \dfrac{\vb{u} \cdot \vb{v}}{\norm{\vb{v}}^2}\vb{v}\) and \(\operatorname{scal}_{\vb{v}}\vb{u} = \dfrac{\vb{u} \cdot \vb{v}}{\norm{\vb{v}}}\); (c) the same with the roles of \(\vb{u}\) and \(\vb{v}\) exchanged (box "Dot product, angle and projections"). The dot product is the same in all three parts.

### Exercise 32

**Task.** For \(\vb{u} = -3\vb{j} + 4\vb{k}\) and \(\vb{v} = -4\vb{i} + \vb{j} + 5\vb{k}\): (a) find the angle between them; (b) compute \(\operatorname{proj}_{\vb{v}}\vb{u}\) and \(\operatorname{scal}_{\vb{v}}\vb{u}\); (c) compute \(\operatorname{proj}_{\vb{u}}\vb{v}\) and \(\operatorname{scal}_{\vb{u}}\vb{v}\).

??? success "Solution"
    In components \(\vb{u} = \ang{0, -3, 4}\) and \(\vb{v} = \ang{-4, 1, 5}\). The pieces:

    \[
    \begin{gathered}
    \vb{u} \cdot \vb{v} = 0\cdot(-4) + (-3)\cdot 1 + 4\cdot 5 = 0 - 3 + 20 = 17, \\
    \norm{\vb{u}} = \sqrt{0 + 9 + 16} = 5, \qquad \norm{\vb{v}} = \sqrt{16 + 1 + 25} = \sqrt{42} .
    \end{gathered}
    \]

    **(a)**

    \[
    \cos\theta = \frac{17}{5\sqrt{42}} \approx 0.5246, \qquad \theta = \arccos\frac{17}{5\sqrt{42}} \approx 1.019 \text{ rad} \approx 58.4^\circ .
    \]

    \[
    \boxed{\theta = \arccos\frac{17}{5\sqrt{42}} \approx 58.4^\circ}
    \]

    **(b)** With \(\norm{\vb{v}}^2 = 42\):

    \[
    \begin{gathered}
    \operatorname{proj}_{\vb{v}}\vb{u} = \frac{17}{42}\ang{-4, 1, 5} = \ang{-\frac{68}{42}, \frac{17}{42}, \frac{85}{42}} = \ang{-\frac{34}{21}, \frac{17}{42}, \frac{85}{42}}, \\
    \operatorname{scal}_{\vb{v}}\vb{u} = \frac{17}{\sqrt{42}} \approx 2.62 .
    \end{gathered}
    \]

    \[
    \boxed{\operatorname{proj}_{\vb{v}}\vb{u} = \frac{17}{42}\ang{-4, 1, 5}, \quad \operatorname{scal}_{\vb{v}}\vb{u} = \frac{17}{\sqrt{42}} \approx 2.62}
    \]

    **(c)** With \(\norm{\vb{u}}^2 = 25\):

    \[
    \begin{gathered}
    \operatorname{proj}_{\vb{u}}\vb{v} = \frac{17}{25}\ang{0, -3, 4} = \ang{0, -\frac{51}{25}, \frac{68}{25}}, \\
    \operatorname{scal}_{\vb{u}}\vb{v} = \frac{17}{5} = 3.4 .
    \end{gathered}
    \]

    \[
    \boxed{\operatorname{proj}_{\vb{u}}\vb{v} = \ang{0, -\frac{51}{25}, \frac{68}{25}}, \quad \operatorname{scal}_{\vb{u}}\vb{v} = \frac{17}{5}}
    \]

### Exercise 33

**Task.** For \(\vb{u} = -\vb{i} + 2\vb{j} + 2\vb{k}\) and \(\vb{v} = 3\vb{i} + 6\vb{j} + 6\vb{k}\): (a) find the angle between them; (b) compute \(\operatorname{proj}_{\vb{v}}\vb{u}\) and \(\operatorname{scal}_{\vb{v}}\vb{u}\); (c) compute \(\operatorname{proj}_{\vb{u}}\vb{v}\) and \(\operatorname{scal}_{\vb{u}}\vb{v}\).

??? success "Solution"
    In components \(\vb{u} = \ang{-1, 2, 2}\) and \(\vb{v} = \ang{3, 6, 6}\). The pieces:

    \[
    \begin{gathered}
    \vb{u} \cdot \vb{v} = (-1)\cdot 3 + 2\cdot 6 + 2\cdot 6 = -3 + 12 + 12 = 21, \\
    \norm{\vb{u}} = \sqrt{1 + 4 + 4} = 3, \qquad \norm{\vb{v}} = \sqrt{9 + 36 + 36} = \sqrt{81} = 9 .
    \end{gathered}
    \]

    **(a)**

    \[
    \cos\theta = \frac{21}{3\cdot 9} = \frac{21}{27} = \frac{7}{9}, \qquad \theta = \arccos\frac79 \approx 0.680 \text{ rad} \approx 38.9^\circ .
    \]

    \[
    \boxed{\theta = \arccos\frac79 \approx 38.9^\circ}
    \]

    **(b)** With \(\norm{\vb{v}}^2 = 81\):

    \[
    \begin{gathered}
    \operatorname{proj}_{\vb{v}}\vb{u} = \frac{21}{81}\ang{3, 6, 6} = \frac{7}{27}\ang{3, 6, 6} = \ang{\frac{7}{9}, \frac{14}{9}, \frac{14}{9}}, \\
    \operatorname{scal}_{\vb{v}}\vb{u} = \frac{21}{9} = \frac{7}{3} .
    \end{gathered}
    \]

    \[
    \boxed{\operatorname{proj}_{\vb{v}}\vb{u} = \ang{\frac79, \frac{14}{9}, \frac{14}{9}}, \quad \operatorname{scal}_{\vb{v}}\vb{u} = \frac73}
    \]

    **(c)** With \(\norm{\vb{u}}^2 = 9\):

    \[
    \begin{gathered}
    \operatorname{proj}_{\vb{u}}\vb{v} = \frac{21}{9}\ang{-1, 2, 2} = \frac{7}{3}\ang{-1, 2, 2} = \ang{-\frac{7}{3}, \frac{14}{3}, \frac{14}{3}}, \\
    \operatorname{scal}_{\vb{u}}\vb{v} = \frac{21}{3} = 7 .
    \end{gathered}
    \]

    \[
    \boxed{\operatorname{proj}_{\vb{u}}\vb{v} = \ang{-\frac73, \frac{14}{3}, \frac{14}{3}}, \quad \operatorname{scal}_{\vb{u}}\vb{v} = 7}
    \]

### Exercise 34

**Task.** Find the volume of the parallelepiped determined by \(\vb{u} = \ang{2, 4, -5}\), \(\vb{v} = \ang{-6, 10, 2}\), \(\vb{w} = \ang{4, -8, 8}\).

??? success "Solution"
    Use \(V = \norm{\vb{u} \cdot (\vb{v} \times \vb{w})}\) (box "Volume of a parallelepiped"). First the cross product:

    \[
    \begin{aligned}
    \vb{v} \times \vb{w} &= \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ -6 & 10 & 2 \\ 4 & -8 & 8 \end{vmatrix} \\
    &= \begin{vmatrix} 10 & 2 \\ -8 & 8 \end{vmatrix}\vb{i} - \begin{vmatrix} -6 & 2 \\ 4 & 8 \end{vmatrix}\vb{j} + \begin{vmatrix} -6 & 10 \\ 4 & -8 \end{vmatrix}\vb{k} \\
    &= \bigl(10\cdot 8 - 2\cdot (-8)\bigr)\vb{i} - \bigl((-6)\cdot 8 - 2\cdot 4\bigr)\vb{j} + \bigl((-6)\cdot (-8) - 10\cdot 4\bigr)\vb{k} \\
    &= \bigl(80 - (-16)\bigr)\vb{i} - \bigl(-48 - 8\bigr)\vb{j} + \bigl(48 - 40\bigr)\vb{k} \\
    &= 96\vb{i} + 56\vb{j} + 8\vb{k} = \ang{96, 56, 8} .
    \end{aligned}
    \]

    Then the dot product with \(\vb{u}\):

    \[
    \vb{u} \cdot (\vb{v} \times \vb{w}) = 2\cdot 96 + 4\cdot 56 + (-5)\cdot 8 = 192 + 224 - 40 = 376 .
    \]

    \[
    \boxed{V = 376}
    \]

### Exercise 35

**Task.** A suitcase is pulled \(25\) ft along a horizontal sidewalk by a constant force of \(20\) lb at \(45^\circ\) above the horizontal. Find the work done.

??? success "Solution"
    The displacement is horizontal with \(\norm{\vb{d}} = 25\) ft, the force has \(\norm{\vb{F}} = 20\) lb, and the angle between them is \(\theta = 45^\circ\). By the work formula:

    \[
    W = \norm{\vb{F}}\,\norm{\vb{d}}\cos\theta = 20\cdot 25\cdot\cos 45^\circ = 500\cdot\frac{\sqrt2}{2} = 250\sqrt2 \approx 353.6 \text{ ft-lb} .
    \]

    \[
    \boxed{W = 250\sqrt2 \approx 353.6 \text{ ft-lb}}
    \]

### Exercise 36

**Task.** A constant force \(\vb{F} = \ang{2, 3, 4}\) (newtons) moves an object from \((0, 0, 0)\) to \((2, 1, 6)\) (meters). Find the work done.

??? success "Solution"
    The displacement is \(\vb{d} = \ang{2 - 0, 1 - 0, 6 - 0} = \ang{2, 1, 6}\). By the work formula:

    \[
    W = \vb{F} \cdot \vb{d} = 2\cdot 2 + 3\cdot 1 + 4\cdot 6 = 4 + 3 + 24 = 31 \text{ J} .
    \]

    \[
    \boxed{W = 31 \text{ J}}
    \]

### Setting for Exercises 37–38

A man weighing \(180\) lb stands on a hillside that makes an angle of \(30^\circ\) with the horizontal, so his weight is \(\vb{W} = \ang{0, -180}\) (\(x\) horizontal, \(y\) up). Draw the hill going down to the right. Then the unit vectors along and across the hill are

\[
\vb{d} = \ang{\cos 30^\circ, -\sin 30^\circ} = \ang{\frac{\sqrt3}{2}, -\frac12} \quad \text{(down the slope)}, \qquad \vb{n} = \ang{-\frac12, -\frac{\sqrt3}{2}} \quad \text{(into the hill)} .
\]

Check: \(\norm{\vb{d}} = \norm{\vb{n}} = \sqrt{\frac34 + \frac14} = 1\) and \(\vb{d} \cdot \vb{n} = -\frac{\sqrt3}{4} + \frac{\sqrt3}{4} = 0\).

![The hillside at 30 degrees, the weight W (black), its component down the slope (red) and its component into the hill (blue).](../figures/13-review-ex37.svg){ .figure }

### Exercise 37

**Task.** For the man in the setting above, find the component of his weight in the downward direction perpendicular to the hillside and in the downward direction parallel to the hillside.

??? success "Solution"
    Since \(\vb{d}\) and \(\vb{n}\) are unit vectors, the projections are \((\vb{W} \cdot \vb{n})\vb{n}\) and \((\vb{W} \cdot \vb{d})\vb{d}\) (box "Dot product, angle and projections" with \(\norm{\vb{v}} = 1\)).

    **Perpendicular to the hillside.**

    \[
    \begin{gathered}
    \vb{W} \cdot \vb{n} = 0\cdot\left(-\frac12\right) + (-180)\cdot\left(-\frac{\sqrt3}{2}\right) = 90\sqrt3 \approx 155.9, \\
    (\vb{W} \cdot \vb{n})\vb{n} = 90\sqrt3\ang{-\frac12, -\frac{\sqrt3}{2}} = \ang{-45\sqrt3, -135} .
    \end{gathered}
    \]

    **Parallel to the hillside.**

    \[
    \begin{gathered}
    \vb{W} \cdot \vb{d} = 0\cdot\frac{\sqrt3}{2} + (-180)\cdot\left(-\frac12\right) = 90, \\
    (\vb{W} \cdot \vb{d})\vb{d} = 90\ang{\frac{\sqrt3}{2}, -\frac12} = \ang{45\sqrt3, -45} .
    \end{gathered}
    \]

    Check: the two components add up to the weight, \(\ang{-45\sqrt3 + 45\sqrt3, -135 - 45} = \ang{0, -180}\).

    \[
    \boxed{\begin{gathered} \text{perpendicular: } \ang{-45\sqrt3, -135}, \text{ magnitude } 90\sqrt3 \approx 155.9 \text{ lb} \\ \text{parallel: } \ang{45\sqrt3, -45}, \text{ magnitude } 90 \text{ lb} \end{gathered}}
    \]

### Exercise 38

**Task.** How much work is done when the man in the setting above moves \(10\) ft up the hillside?

??? success "Solution"
    Moving up the hill is the direction \(-\vb{d}\), so the displacement is

    \[
    \vb{s} = 10\ang{-\frac{\sqrt3}{2}, \frac12} = \ang{-5\sqrt3, 5} .
    \]

    **Work done by gravity.** By the work formula,

    \[
    \vb{W} \cdot \vb{s} = 0\cdot(-5\sqrt3) + (-180)\cdot 5 = -900 \text{ ft-lb} .
    \]

    **Work done by the man.** To move up at a steady pace he must push against the component of gravity along the slope, so the work he does is the negative of the work done by gravity: \(900\) ft-lb. The same number comes from "weight times height gained": he rises \(10\sin 30^\circ = 5\) ft, and \(180\cdot 5 = 900\).

    \[
    \boxed{900 \text{ ft-lb of work against gravity (gravity does } -900 \text{ ft-lb)}}
    \]

### Exercise 39

**Task.** Find the area of the parallelogram with vertices \((1, 2, 3)\), \((1, 0, 6)\) and \((4, 2, 4)\).

??? success "Solution"
    Call the points \(P(1, 2, 3)\), \(Q(1, 0, 6)\), \(R(4, 2, 4)\). Only three vertices are given. Whichever point is the fourth vertex, the triangle \(PQR\) is half of the parallelogram (a diagonal splits a parallelogram into two equal triangles), so the area is \(2\cdot\frac12\norm{\overrightarrow{PQ} \times \overrightarrow{PR}} = \norm{\overrightarrow{PQ} \times \overrightarrow{PR}}\).

    \[
    \overrightarrow{PQ} = \ang{1 - 1, 0 - 2, 6 - 3} = \ang{0, -2, 3}, \qquad \overrightarrow{PR} = \ang{4 - 1, 2 - 2, 4 - 3} = \ang{3, 0, 1} .
    \]

    \[
    \begin{aligned}
    \overrightarrow{PQ} \times \overrightarrow{PR} &= \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ 0 & -2 & 3 \\ 3 & 0 & 1 \end{vmatrix} \\
    &= \begin{vmatrix} -2 & 3 \\ 0 & 1 \end{vmatrix}\vb{i} - \begin{vmatrix} 0 & 3 \\ 3 & 1 \end{vmatrix}\vb{j} + \begin{vmatrix} 0 & -2 \\ 3 & 0 \end{vmatrix}\vb{k} \\
    &= \bigl((-2)\cdot 1 - 3\cdot 0\bigr)\vb{i} - \bigl(0\cdot 1 - 3\cdot 3\bigr)\vb{j} + \bigl(0\cdot 0 - (-2)\cdot 3\bigr)\vb{k} \\
    &= \bigl(-2 - 0\bigr)\vb{i} - \bigl(0 - 9\bigr)\vb{j} + \bigl(0 - (-6)\bigr)\vb{k} \\
    &= -2\vb{i} + 9\vb{j} + 6\vb{k} = \ang{-2, 9, 6} .
    \end{aligned}
    \]

    \[
    \text{Area} = \sqrt{(-2)^2 + 9^2 + 6^2} = \sqrt{4 + 81 + 36} = \sqrt{121} = 11 .
    \]

    \[
    \boxed{\text{Area} = 11}
    \]

### Exercise 40

**Task.** Find the area of the triangle with vertices \((1, 0, 3)\), \((5, 0, -1)\) and \((0, 2, -2)\).

??? success "Solution"
    Call the points \(P(1, 0, 3)\), \(Q(5, 0, -1)\), \(R(0, 2, -2)\). The area is \(\frac12\norm{\overrightarrow{PQ} \times \overrightarrow{PR}}\).

    \[
    \overrightarrow{PQ} = \ang{5 - 1, 0 - 0, -1 - 3} = \ang{4, 0, -4}, \qquad \overrightarrow{PR} = \ang{0 - 1, 2 - 0, -2 - 3} = \ang{-1, 2, -5} .
    \]

    \[
    \begin{aligned}
    \overrightarrow{PQ} \times \overrightarrow{PR} &= \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ 4 & 0 & -4 \\ -1 & 2 & -5 \end{vmatrix} \\
    &= \begin{vmatrix} 0 & -4 \\ 2 & -5 \end{vmatrix}\vb{i} - \begin{vmatrix} 4 & -4 \\ -1 & -5 \end{vmatrix}\vb{j} + \begin{vmatrix} 4 & 0 \\ -1 & 2 \end{vmatrix}\vb{k} \\
    &= \bigl(0\cdot (-5) - (-4)\cdot 2\bigr)\vb{i} - \bigl(4\cdot (-5) - (-4)\cdot (-1)\bigr)\vb{j} + \bigl(4\cdot 2 - 0\cdot (-1)\bigr)\vb{k} \\
    &= \bigl(0 - (-8)\bigr)\vb{i} - \bigl(-20 - 4\bigr)\vb{j} + \bigl(8 - 0\bigr)\vb{k} \\
    &= 8\vb{i} + 24\vb{j} + 8\vb{k} = \ang{8, 24, 8} .
    \end{aligned}
    \]

    \[
    \begin{gathered}
    \norm{\ang{8, 24, 8}} = \sqrt{64 + 576 + 64} = \sqrt{704} = \sqrt{64\cdot 11} = 8\sqrt{11}, \\
    \text{Area} = \frac12\cdot 8\sqrt{11} = 4\sqrt{11} \approx 13.27 .
    \end{gathered}
    \]

    \[
    \boxed{\text{Area} = 4\sqrt{11} \approx 13.27}
    \]

### Exercise 41

**Task.** Find unit vectors normal to both \(\ang{2, -6, 9}\) and \(\ang{-1, 0, 6}\).

??? success "Solution"
    The cross product is orthogonal to both vectors. Call them \(\vb{a} = \ang{2, -6, 9}\), \(\vb{b} = \ang{-1, 0, 6}\):

    \[
    \begin{aligned}
    \vb{a} \times \vb{b} &= \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ 2 & -6 & 9 \\ -1 & 0 & 6 \end{vmatrix} \\
    &= \begin{vmatrix} -6 & 9 \\ 0 & 6 \end{vmatrix}\vb{i} - \begin{vmatrix} 2 & 9 \\ -1 & 6 \end{vmatrix}\vb{j} + \begin{vmatrix} 2 & -6 \\ -1 & 0 \end{vmatrix}\vb{k} \\
    &= \bigl((-6)\cdot 6 - 9\cdot 0\bigr)\vb{i} - \bigl(2\cdot 6 - 9\cdot (-1)\bigr)\vb{j} + \bigl(2\cdot 0 - (-6)\cdot (-1)\bigr)\vb{k} \\
    &= \bigl(-36 - 0\bigr)\vb{i} - \bigl(12 - (-9)\bigr)\vb{j} + \bigl(0 - 6\bigr)\vb{k} \\
    &= -36\vb{i} - 21\vb{j} - 6\vb{k} = \ang{-36, -21, -6} .
    \end{aligned}
    \]

    This equals \(-3\ang{12, 7, 2}\), so \(\ang{12, 7, 2}\) is also normal to both. Check: \(\ang{12, 7, 2} \cdot \vb{a} = 24 - 42 + 18 = 0\) and \(\ang{12, 7, 2} \cdot \vb{b} = -12 + 0 + 12 = 0\). Its length is \(\sqrt{144 + 49 + 4} = \sqrt{197}\). Every vector normal to both \(\vb{a}\) and \(\vb{b}\) is a multiple of this one, so there are exactly two unit normals:

    \[
    \boxed{\pm\frac{1}{\sqrt{197}}\ang{12, 7, 2}}
    \]

### Exercise 42

**Task.** Find the angle between \(\ang{2, 0, -2}\) and \(\ang{2, 2, 0}\) using (a) the dot product and (b) the cross product.

??? success "Solution"
    Call the vectors \(\vb{a} = \ang{2, 0, -2}\) and \(\vb{b} = \ang{2, 2, 0}\). Their lengths are \(\norm{\vb{a}} = \sqrt{4 + 0 + 4} = 2\sqrt2\) and \(\norm{\vb{b}} = \sqrt{4 + 4 + 0} = 2\sqrt2\), so \(\norm{\vb{a}}\,\norm{\vb{b}} = 8\).

    **(a)** \(\vb{a} \cdot \vb{b} = 2\cdot 2 + 0\cdot 2 + (-2)\cdot 0 = 4\), so

    \[
    \cos\theta = \frac{4}{8} = \frac12, \qquad \theta = \frac{\pi}{3} \quad (0 \le \theta \le \pi) .
    \]

    **(b)** The cross product:

    \[
    \begin{aligned}
    \vb{a} \times \vb{b} &= \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ 2 & 0 & -2 \\ 2 & 2 & 0 \end{vmatrix} \\
    &= \begin{vmatrix} 0 & -2 \\ 2 & 0 \end{vmatrix}\vb{i} - \begin{vmatrix} 2 & -2 \\ 2 & 0 \end{vmatrix}\vb{j} + \begin{vmatrix} 2 & 0 \\ 2 & 2 \end{vmatrix}\vb{k} \\
    &= \bigl(0\cdot 0 - (-2)\cdot 2\bigr)\vb{i} - \bigl(2\cdot 0 - (-2)\cdot 2\bigr)\vb{j} + \bigl(2\cdot 2 - 0\cdot 2\bigr)\vb{k} \\
    &= \bigl(0 - (-4)\bigr)\vb{i} - \bigl(0 - (-4)\bigr)\vb{j} + \bigl(4 - 0\bigr)\vb{k} \\
    &= 4\vb{i} - 4\vb{j} + 4\vb{k} = \ang{4, -4, 4} .
    \end{aligned}
    \]

    \[
    \norm{\vb{a} \times \vb{b}} = \sqrt{16 + 16 + 16} = 4\sqrt3, \qquad \sin\theta = \frac{\norm{\vb{a} \times \vb{b}}}{\norm{\vb{a}}\,\norm{\vb{b}}} = \frac{4\sqrt3}{8} = \frac{\sqrt3}{2} .
    \]

    On \([0, \pi]\) this gives \(\theta = \frac{\pi}{3}\) or \(\theta = \frac{2\pi}{3}\). The sine alone cannot tell an acute angle from an obtuse one; the sign of the dot product decides it. Here \(\vb{a} \cdot \vb{b} = 4 > 0\), so the angle is acute, and \(\theta = \frac{\pi}{3}\), in agreement with (a).

    \[
    \boxed{\theta = \frac{\pi}{3} = 60^\circ}
    \]

### Exercise 43

**Task.** For \(\vb{r} = \overrightarrow{OP} = 3\vb{i} + 2\vb{j} + \vb{k}\) and a force \(\vb{F} = \ang{10, 10, 0}\) applied at \(P\), find the torque about \(O\).

??? success "Solution"
    The torque is \(\boldsymbol{\tau} = \vb{r} \times \vb{F}\) with \(\vb{r} = \ang{3, 2, 1}\) (box "Cross product"):

    \[
    \begin{aligned}
    \vb{r} \times \vb{F} &= \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ 3 & 2 & 1 \\ 10 & 10 & 0 \end{vmatrix} \\
    &= \begin{vmatrix} 2 & 1 \\ 10 & 0 \end{vmatrix}\vb{i} - \begin{vmatrix} 3 & 1 \\ 10 & 0 \end{vmatrix}\vb{j} + \begin{vmatrix} 3 & 2 \\ 10 & 10 \end{vmatrix}\vb{k} \\
    &= \bigl(2\cdot 0 - 1\cdot 10\bigr)\vb{i} - \bigl(3\cdot 0 - 1\cdot 10\bigr)\vb{j} + \bigl(3\cdot 10 - 2\cdot 10\bigr)\vb{k} \\
    &= \bigl(0 - 10\bigr)\vb{i} - \bigl(0 - 10\bigr)\vb{j} + \bigl(30 - 20\bigr)\vb{k} \\
    &= -10\vb{i} + 10\vb{j} + 10\vb{k} = \ang{-10, 10, 10} .
    \end{aligned}
    \]

    Its magnitude is \(\sqrt{100 + 100 + 100} = 10\sqrt3 \approx 17.3\) (in the units of \(\norm{\vb{r}}\) times the units of \(\norm{\vb{F}}\); none are given).

    \[
    \boxed{\boldsymbol{\tau} = \ang{-10, 10, 10}, \quad \norm{\boldsymbol{\tau}} = 10\sqrt3 \approx 17.3}
    \]

### Exercise 44

**Task.** A force of magnitude \(\norm{\vb{F}} = 50\) N is applied to a wrench at a point \(\norm{\vb{r}} = 0.25\) m from the center of the bolt, at an angle of \(60^\circ\) to the wrench. Find the magnitude of the torque.

??? success "Solution"
    The magnitude of a torque is \(\norm{\boldsymbol{\tau}} = \norm{\vb{r}}\,\norm{\vb{F}}\sin\theta\), where \(\theta\) is the angle between \(\vb{r}\) (along the wrench) and \(\vb{F}\). Here \(\theta = 60^\circ\):

    \[
    \norm{\boldsymbol{\tau}} = 0.25\cdot 50\cdot\sin 60^\circ = 12.5\cdot\frac{\sqrt3}{2} = \frac{25\sqrt3}{4} \approx 10.8 \text{ N-m} .
    \]

    ![The wrench as a segment r from the bolt (black dot) and the force F (red) at 60 degrees to it.](../figures/13-review-ex44.svg){ .figure }

    \[
    \boxed{\norm{\boldsymbol{\tau}} = \frac{25\sqrt3}{4} \approx 10.8 \text{ N-m}}
    \]

### Exercise 45

**Task.** A \(98\) N weight hangs straight down from the foot, \(0.4\) m from the knee; the lower leg makes an angle \(\theta\) with the vertical. Find the magnitude of the torque about the knee as a function of \(\theta\), its minimum and maximum values, and whether its direction changes as the leg is lifted.

??? success "Solution"
    **Setup.** Put the knee at the origin, \(x\) horizontal in the direction the foot moves, \(y\) up, \(z\) out of the page. The leg starts hanging straight down (\(\theta = 0\)) and is lifted to horizontal (\(\theta = \frac{\pi}{2}\)), so \(0 \le \theta \le \frac{\pi}{2}\). The vector from the knee to the weight and the force are

    \[
    \vb{r} = 0.4\ang{\sin\theta, -\cos\theta, 0}, \qquad \vb{F} = \ang{0, -98, 0} .
    \]

    **Magnitude.** The force points straight down and \(\vb{r}\) makes the angle \(\theta\) with the downward vertical, so the angle between \(\vb{r}\) and \(\vb{F}\) is \(\theta\) and

    \[
    \norm{\boldsymbol{\tau}} = \norm{\vb{r}}\,\norm{\vb{F}}\sin\theta = 0.4\cdot 98\sin\theta = 39.2\sin\theta \text{ N-m} .
    \]

    **Minimum and maximum.** On \(0 \le \theta \le \frac{\pi}{2}\), \(\sin\theta\) increases from \(0\) to \(1\). So the smallest torque is \(0\) at \(\theta = 0\) (leg hanging) and the largest is \(39.2\) N-m at \(\theta = \frac{\pi}{2}\) (leg horizontal).

    **Direction.** The cross product, with only the \(\vb{k}\) component nonzero because both vectors lie in the \(xy\)-plane:

    \[
    \boldsymbol{\tau} = \vb{r} \times \vb{F} = \bigl(0.4\sin\theta\cdot(-98) - (-0.4\cos\theta)\cdot 0\bigr)\vb{k} = -39.2\sin\theta\,\vb{k} .
    \]

    For \(0 < \theta \le \frac{\pi}{2}\) the coefficient \(-39.2\sin\theta\) is negative, so the torque always points in the \(-\vb{k}\) direction (into the page: the weight tries to turn the leg back down). Only its length changes.

    ![The lower leg r (black) at angle theta from the vertical (dashed), the weight F (red) pointing down at the foot.](../figures/13-review-ex45.svg){ .figure }

    \[
    \boxed{\norm{\boldsymbol{\tau}} = 39.2\sin\theta \text{ N-m}; \ \min 0 \ (\theta = 0), \ \max 39.2 \text{ N-m } (\theta = \tfrac{\pi}{2}); \text{ direction does not change}}
    \]

### Method for Exercises 46–50

Each line is written \(\vb{r}(t) = \ang{x_0, y_0, z_0} + t\ang{a, b, c}\) (box "Lines in space"): find one point and one direction. When the direction comes from a cross product, a simpler multiple is used where possible, and the answer is checked by substituting the given points or by dot products.

### Exercise 46

**Task.** Find an equation of the line through \((2, 6, -1)\) and \((-6, 4, 0)\).

??? success "Solution"
    Direction from the first point to the second:

    \[
    \vb{v} = \ang{-6 - 2, 4 - 6, 0 - (-1)} = \ang{-8, -2, 1} .
    \]

    With the point \((2, 6, -1)\):

    \[
    \vb{r}(t) = \ang{2, 6, -1} + t\ang{-8, -2, 1} = \ang{2 - 8t, 6 - 2t, -1 + t}, \quad -\infty < t < \infty .
    \]

    Check: \(t = 0\) gives \((2, 6, -1)\) and \(t = 1\) gives \((2 - 8, 6 - 2, -1 + 1) = (-6, 4, 0)\).

    \[
    \boxed{\vb{r}(t) = \ang{2 - 8t, 6 - 2t, -1 + t}, \quad -\infty < t < \infty}
    \]

### Exercise 47

**Task.** Find an equation of the line segment from \((0, -3, 9)\) to \((2, -8, 1)\).

??? success "Solution"
    Direction from the first point to the second:

    \[
    \vb{v} = \ang{2 - 0, -8 - (-3), 1 - 9} = \ang{2, -5, -8} .
    \]

    The segment uses \(0 \le t \le 1\):

    \[
    \vb{r}(t) = \ang{0, -3, 9} + t\ang{2, -5, -8} = \ang{2t, -3 - 5t, 9 - 8t}, \quad 0 \le t \le 1 .
    \]

    Check: \(t = 0\) gives \((0, -3, 9)\) and \(t = 1\) gives \((2, -8, 1)\).

    \[
    \boxed{\vb{r}(t) = \ang{2t, -3 - 5t, 9 - 8t}, \quad 0 \le t \le 1}
    \]

### Exercise 48

**Task.** Find an equation of the line through \((0, 1, 1)\) parallel to \(\vb{R} = \ang{1 + 2t, 3 - 5t, 7 + 6t}\).

??? success "Solution"
    Parallel lines have the same direction. The coefficients of \(t\) in \(\vb{R}\) give \(\vb{v} = \ang{2, -5, 6}\). With the point \((0, 1, 1)\):

    \[
    \vb{r}(t) = \ang{0, 1, 1} + t\ang{2, -5, 6} = \ang{2t, 1 - 5t, 1 + 6t}, \quad -\infty < t < \infty .
    \]

    (It is a different line from \(\vb{R}\): \(\vb{R}\) passes through \((0, 1, 1)\) only if \(1 + 2t = 0\), so \(t = -\frac12\), but then the second component is \(3 + \frac52 \neq 1\).)

    \[
    \boxed{\vb{r}(t) = \ang{2t, 1 - 5t, 1 + 6t}, \quad -\infty < t < \infty}
    \]

### Exercise 49

**Task.** Find an equation of the line through \((0, 1, 1)\) orthogonal to both \(\ang{0, -1, 3}\) and \(\ang{2, -1, 2}\).

??? success "Solution"
    A direction orthogonal to \(\vb{a} = \ang{0, -1, 3}\) and \(\vb{b} = \ang{2, -1, 2}\) is their cross product:

    \[
    \begin{aligned}
    \vb{a} \times \vb{b} &= \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ 0 & -1 & 3 \\ 2 & -1 & 2 \end{vmatrix} \\
    &= \begin{vmatrix} -1 & 3 \\ -1 & 2 \end{vmatrix}\vb{i} - \begin{vmatrix} 0 & 3 \\ 2 & 2 \end{vmatrix}\vb{j} + \begin{vmatrix} 0 & -1 \\ 2 & -1 \end{vmatrix}\vb{k} \\
    &= \bigl((-1)\cdot 2 - 3\cdot (-1)\bigr)\vb{i} - \bigl(0\cdot 2 - 3\cdot 2\bigr)\vb{j} + \bigl(0\cdot (-1) - (-1)\cdot 2\bigr)\vb{k} \\
    &= \bigl(-2 - (-3)\bigr)\vb{i} - \bigl(0 - 6\bigr)\vb{j} + \bigl(0 - (-2)\bigr)\vb{k} \\
    &= \vb{i} + 6\vb{j} + 2\vb{k} = \ang{1, 6, 2} .
    \end{aligned}
    \]

    Check: \(\ang{1, 6, 2} \cdot \vb{a} = 0 - 6 + 6 = 0\) and \(\ang{1, 6, 2} \cdot \vb{b} = 2 - 6 + 4 = 0\). With the point \((0, 1, 1)\):

    \[
    \boxed{\vb{r}(t) = \ang{0, 1, 1} + t\ang{1, 6, 2} = \ang{t, 1 + 6t, 1 + 2t}, \quad -\infty < t < \infty}
    \]

### Exercise 50

**Task.** Find an equation of the line through \((0, 1, 4)\) orthogonal to the vector \(\ang{-2, 1, 7}\) and to the \(y\)-axis.

??? success "Solution"
    The \(y\)-axis has direction \(\vb{j} = \ang{0, 1, 0}\). A direction orthogonal to \(\vb{a} = \ang{-2, 1, 7}\) and \(\vb{j}\):

    \[
    \begin{aligned}
    \vb{a} \times \vb{j} &= \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ -2 & 1 & 7 \\ 0 & 1 & 0 \end{vmatrix} \\
    &= \begin{vmatrix} 1 & 7 \\ 1 & 0 \end{vmatrix}\vb{i} - \begin{vmatrix} -2 & 7 \\ 0 & 0 \end{vmatrix}\vb{j} + \begin{vmatrix} -2 & 1 \\ 0 & 1 \end{vmatrix}\vb{k} \\
    &= \bigl(1\cdot 0 - 7\cdot 1\bigr)\vb{i} - \bigl((-2)\cdot 0 - 7\cdot 0\bigr)\vb{j} + \bigl((-2)\cdot 1 - 1\cdot 0\bigr)\vb{k} \\
    &= \bigl(0 - 7\bigr)\vb{i} - \bigl(0 - 0\bigr)\vb{j} + \bigl(-2 - 0\bigr)\vb{k} \\
    &= -7\vb{i} - 2\vb{k} = \ang{-7, 0, -2} .
    \end{aligned}
    \]

    Use the simpler multiple \(-1\cdot\ang{-7, 0, -2} = \ang{7, 0, 2}\). Check: \(\ang{7, 0, 2} \cdot \vb{a} = -14 + 0 + 14 = 0\) and \(\ang{7, 0, 2} \cdot \vb{j} = 0\). With the point \((0, 1, 4)\):

    \[
    \boxed{\vb{r}(t) = \ang{0, 1, 4} + t\ang{7, 0, 2} = \ang{7t, 1, 4 + 2t}, \quad -\infty < t < \infty}
    \]

### Exercise 51

**Task.** For the plane through \((0, 0, 3)\), \((1, 0, -6)\) and \((1, 2, 3)\): (a) find an equation; (b) find its intercepts with the coordinate axes; (c) sketch it.

??? success "Solution"
    **(a)** Call the points \(P(0, 0, 3)\), \(Q(1, 0, -6)\), \(R(1, 2, 3)\). A normal vector is \(\overrightarrow{PQ} \times \overrightarrow{PR}\) (box "Planes"):

    \[
    \overrightarrow{PQ} = \ang{1, 0, -9}, \qquad \overrightarrow{PR} = \ang{1, 2, 0} .
    \]

    \[
    \begin{aligned}
    \overrightarrow{PQ} \times \overrightarrow{PR} &= \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ 1 & 0 & -9 \\ 1 & 2 & 0 \end{vmatrix} \\
    &= \begin{vmatrix} 0 & -9 \\ 2 & 0 \end{vmatrix}\vb{i} - \begin{vmatrix} 1 & -9 \\ 1 & 0 \end{vmatrix}\vb{j} + \begin{vmatrix} 1 & 0 \\ 1 & 2 \end{vmatrix}\vb{k} \\
    &= \bigl(0\cdot 0 - (-9)\cdot 2\bigr)\vb{i} - \bigl(1\cdot 0 - (-9)\cdot 1\bigr)\vb{j} + \bigl(1\cdot 2 - 0\cdot 1\bigr)\vb{k} \\
    &= \bigl(0 - (-18)\bigr)\vb{i} - \bigl(0 - (-9)\bigr)\vb{j} + \bigl(2 - 0\bigr)\vb{k} \\
    &= 18\vb{i} - 9\vb{j} + 2\vb{k} = \ang{18, -9, 2} .
    \end{aligned}
    \]

    With \(\vb{n} = \ang{18, -9, 2}\) and the point \(P(0, 0, 3)\):

    \[
    \begin{gathered}
    18(x - 0) - 9(y - 0) + 2(z - 3) = 0 \\
    18x - 9y + 2z - 6 = 0 \\
    18x - 9y + 2z = 6
    \end{gathered}
    \]

    Check all three points:

    \[
    \begin{gathered}
    P: \ 0 - 0 + 2\cdot 3 = 6, \qquad Q: \ 18 - 0 + 2\cdot(-6) = 6, \qquad R: \ 18 - 18 + 2\cdot 3 = 6 .
    \end{gathered}
    \]

    \[
    \boxed{18x - 9y + 2z = 6}
    \]

    **(b)** Set the other two variables equal to \(0\):

    \[
    \begin{gathered}
    x\text{-intercept } (y = z = 0): \ 18x = 6, \ x = \tfrac13; \\
    y\text{-intercept } (x = z = 0): \ -9y = 6, \ y = -\tfrac23; \\
    z\text{-intercept } (x = y = 0): \ 2z = 6, \ z = 3 .
    \end{gathered}
    \]

    \[
    \boxed{\left(\tfrac13, 0, 0\right), \quad \left(0, -\tfrac23, 0\right), \quad (0, 0, 3)}
    \]

    **(c)** The triangle with the three intercepts as corners is the part of the plane cut off by the coordinate planes; it shows how the plane is tilted.

    ![The plane 18x - 9y + 2z = 6 shown by the triangle joining its intercepts (1/3, 0, 0), (0, -2/3, 0), (0, 0, 3) (the axes are drawn to different scales).](../figures/13-review-ex51.svg){ .figure }

### Method for Exercises 52–53

Two planes with normals \(\vb{n}_Q\), \(\vb{n}_R\) that are not parallel meet in a line with direction \(\vb{n}_Q \times \vb{n}_R\). A point on the line comes from setting one variable equal to \(0\) and solving the two plane equations for the other two. The answer is checked by substituting the line into both planes.

### Exercise 52

**Task.** Find the line of intersection of the planes \(Q: 2x + y - z = 0\) and \(R: -x + y + z = 1\).

??? success "Solution"
    The normals are \(\vb{n}_Q = \ang{2, 1, -1}\) and \(\vb{n}_R = \ang{-1, 1, 1}\); they are not multiples of each other (the first components would need the factor \(-2\), the second ones the factor \(1\)). Direction:

    \[
    \begin{aligned}
    \vb{n}_Q \times \vb{n}_R &= \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ 2 & 1 & -1 \\ -1 & 1 & 1 \end{vmatrix} \\
    &= \begin{vmatrix} 1 & -1 \\ 1 & 1 \end{vmatrix}\vb{i} - \begin{vmatrix} 2 & -1 \\ -1 & 1 \end{vmatrix}\vb{j} + \begin{vmatrix} 2 & 1 \\ -1 & 1 \end{vmatrix}\vb{k} \\
    &= \bigl(1\cdot 1 - (-1)\cdot 1\bigr)\vb{i} - \bigl(2\cdot 1 - (-1)\cdot (-1)\bigr)\vb{j} + \bigl(2\cdot 1 - 1\cdot (-1)\bigr)\vb{k} \\
    &= \bigl(1 - (-1)\bigr)\vb{i} - \bigl(2 - 1\bigr)\vb{j} + \bigl(2 - (-1)\bigr)\vb{k} \\
    &= 2\vb{i} - \vb{j} + 3\vb{k} = \ang{2, -1, 3} .
    \end{aligned}
    \]

    **A point.** Set \(x = 0\): the planes become \(y - z = 0\) and \(y + z = 1\). Adding gives \(2y = 1\), so \(y = \frac12\), and then \(z = y = \frac12\). The point is \(\left(0, \frac12, \frac12\right)\).

    \[
    \vb{r}(t) = \ang{0, \frac12, \frac12} + t\ang{2, -1, 3} = \ang{2t, \frac12 - t, \frac12 + 3t} .
    \]

    Check in both planes (the \(t\)-terms cancel):

    \[
    \begin{gathered}
    Q: \quad 2(2t) + \left(\tfrac12 - t\right) - \left(\tfrac12 + 3t\right) = 4t - t - 3t + \tfrac12 - \tfrac12 = 0, \\
    R: \quad -2t + \left(\tfrac12 - t\right) + \left(\tfrac12 + 3t\right) = -2t - t + 3t + 1 = 1 .
    \end{gathered}
    \]

    \[
    \boxed{\vb{r}(t) = \ang{2t, \tfrac12 - t, \tfrac12 + 3t}, \quad -\infty < t < \infty}
    \]

### Exercise 53

**Task.** Find the line of intersection of the planes \(Q: -3x + y + 2z = 0\) and \(R: 3x + 3y + 4z - 12 = 0\).

??? success "Solution"
    The normals are \(\vb{n}_Q = \ang{-3, 1, 2}\) and \(\vb{n}_R = \ang{3, 3, 4}\); they are not multiples of each other. Direction:

    \[
    \begin{aligned}
    \vb{n}_Q \times \vb{n}_R &= \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ -3 & 1 & 2 \\ 3 & 3 & 4 \end{vmatrix} \\
    &= \begin{vmatrix} 1 & 2 \\ 3 & 4 \end{vmatrix}\vb{i} - \begin{vmatrix} -3 & 2 \\ 3 & 4 \end{vmatrix}\vb{j} + \begin{vmatrix} -3 & 1 \\ 3 & 3 \end{vmatrix}\vb{k} \\
    &= \bigl(1\cdot 4 - 2\cdot 3\bigr)\vb{i} - \bigl((-3)\cdot 4 - 2\cdot 3\bigr)\vb{j} + \bigl((-3)\cdot 3 - 1\cdot 3\bigr)\vb{k} \\
    &= \bigl(4 - 6\bigr)\vb{i} - \bigl(-12 - 6\bigr)\vb{j} + \bigl(-9 - 3\bigr)\vb{k} \\
    &= -2\vb{i} + 18\vb{j} - 12\vb{k} = \ang{-2, 18, -12} .
    \end{aligned}
    \]

    Since \(\ang{-2, 18, -12} = -2\ang{1, -9, 6}\), use \(\vb{v} = \ang{1, -9, 6}\).

    **A point.** Set \(x = 0\): \(y + 2z = 0\) and \(3y + 4z = 12\). From the first, \(y = -2z\); then \(-6z + 4z = 12\), so \(z = -6\) and \(y = 12\). The point is \((0, 12, -6)\).

    \[
    \vb{r}(t) = \ang{0, 12, -6} + t\ang{1, -9, 6} = \ang{t, 12 - 9t, -6 + 6t} .
    \]

    Check in both planes:

    \[
    \begin{gathered}
    Q: \quad -3t + (12 - 9t) + 2(-6 + 6t) = -3t - 9t + 12t + 12 - 12 = 0, \\
    R: \quad 3t + 3(12 - 9t) + 4(-6 + 6t) - 12 = 3t - 27t + 24t + 36 - 24 - 12 = 0 .
    \end{gathered}
    \]

    \[
    \boxed{\vb{r}(t) = \ang{t, 12 - 9t, -6 + 6t}, \quad -\infty < t < \infty}
    \]

### Exercise 54

**Task.** Find the plane through \((5, 0, 2)\) parallel to the plane \(2x + y - z = 0\).

??? success "Solution"
    Parallel planes have parallel normals, so use \(\vb{n} = \ang{2, 1, -1}\) with the point \((5, 0, 2)\):

    \[
    \begin{gathered}
    2(x - 5) + (y - 0) - (z - 2) = 0 \\
    2x - 10 + y - z + 2 = 0 \\
    2x + y - z = 8
    \end{gathered}
    \]

    Check: \(2\cdot 5 + 0 - 2 = 8\).

    \[
    \boxed{2x + y - z = 8}
    \]

### Exercise 55

**Task.** Find the plane containing the lines \(x = 5 + t\), \(y = 3 - 2t\), \(z = 1\) and \(x = 4s\), \(y = 5s\), \(z = 3 - 2s\), if possible.

??? success "Solution"
    **Is it possible?** Two lines lie in a common plane exactly when they are parallel or they intersect. The directions are \(\vb{a} = \ang{1, -2, 0}\) and \(\vb{b} = \ang{4, 5, -2}\); they are not parallel (the third components would force the factor \(0\)). Look for a common point:

    \[
    5 + t = 4s, \qquad 3 - 2t = 5s, \qquad 1 = 3 - 2s .
    \]

    The third equation gives \(s = 1\); the first then gives \(t = 4 - 5 = -1\); the second must also hold: \(3 - 2(-1) = 5 = 5\cdot 1\). It does, so the lines meet at \((5 - 1, 3 + 2, 1) = (4, 5, 1)\), and a plane containing both exists.

    **Normal.** The plane contains both directions:

    \[
    \begin{aligned}
    \vb{a} \times \vb{b} &= \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ 1 & -2 & 0 \\ 4 & 5 & -2 \end{vmatrix} \\
    &= \begin{vmatrix} -2 & 0 \\ 5 & -2 \end{vmatrix}\vb{i} - \begin{vmatrix} 1 & 0 \\ 4 & -2 \end{vmatrix}\vb{j} + \begin{vmatrix} 1 & -2 \\ 4 & 5 \end{vmatrix}\vb{k} \\
    &= \bigl((-2)\cdot (-2) - 0\cdot 5\bigr)\vb{i} - \bigl(1\cdot (-2) - 0\cdot 4\bigr)\vb{j} + \bigl(1\cdot 5 - (-2)\cdot 4\bigr)\vb{k} \\
    &= \bigl(4 - 0\bigr)\vb{i} - \bigl(-2 - 0\bigr)\vb{j} + \bigl(5 - (-8)\bigr)\vb{k} \\
    &= 4\vb{i} + 2\vb{j} + 13\vb{k} = \ang{4, 2, 13} .
    \end{aligned}
    \]

    **Plane** through \((4, 5, 1)\):

    \[
    \begin{gathered}
    4(x - 4) + 2(y - 5) + 13(z - 1) = 0 \\
    4x - 16 + 2y - 10 + 13z - 13 = 0 \\
    4x + 2y + 13z = 39
    \end{gathered}
    \]

    Check: the point \((5, 3, 1)\) of the first line gives \(20 + 6 + 13 = 39\); the point \((0, 0, 3)\) of the second gives \(39\); and \(\ang{4, 2, 13} \cdot \vb{a} = 4 - 4 + 0 = 0\), \(\ang{4, 2, 13} \cdot \vb{b} = 16 + 10 - 26 = 0\).

    \[
    \boxed{4x + 2y + 13z = 39}
    \]

### Exercise 56

**Task.** Find the plane through \((2, -3, 1)\) normal to the line \(\ang{x, y, z} = \ang{2 + t, 3t, 2 - 3t}\).

??? success "Solution"
    The direction of the line, \(\ang{1, 3, -3}\), is a normal vector of the plane. With the point \((2, -3, 1)\):

    \[
    \begin{gathered}
    (x - 2) + 3(y + 3) - 3(z - 1) = 0 \\
    x - 2 + 3y + 9 - 3z + 3 = 0 \\
    x + 3y - 3z = -10
    \end{gathered}
    \]

    Check: \(2 + 3(-3) - 3(1) = 2 - 9 - 3 = -10\).

    \[
    \boxed{x + 3y - 3z = -10}
    \]

### Exercise 57

**Task.** Find the plane through \((-2, 3, 1)\), \((1, 1, 0)\) and \((-1, 0, 1)\).

??? success "Solution"
    Call the points \(P(-2, 3, 1)\), \(Q(1, 1, 0)\), \(R(-1, 0, 1)\):

    \[
    \overrightarrow{PQ} = \ang{3, -2, -1}, \qquad \overrightarrow{PR} = \ang{1, -3, 0} .
    \]

    \[
    \begin{aligned}
    \overrightarrow{PQ} \times \overrightarrow{PR} &= \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ 3 & -2 & -1 \\ 1 & -3 & 0 \end{vmatrix} \\
    &= \begin{vmatrix} -2 & -1 \\ -3 & 0 \end{vmatrix}\vb{i} - \begin{vmatrix} 3 & -1 \\ 1 & 0 \end{vmatrix}\vb{j} + \begin{vmatrix} 3 & -2 \\ 1 & -3 \end{vmatrix}\vb{k} \\
    &= \bigl((-2)\cdot 0 - (-1)\cdot (-3)\bigr)\vb{i} - \bigl(3\cdot 0 - (-1)\cdot 1\bigr)\vb{j} + \bigl(3\cdot (-3) - (-2)\cdot 1\bigr)\vb{k} \\
    &= \bigl(0 - 3\bigr)\vb{i} - \bigl(0 - (-1)\bigr)\vb{j} + \bigl(-9 - (-2)\bigr)\vb{k} \\
    &= -3\vb{i} - \vb{j} - 7\vb{k} = \ang{-3, -1, -7} .
    \end{aligned}
    \]

    Use \(\vb{n} = \ang{3, 1, 7}\) (the negative). With the point \(Q(1, 1, 0)\):

    \[
    \begin{gathered}
    3(x - 1) + (y - 1) + 7(z - 0) = 0 \\
    3x - 3 + y - 1 + 7z = 0 \\
    3x + y + 7z = 4
    \end{gathered}
    \]

    Check all three points:

    \[
    P: \ -6 + 3 + 7 = 4, \qquad Q: \ 3 + 1 + 0 = 4, \qquad R: \ -3 + 0 + 7 = 4 .
    \]

    \[
    \boxed{3x + y + 7z = 4}
    \]

### Exercise 58

**Task.** Find the distance from the point \((1, 2, 3)\) to the line \(x = 2 + t\), \(y = 3\), \(z = 1 - 3t\).

??? success "Solution"
    The line passes through \(P(2, 3, 1)\) (\(t = 0\)) with direction \(\vb{v} = \ang{1, 0, -3}\). For \(Q(1, 2, 3)\):

    \[
    \overrightarrow{PQ} = \ang{1 - 2, 2 - 3, 3 - 1} = \ang{-1, -1, 2} .
    \]

    Use \(d = \dfrac{\norm{\vb{v} \times \overrightarrow{PQ}}}{\norm{\vb{v}}}\) (box "Distances"):

    \[
    \begin{aligned}
    \vb{v} \times \overrightarrow{PQ} &= \begin{vmatrix} \vb{i} & \vb{j} & \vb{k} \\ 1 & 0 & -3 \\ -1 & -1 & 2 \end{vmatrix} \\
    &= \begin{vmatrix} 0 & -3 \\ -1 & 2 \end{vmatrix}\vb{i} - \begin{vmatrix} 1 & -3 \\ -1 & 2 \end{vmatrix}\vb{j} + \begin{vmatrix} 1 & 0 \\ -1 & -1 \end{vmatrix}\vb{k} \\
    &= \bigl(0\cdot 2 - (-3)\cdot (-1)\bigr)\vb{i} - \bigl(1\cdot 2 - (-3)\cdot (-1)\bigr)\vb{j} + \bigl(1\cdot (-1) - 0\cdot (-1)\bigr)\vb{k} \\
    &= \bigl(0 - 3\bigr)\vb{i} - \bigl(2 - 3\bigr)\vb{j} + \bigl(-1 - 0\bigr)\vb{k} \\
    &= -3\vb{i} + \vb{j} - \vb{k} = \ang{-3, 1, -1} .
    \end{aligned}
    \]

    \[
    d = \frac{\sqrt{9 + 1 + 1}}{\sqrt{1 + 0 + 9}} = \frac{\sqrt{11}}{\sqrt{10}} = \sqrt{\frac{11}{10}} \approx 1.049 .
    \]

    \[
    \boxed{d = \sqrt{\tfrac{11}{10}} = \frac{\sqrt{110}}{10} \approx 1.05}
    \]

### Exercise 59

**Task.** Find the distance from the point \((2, 2, 2)\) to the plane \(x + 2y + 2z = 1\).

??? success "Solution"
    Here \(a = 1\), \(b = 2\), \(c = 2\), \(d = 1\) and \((x_0, y_0, z_0) = (2, 2, 2)\). By the formula in "Distances":

    \[
    \text{distance} = \frac{\norm{1\cdot 2 + 2\cdot 2 + 2\cdot 2 - 1}}{\sqrt{1 + 4 + 4}} = \frac{\norm{9}}{3} = 3 .
    \]

    \[
    \boxed{\text{distance} = 3}
    \]

### Method for Exercises 60–74

Each surface gets four parts: (a) the name of the surface from the box "Recognizing a quadric surface" (or "Cylinders and traces" when a variable is missing), with its axis; (b) the traces in the three coordinate planes, found by setting one variable equal to \(0\); (c) the intercepts, found by setting two variables equal to \(0\); (d) a sketch built from (b) and (c). In the sketches the surface is blue and intercepts are black dots. All the quadric surfaces here are centered at the origin.

### Exercise 60

**Task.** For \(z - \sqrt{x} = 0\): (a) identify and describe the surface; (b) find its \(xy\)-, \(xz\)- and \(yz\)-traces; (c) find its intercepts with the coordinate axes; (d) sketch it.

??? success "Solution"
    **(a) Identification.** The equation is \(z = \sqrt{x}\), so \(x \ge 0\) and \(z \ge 0\). The variable \(y\) does not appear, so the surface is a cylinder parallel to the \(y\)-axis. Squaring gives \(x = z^2\) with \(z \ge 0\): the surface is the half of the parabolic cylinder \(x = z^2\) that lies above the \(xy\)-plane (\(z \ge 0\)). Every plane \(y = c\) cuts it in the same half parabola \(z = \sqrt{x}\).

    **(b) Traces.**

    **xy-trace.** Put \(z = 0\): \(\sqrt{x} = 0\), so \(x = 0\), and \(y\) is free. The trace is the \(y\)-axis.

    **xz-trace.** Put \(y = 0\): \(z = \sqrt{x}\), the upper half of the parabola \(x = z^2\) in the \(xz\)-plane, starting at the origin and opening toward positive \(x\).

    **yz-trace.** Put \(x = 0\): \(z = \sqrt{0} = 0\), and \(y\) is free. The trace is again the \(y\)-axis.

    **(c) Intercepts.**

    **x-intercepts.** Put \(y = 0\), \(z = 0\): \(\sqrt{x} = 0\), so \(x = 0\). Only the origin.

    **y-intercepts.** Put \(x = 0\), \(z = 0\): \(0 - \sqrt{0} = 0\) holds for every \(y\). The whole \(y\)-axis lies on the surface.

    **z-intercepts.** Put \(x = 0\), \(y = 0\): \(z = 0\). Only the origin.

    **(d) Sketch.**

    ![Half of the parabolic cylinder x = z^2 with z at least 0 (that is, z = sqrt(x)), parallel to the y-axis; its xz-trace z = sqrt(x) is red (slightly turned view).](../figures/13-review-ex60.svg){ .figure }

    \[
    \boxed{\text{Half parabolic cylinder } z = \sqrt{x} \ (x = z^2,\ z \ge 0), \text{ parallel to the } y\text{-axis; contains the } y\text{-axis}}
    \]

### Exercise 61

**Task.** For \(3z = \frac{x^2}{12} - \frac{y^2}{48}\): (a) identify and describe the surface; (b) find its \(xy\)-, \(xz\)- and \(yz\)-traces; (c) find its intercepts with the coordinate axes; (d) sketch it.

??? success "Solution"
    **(a) Identification.** Divide by \(3\):

    \[
    z = \frac{x^2}{36} - \frac{y^2}{144} .
    \]

    One variable (\(z\)) appears to the first power and the two squares have opposite signs, so this is a **hyperbolic paraboloid** (saddle) with axis the \(z\)-axis. Along the \(x\)-direction it rises, along the \(y\)-direction it falls.

    **(b) Traces.**

    **xy-trace.** Put \(z = 0\):

    \[
    \frac{x^2}{36} = \frac{y^2}{144} \;\Longrightarrow\; y^2 = 4x^2 \;\Longrightarrow\; y = \pm 2x .
    \]

    Two lines through the origin.

    **xz-trace.** Put \(y = 0\): \(z = \dfrac{x^2}{36}\), a parabola in the \(xz\)-plane with vertex at the origin, opening upward.

    **yz-trace.** Put \(x = 0\): \(z = -\dfrac{y^2}{144}\), a parabola in the \(yz\)-plane with vertex at the origin, opening downward.

    **(c) Intercepts.**

    **x-intercepts.** Put \(y = 0\), \(z = 0\): \(\frac{x^2}{36} = 0\), so \(x = 0\).

    **y-intercepts.** Put \(x = 0\), \(z = 0\): \(-\frac{y^2}{144} = 0\), so \(y = 0\).

    **z-intercepts.** Put \(x = 0\), \(y = 0\): \(3z = 0\), so \(z = 0\).

    The only intercept is the origin (the saddle point).

    **(d) Sketch.**

    ![Hyperbolic paraboloid z = x^2/36 - y^2/144 (the axes are drawn to different scales).](../figures/13-review-ex61.svg){ .figure }

    \[
    \boxed{\text{Hyperbolic paraboloid } z = \tfrac{x^2}{36} - \tfrac{y^2}{144}; \text{ only intercept } (0, 0, 0)}
    \]

### Exercise 62

**Task.** For \(\frac{x^2}{100} + 4y^2 + \frac{z^2}{16} = 1\): (a) identify and describe the surface; (b) find its \(xy\)-, \(xz\)- and \(yz\)-traces; (c) find its intercepts with the coordinate axes; (d) sketch it.

??? success "Solution"
    **(a) Identification.** Write \(4y^2 = \dfrac{y^2}{1/4} = \dfrac{y^2}{(1/2)^2}\):

    \[
    \frac{x^2}{10^2} + \frac{y^2}{(1/2)^2} + \frac{z^2}{4^2} = 1 .
    \]

    Three squares with plus signs equal to \(1\): an **ellipsoid** centered at the origin with semi-axes \(10\), \(\frac12\), \(4\) along the \(x\)-, \(y\)-, \(z\)-axes. It is long in \(x\) and very thin in \(y\).

    **(b) Traces.**

    **xy-trace.** Put \(z = 0\): \(\dfrac{x^2}{100} + 4y^2 = 1\), an ellipse with semi-axes \(10\) (along \(x\)) and \(\frac12\) (along \(y\)).

    **xz-trace.** Put \(y = 0\): \(\dfrac{x^2}{100} + \dfrac{z^2}{16} = 1\), an ellipse with semi-axes \(10\) (along \(x\)) and \(4\) (along \(z\)).

    **yz-trace.** Put \(x = 0\): \(4y^2 + \dfrac{z^2}{16} = 1\), an ellipse with semi-axes \(\frac12\) (along \(y\)) and \(4\) (along \(z\)).

    **(c) Intercepts.**

    **x-intercepts.** Put \(y = z = 0\): \(\dfrac{x^2}{100} = 1\), \(x^2 = 100\), \(x = \pm 10\).

    **y-intercepts.** Put \(x = z = 0\): \(4y^2 = 1\), \(y^2 = \frac14\), \(y = \pm\frac12\).

    **z-intercepts.** Put \(x = y = 0\): \(\dfrac{z^2}{16} = 1\), \(z^2 = 16\), \(z = \pm 4\).

    **(d) Sketch.**

    ![Ellipsoid x^2/100 + 4y^2 + z^2/16 = 1 with its six intercepts (the axes are drawn to different scales).](../figures/13-review-ex62.svg){ .figure }

    \[
    \boxed{\text{Ellipsoid; intercepts } (\pm 10, 0, 0),\ (0, \pm\tfrac12, 0),\ (0, 0, \pm 4)}
    \]

### Exercise 63

**Task.** For \(y^2 = 4x^2 + \frac{z^2}{25}\): (a) identify and describe the surface; (b) find its \(xy\)-, \(xz\)- and \(yz\)-traces; (c) find its intercepts with the coordinate axes; (d) sketch it.

??? success "Solution"
    **(a) Identification.** Three squares and no constant term, with \(y^2\) alone on one side:

    \[
    \frac{x^2}{(1/2)^2} + \frac{z^2}{5^2} = y^2 .
    \]

    This is an **elliptic cone** with axis the \(y\)-axis and vertex at the origin. The cross-section in a plane \(y = c\) (\(c \neq 0\)) is the ellipse \(4x^2 + \frac{z^2}{25} = c^2\), with semi-axes \(\frac{\norm{c}}{2}\) (along \(x\)) and \(5\norm{c}\) (along \(z\)).

    **(b) Traces.**

    **xy-trace.** Put \(z = 0\): \(y^2 = 4x^2\), so \(y = \pm 2x\): two lines through the origin.

    **xz-trace.** Put \(y = 0\): \(4x^2 + \frac{z^2}{25} = 0\). A sum of two squares is \(0\) only when both are \(0\), so the trace is the single point \((0, 0, 0)\).

    **yz-trace.** Put \(x = 0\): \(y^2 = \frac{z^2}{25}\), so \(z = \pm 5y\): two lines through the origin.

    **(c) Intercepts.**

    **x-intercepts.** Put \(y = z = 0\): \(0 = 4x^2\), \(x = 0\).

    **y-intercepts.** Put \(x = z = 0\): \(y^2 = 0\), \(y = 0\).

    **z-intercepts.** Put \(x = y = 0\): \(0 = \frac{z^2}{25}\), \(z = 0\).

    The only intercept is the origin (the vertex).

    **(d) Sketch.**

    ![Elliptic cone y^2 = 4x^2 + z^2/25 with axis the y-axis (the axes are drawn to different scales).](../figures/13-review-ex63.svg){ .figure }

    \[
    \boxed{\text{Elliptic cone, axis the } y\text{-axis; only intercept } (0, 0, 0)}
    \]

### Exercise 64

**Task.** For \(\frac{4x^2}{9} + \frac{9z^2}{4} = y^2\): (a) identify and describe the surface; (b) find its \(xy\)-, \(xz\)- and \(yz\)-traces; (c) find its intercepts with the coordinate axes; (d) sketch it.

??? success "Solution"
    **(a) Identification.** Write \(\dfrac{4x^2}{9} = \dfrac{x^2}{(3/2)^2}\) and \(\dfrac{9z^2}{4} = \dfrac{z^2}{(2/3)^2}\):

    \[
    \frac{x^2}{(3/2)^2} + \frac{z^2}{(2/3)^2} = y^2 .
    \]

    Three squares, no constant, \(y^2\) alone: an **elliptic cone** with axis the \(y\)-axis and vertex at the origin. The cross-section in the plane \(y = c\) (\(c \neq 0\)) is an ellipse with semi-axes \(\frac32\norm{c}\) (along \(x\)) and \(\frac23\norm{c}\) (along \(z\)).

    **(b) Traces.**

    **xy-trace.** Put \(z = 0\): \(y^2 = \frac{4x^2}{9}\), so \(y = \pm\frac23 x\): two lines through the origin.

    **xz-trace.** Put \(y = 0\): \(\frac{4x^2}{9} + \frac{9z^2}{4} = 0\), so \(x = z = 0\): the single point \((0, 0, 0)\).

    **yz-trace.** Put \(x = 0\): \(y^2 = \frac{9z^2}{4}\), so \(y = \pm\frac32 z\): two lines through the origin.

    **(c) Intercepts.**

    **x-intercepts.** Put \(y = z = 0\): \(\frac{4x^2}{9} = 0\), \(x = 0\).

    **y-intercepts.** Put \(x = z = 0\): \(0 = y^2\), \(y = 0\).

    **z-intercepts.** Put \(x = y = 0\): \(\frac{9z^2}{4} = 0\), \(z = 0\).

    The only intercept is the origin.

    **(d) Sketch.**

    ![Elliptic cone 4x^2/9 + 9z^2/4 = y^2 with axis the y-axis.](../figures/13-review-ex64.svg){ .figure }

    \[
    \boxed{\text{Elliptic cone, axis the } y\text{-axis; only intercept } (0, 0, 0)}
    \]

### Exercise 65

**Task.** For \(4z = \frac{x^2}{4} + \frac{y^2}{9}\): (a) identify and describe the surface; (b) find its \(xy\)-, \(xz\)- and \(yz\)-traces; (c) find its intercepts with the coordinate axes; (d) sketch it.

??? success "Solution"
    **(a) Identification.** Divide by \(4\):

    \[
    z = \frac{x^2}{16} + \frac{y^2}{36} .
    \]

    \(z\) appears to the first power and the two squares have the same sign: an **elliptic paraboloid** with axis the \(z\)-axis, vertex at the origin, opening upward (\(z \ge 0\)). The cross-section in a plane \(z = c > 0\) is the ellipse \(\frac{x^2}{16c} + \frac{y^2}{36c} = 1\), with semi-axes \(4\sqrt{c}\) and \(6\sqrt{c}\).

    **(b) Traces.**

    **xy-trace.** Put \(z = 0\): \(\frac{x^2}{16} + \frac{y^2}{36} = 0\), so \(x = y = 0\): the single point \((0, 0, 0)\).

    **xz-trace.** Put \(y = 0\): \(z = \frac{x^2}{16}\), a parabola with vertex at the origin opening upward.

    **yz-trace.** Put \(x = 0\): \(z = \frac{y^2}{36}\), a parabola with vertex at the origin opening upward.

    **(c) Intercepts.**

    **x-intercepts.** Put \(y = z = 0\): \(0 = \frac{x^2}{16}\), \(x = 0\).

    **y-intercepts.** Put \(x = z = 0\): \(0 = \frac{y^2}{36}\), \(y = 0\).

    **z-intercepts.** Put \(x = y = 0\): \(4z = 0\), \(z = 0\).

    The only intercept is the origin (the vertex).

    **(d) Sketch.**

    ![Elliptic paraboloid 4z = x^2/4 + y^2/9 opening upward along the z-axis (the axes are drawn to different scales).](../figures/13-review-ex65.svg){ .figure }

    \[
    \boxed{\text{Elliptic paraboloid } z = \tfrac{x^2}{16} + \tfrac{y^2}{36}, \text{ axis the } z\text{-axis; only intercept } (0, 0, 0)}
    \]

### Exercise 66

**Task.** For \(\frac{x^2}{16} + \frac{z^2}{36} - \frac{y^2}{100} = 1\): (a) identify and describe the surface; (b) find its \(xy\)-, \(xz\)- and \(yz\)-traces; (c) find its intercepts with the coordinate axes; (d) sketch it.

??? success "Solution"
    **(a) Identification.**

    \[
    \frac{x^2}{4^2} + \frac{z^2}{6^2} - \frac{y^2}{10^2} = 1 .
    \]

    Three squares equal to \(1\) with one minus sign (on \(y\)): a **hyperboloid of one sheet** with axis the \(y\)-axis. Its cross-sections \(y = c\) are the ellipses \(\frac{x^2}{16} + \frac{z^2}{36} = 1 + \frac{c^2}{100}\), smallest at \(y = 0\) and growing as \(\norm{y}\) grows.

    **(b) Traces.**

    **xy-trace.** Put \(z = 0\): \(\dfrac{x^2}{16} - \dfrac{y^2}{100} = 1\), a hyperbola with vertices \((\pm 4, 0, 0)\), opening along the \(x\)-axis.

    **xz-trace.** Put \(y = 0\): \(\dfrac{x^2}{16} + \dfrac{z^2}{36} = 1\), an ellipse with semi-axes \(4\) (along \(x\)) and \(6\) (along \(z\)).

    **yz-trace.** Put \(x = 0\): \(\dfrac{z^2}{36} - \dfrac{y^2}{100} = 1\), a hyperbola with vertices \((0, 0, \pm 6)\), opening along the \(z\)-axis.

    **(c) Intercepts.**

    **x-intercepts.** Put \(y = z = 0\): \(\frac{x^2}{16} = 1\), \(x = \pm 4\).

    **y-intercepts.** Put \(x = z = 0\): \(-\frac{y^2}{100} = 1\), so \(y^2 = -100\). A square cannot be negative: no \(y\)-intercepts.

    **z-intercepts.** Put \(x = y = 0\): \(\frac{z^2}{36} = 1\), \(z = \pm 6\).

    **(d) Sketch.**

    ![Hyperboloid of one sheet x^2/16 + z^2/36 - y^2/100 = 1 with axis the y-axis.](../figures/13-review-ex66.svg){ .figure }

    \[
    \boxed{\text{Hyperboloid of one sheet, axis the } y\text{-axis; intercepts } (\pm 4, 0, 0),\ (0, 0, \pm 6)}
    \]

### Exercise 67

**Task.** For \(y^2 + 4z^2 - 2x^2 = 1\): (a) identify and describe the surface; (b) find its \(xy\)-, \(xz\)- and \(yz\)-traces; (c) find its intercepts with the coordinate axes; (d) sketch it.

??? success "Solution"
    **(a) Identification.** Write \(4z^2 = \frac{z^2}{(1/2)^2}\) and \(2x^2 = \frac{x^2}{(1/\sqrt2)^2}\):

    \[
    y^2 + \frac{z^2}{(1/2)^2} - \frac{x^2}{(1/\sqrt2)^2} = 1 .
    \]

    One minus sign (on \(x\)): a **hyperboloid of one sheet** with axis the \(x\)-axis. Its cross-sections \(x = c\) are the ellipses \(y^2 + 4z^2 = 1 + 2c^2\).

    **(b) Traces.**

    **xy-trace.** Put \(z = 0\): \(y^2 - 2x^2 = 1\), a hyperbola with vertices \((0, \pm 1, 0)\), opening along the \(y\)-axis.

    **xz-trace.** Put \(y = 0\): \(4z^2 - 2x^2 = 1\), a hyperbola with vertices \((0, 0, \pm\frac12)\), opening along the \(z\)-axis.

    **yz-trace.** Put \(x = 0\): \(y^2 + 4z^2 = 1\), an ellipse with semi-axes \(1\) (along \(y\)) and \(\frac12\) (along \(z\)).

    **(c) Intercepts.**

    **x-intercepts.** Put \(y = z = 0\): \(-2x^2 = 1\), \(x^2 = -\frac12\): no real solution, no \(x\)-intercepts.

    **y-intercepts.** Put \(x = z = 0\): \(y^2 = 1\), \(y = \pm 1\).

    **z-intercepts.** Put \(x = y = 0\): \(4z^2 = 1\), \(z^2 = \frac14\), \(z = \pm\frac12\).

    **(d) Sketch.**

    ![Hyperboloid of one sheet y^2 + 4z^2 - 2x^2 = 1 with axis the x-axis (slightly turned view).](../figures/13-review-ex67.svg){ .figure }

    \[
    \boxed{\text{Hyperboloid of one sheet, axis the } x\text{-axis; intercepts } (0, \pm 1, 0),\ (0, 0, \pm\tfrac12)}
    \]

### Exercise 68

**Task.** For \(-\frac{x^2}{16} + \frac{z^2}{36} - \frac{y^2}{25} = 4\): (a) identify and describe the surface; (b) find its \(xy\)-, \(xz\)- and \(yz\)-traces; (c) find its intercepts with the coordinate axes; (d) sketch it.

??? success "Solution"
    **(a) Identification.** Divide by \(4\) to get \(1\) on the right:

    \[
    -\frac{x^2}{64} + \frac{z^2}{144} - \frac{y^2}{100} = 1, \quad\text{that is,}\quad -\frac{x^2}{8^2} - \frac{y^2}{10^2} + \frac{z^2}{12^2} = 1 .
    \]

    Two minus signs: a **hyperboloid of two sheets** with axis the \(z\)-axis. Since \(\frac{z^2}{144} = 1 + \frac{x^2}{64} + \frac{y^2}{100} \ge 1\), every point has \(\norm{z} \ge 12\): one sheet lies in \(z \ge 12\), the other in \(z \le -12\). Cross-sections \(z = c\) with \(\norm{c} > 12\) are ellipses.

    **(b) Traces.**

    **xy-trace.** Put \(z = 0\): \(-\frac{x^2}{16} - \frac{y^2}{25} = 4\). The left side is never positive, so there is **no** \(xy\)-trace.

    **xz-trace.** Put \(y = 0\): \(-\frac{x^2}{16} + \frac{z^2}{36} = 4\), that is \(\frac{z^2}{144} - \frac{x^2}{64} = 1\), a hyperbola with vertices \((0, 0, \pm 12)\), opening along the \(z\)-axis.

    **yz-trace.** Put \(x = 0\): \(\frac{z^2}{36} - \frac{y^2}{25} = 4\), that is \(\frac{z^2}{144} - \frac{y^2}{100} = 1\), a hyperbola with vertices \((0, 0, \pm 12)\), opening along the \(z\)-axis.

    **(c) Intercepts.**

    **x-intercepts.** Put \(y = z = 0\): \(-\frac{x^2}{16} = 4\), \(x^2 = -64\): none.

    **y-intercepts.** Put \(x = z = 0\): \(-\frac{y^2}{25} = 4\), \(y^2 = -100\): none.

    **z-intercepts.** Put \(x = y = 0\): \(\frac{z^2}{36} = 4\), \(z^2 = 144\), \(z = \pm 12\).

    **(d) Sketch.**

    ![Hyperboloid of two sheets z^2/144 - x^2/64 - y^2/100 = 1 with vertices (0, 0, 12) and (0, 0, -12).](../figures/13-review-ex68.svg){ .figure }

    \[
    \boxed{\text{Hyperboloid of two sheets, axis the } z\text{-axis; intercepts } (0, 0, \pm 12)}
    \]

### Exercise 69

**Task.** For \(\frac{x^2}{4} + \frac{y^2}{16} - z^2 = 4\): (a) identify and describe the surface; (b) find its \(xy\)-, \(xz\)- and \(yz\)-traces; (c) find its intercepts with the coordinate axes; (d) sketch it.

??? success "Solution"
    **(a) Identification.** Divide by \(4\):

    \[
    \frac{x^2}{16} + \frac{y^2}{64} - \frac{z^2}{4} = 1, \quad\text{that is,}\quad \frac{x^2}{4^2} + \frac{y^2}{8^2} - \frac{z^2}{2^2} = 1 .
    \]

    One minus sign (on \(z\)): a **hyperboloid of one sheet** with axis the \(z\)-axis. Its waist is the ellipse in the \(xy\)-plane.

    **(b) Traces.**

    **xy-trace.** Put \(z = 0\): \(\frac{x^2}{16} + \frac{y^2}{64} = 1\), an ellipse with semi-axes \(4\) (along \(x\)) and \(8\) (along \(y\)).

    **xz-trace.** Put \(y = 0\): \(\frac{x^2}{16} - \frac{z^2}{4} = 1\), a hyperbola with vertices \((\pm 4, 0, 0)\).

    **yz-trace.** Put \(x = 0\): \(\frac{y^2}{64} - \frac{z^2}{4} = 1\), a hyperbola with vertices \((0, \pm 8, 0)\).

    **(c) Intercepts.**

    **x-intercepts.** Put \(y = z = 0\): \(\frac{x^2}{4} = 4\), \(x^2 = 16\), \(x = \pm 4\).

    **y-intercepts.** Put \(x = z = 0\): \(\frac{y^2}{16} = 4\), \(y^2 = 64\), \(y = \pm 8\).

    **z-intercepts.** Put \(x = y = 0\): \(-z^2 = 4\): none.

    **(d) Sketch.**

    ![Hyperboloid of one sheet x^2/4 + y^2/16 - z^2 = 4 with axis the z-axis (the axes are drawn to different scales).](../figures/13-review-ex69.svg){ .figure }

    \[
    \boxed{\text{Hyperboloid of one sheet, axis the } z\text{-axis; intercepts } (\pm 4, 0, 0),\ (0, \pm 8, 0)}
    \]

### Exercise 70

**Task.** For \(x = \frac{y^2}{64} - \frac{z^2}{9}\): (a) identify and describe the surface; (b) find its \(xy\)-, \(xz\)- and \(yz\)-traces; (c) find its intercepts with the coordinate axes; (d) sketch it.

??? success "Solution"
    **(a) Identification.** \(x\) appears to the first power and the two squares have opposite signs: a **hyperbolic paraboloid** (saddle) with axis the \(x\)-axis. Moving in the \(y\)-direction the surface goes toward positive \(x\); moving in the \(z\)-direction it goes toward negative \(x\).

    **(b) Traces.**

    **xy-trace.** Put \(z = 0\): \(x = \frac{y^2}{64}\), a parabola with vertex at the origin opening toward positive \(x\).

    **xz-trace.** Put \(y = 0\): \(x = -\frac{z^2}{9}\), a parabola with vertex at the origin opening toward negative \(x\).

    **yz-trace.** Put \(x = 0\): \(\frac{y^2}{64} = \frac{z^2}{9}\), so \(z^2 = \frac{9y^2}{64}\) and \(z = \pm\frac38 y\): two lines through the origin.

    **(c) Intercepts.**

    **x-intercepts.** Put \(y = z = 0\): \(x = 0\).

    **y-intercepts.** Put \(x = z = 0\): \(\frac{y^2}{64} = 0\), \(y = 0\).

    **z-intercepts.** Put \(x = y = 0\): \(-\frac{z^2}{9} = 0\), \(z = 0\).

    The only intercept is the origin (the saddle point).

    **(d) Sketch.**

    ![Hyperbolic paraboloid x = y^2/64 - z^2/9 with axis the x-axis (the axes are drawn to different scales; slightly turned view).](../figures/13-review-ex70.svg){ .figure }

    \[
    \boxed{\text{Hyperbolic paraboloid, axis the } x\text{-axis; only intercept } (0, 0, 0)}
    \]

### Exercise 71

**Task.** For \(\frac{x^2}{4} + \frac{y^2}{16} + z^2 = 4\): (a) identify and describe the surface; (b) find its \(xy\)-, \(xz\)- and \(yz\)-traces; (c) find its intercepts with the coordinate axes; (d) sketch it.

??? success "Solution"
    **(a) Identification.** Divide by \(4\):

    \[
    \frac{x^2}{16} + \frac{y^2}{64} + \frac{z^2}{4} = 1, \quad\text{that is,}\quad \frac{x^2}{4^2} + \frac{y^2}{8^2} + \frac{z^2}{2^2} = 1 .
    \]

    An **ellipsoid** centered at the origin with semi-axes \(4\), \(8\), \(2\) along the \(x\)-, \(y\)-, \(z\)-axes.

    **(b) Traces.**

    **xy-trace.** Put \(z = 0\): \(\frac{x^2}{16} + \frac{y^2}{64} = 1\), an ellipse with semi-axes \(4\) and \(8\).

    **xz-trace.** Put \(y = 0\): \(\frac{x^2}{16} + \frac{z^2}{4} = 1\), an ellipse with semi-axes \(4\) and \(2\).

    **yz-trace.** Put \(x = 0\): \(\frac{y^2}{64} + \frac{z^2}{4} = 1\), an ellipse with semi-axes \(8\) and \(2\).

    **(c) Intercepts.**

    **x-intercepts.** Put \(y = z = 0\): \(\frac{x^2}{4} = 4\), \(x^2 = 16\), \(x = \pm 4\).

    **y-intercepts.** Put \(x = z = 0\): \(\frac{y^2}{16} = 4\), \(y^2 = 64\), \(y = \pm 8\).

    **z-intercepts.** Put \(x = y = 0\): \(z^2 = 4\), \(z = \pm 2\).

    **(d) Sketch.**

    ![Ellipsoid x^2/4 + y^2/16 + z^2 = 4 with its six intercepts.](../figures/13-review-ex71.svg){ .figure }

    \[
    \boxed{\text{Ellipsoid; intercepts } (\pm 4, 0, 0),\ (0, \pm 8, 0),\ (0, 0, \pm 2)}
    \]

### Exercise 72

**Task.** For \(y - e^{-x} = 0\): (a) identify and describe the surface; (b) find its \(xy\)-, \(xz\)- and \(yz\)-traces; (c) find its intercepts with the coordinate axes; (d) sketch it.

??? success "Solution"
    **(a) Identification.** The equation is \(y = e^{-x}\) and does not contain \(z\), so the surface is a **cylinder parallel to the \(z\)-axis**: the exponential curve \(y = e^{-x}\) of the \(xy\)-plane moved up and down. It is not a quadric surface. Since \(e^{-x} > 0\), the surface lies in the half-space \(y > 0\).

    **(b) Traces.**

    **xy-trace.** Put \(z = 0\): \(y = e^{-x}\), the decreasing exponential curve through \((0, 1, 0)\), with \(y \to 0\) as \(x \to \infty\).

    **xz-trace.** Put \(y = 0\): \(e^{-x} = 0\), which has no solution: **no** \(xz\)-trace.

    **yz-trace.** Put \(x = 0\): \(y = e^{0} = 1\), with \(z\) free: the line through \((0, 1, 0)\) parallel to the \(z\)-axis.

    **(c) Intercepts.**

    **x-intercepts.** Put \(y = z = 0\): \(e^{-x} = 0\): none.

    **y-intercepts.** Put \(x = z = 0\): \(y = e^0 = 1\): the point \((0, 1, 0)\).

    **z-intercepts.** Put \(x = y = 0\): \(0 - e^0 = -1 \neq 0\): none.

    **(d) Sketch.**

    ![The cylinder y = e^(-x), parallel to the z-axis, with its y-intercept (0, 1, 0).](../figures/13-review-ex72.svg){ .figure }

    \[
    \boxed{\text{Cylinder } y = e^{-x} \text{ parallel to the } z\text{-axis; only intercept } (0, 1, 0)}
    \]

### Exercise 73

**Task.** For \(\frac{y^2}{49} + \frac{x^2}{9} = \frac{z^2}{64}\): (a) identify and describe the surface; (b) find its \(xy\)-, \(xz\)- and \(yz\)-traces; (c) find its intercepts with the coordinate axes; (d) sketch it.

??? success "Solution"
    **(a) Identification.** Three squares, no constant, \(z^2\) alone on one side:

    \[
    \frac{x^2}{3^2} + \frac{y^2}{7^2} = \frac{z^2}{8^2} .
    \]

    An **elliptic cone** with axis the \(z\)-axis and vertex at the origin. The cross-section \(z = c\) (\(c \neq 0\)) is an ellipse with semi-axes \(\frac{3\norm{c}}{8}\) (along \(x\)) and \(\frac{7\norm{c}}{8}\) (along \(y\)).

    **(b) Traces.**

    **xy-trace.** Put \(z = 0\): \(\frac{x^2}{9} + \frac{y^2}{49} = 0\), so \(x = y = 0\): the single point \((0, 0, 0)\).

    **xz-trace.** Put \(y = 0\): \(\frac{x^2}{9} = \frac{z^2}{64}\), so \(z = \pm\frac83 x\): two lines through the origin.

    **yz-trace.** Put \(x = 0\): \(\frac{y^2}{49} = \frac{z^2}{64}\), so \(z = \pm\frac87 y\): two lines through the origin.

    **(c) Intercepts.**

    **x-intercepts.** Put \(y = z = 0\): \(\frac{x^2}{9} = 0\), \(x = 0\).

    **y-intercepts.** Put \(x = z = 0\): \(\frac{y^2}{49} = 0\), \(y = 0\).

    **z-intercepts.** Put \(x = y = 0\): \(0 = \frac{z^2}{64}\), \(z = 0\).

    The only intercept is the origin.

    **(d) Sketch.**

    ![Elliptic cone x^2/9 + y^2/49 = z^2/64 with axis the z-axis.](../figures/13-review-ex73.svg){ .figure }

    \[
    \boxed{\text{Elliptic cone, axis the } z\text{-axis; only intercept } (0, 0, 0)}
    \]

### Exercise 74

**Task.** For \(y = 4x^2 + \frac{z^2}{9}\): (a) identify and describe the surface; (b) find its \(xy\)-, \(xz\)- and \(yz\)-traces; (c) find its intercepts with the coordinate axes; (d) sketch it.

??? success "Solution"
    **(a) Identification.** \(y\) appears to the first power and the two squares have the same sign: an **elliptic paraboloid** with axis the \(y\)-axis, vertex at the origin, opening toward positive \(y\). The cross-section \(y = c > 0\) is the ellipse \(4x^2 + \frac{z^2}{9} = c\), with semi-axes \(\frac{\sqrt c}{2}\) (along \(x\)) and \(3\sqrt{c}\) (along \(z\)).

    **(b) Traces.**

    **xy-trace.** Put \(z = 0\): \(y = 4x^2\), a parabola with vertex at the origin opening toward positive \(y\).

    **xz-trace.** Put \(y = 0\): \(4x^2 + \frac{z^2}{9} = 0\), so \(x = z = 0\): the single point \((0, 0, 0)\).

    **yz-trace.** Put \(x = 0\): \(y = \frac{z^2}{9}\), a parabola with vertex at the origin opening toward positive \(y\).

    **(c) Intercepts.**

    **x-intercepts.** Put \(y = z = 0\): \(0 = 4x^2\), \(x = 0\).

    **y-intercepts.** Put \(x = z = 0\): \(y = 0\).

    **z-intercepts.** Put \(x = y = 0\): \(0 = \frac{z^2}{9}\), \(z = 0\).

    The only intercept is the origin (the vertex).

    **(d) Sketch.**

    ![Elliptic paraboloid y = 4x^2 + z^2/9 opening along the positive y-axis (the axes are drawn to different scales).](../figures/13-review-ex74.svg){ .figure }

    \[
    \boxed{\text{Elliptic paraboloid, axis the } y\text{-axis; only intercept } (0, 0, 0)}
    \]

### Exercise 75

**Task.** Match the equations (a) \(z = \sqrt{2x^2 + 3y^2 + 1} - 1\), (b) \(z = -3y^2\), (c) \(z = 2x^2 - 3y^2 + 1\), (d) \(z = \sqrt{2x^2 + 3y^2 - 1}\) with the four pictured surfaces: (A) a bowl whose lowest point is at the origin; (B) a bowl that flares upward from an open elliptical rim in the \(xy\)-plane; (C) a saddle; (D) a ridge shaped like an upside-down trough, the same along one horizontal axis.

??? success "Solution"
    Each equation is turned into a standard form (box "Recognizing a quadric surface").

    **(a)** Here \(z + 1 = \sqrt{2x^2 + 3y^2 + 1} \ge 1\), so \(z \ge 0\), with \(z = 0\) only at \(x = y = 0\). Squaring:

    \[
    (z + 1)^2 = 2x^2 + 3y^2 + 1 \;\Longrightarrow\; -2x^2 - 3y^2 + (z + 1)^2 = 1 ,
    \]

    a hyperboloid of two sheets with axis the \(z\)-axis, moved down \(1\) unit; the square root keeps only the upper sheet, whose vertex is the origin. A smooth bowl with lowest point at the origin: **(A)**.

    **(b)** The variable \(x\) is missing, so this is a cylinder parallel to the \(x\)-axis. Its trace in every plane \(x = c\) is the parabola \(z = -3y^2\), opening downward. An upside-down trough (a ridge) running along the \(x\)-axis: **(D)**.

    **(c)** \(z - 1 = 2x^2 - 3y^2\): one variable to the first power, squares of opposite signs. A hyperbolic paraboloid (saddle) moved up \(1\) unit: **(C)**.

    **(d)** Real values need \(2x^2 + 3y^2 \ge 1\), and \(z \ge 0\). Squaring:

    \[
    z^2 = 2x^2 + 3y^2 - 1 \;\Longrightarrow\; 2x^2 + 3y^2 - z^2 = 1 ,
    \]

    a hyperboloid of one sheet with axis the \(z\)-axis; the square root keeps the upper half \(z \ge 0\). Its bottom edge is the ellipse \(2x^2 + 3y^2 = 1\) in the \(xy\)-plane, and the surface flares out above it: **(B)**.

    My own drawings of the four surfaces:

    ![(a) z = sqrt(2x^2 + 3y^2 + 1) - 1: a bowl with its lowest point at the origin, matches (A).](../figures/13-review-ex75a.svg){ .figure }
    ![(b) z = -3y^2: a downward parabolic cylinder along the x-axis, matches (D).](../figures/13-review-ex75b.svg){ .figure }
    ![(c) z = 2x^2 - 3y^2 + 1: a saddle, matches (C) (the axes are drawn to different scales).](../figures/13-review-ex75c.svg){ .figure }
    ![(d) z = sqrt(2x^2 + 3y^2 - 1): the upper half of a hyperboloid of one sheet, open at the bottom, matches (B).](../figures/13-review-ex75d.svg){ .figure }

    \[
    \boxed{\text{(a)} \leftrightarrow \text{(A)}, \quad \text{(b)} \leftrightarrow \text{(D)}, \quad \text{(c)} \leftrightarrow \text{(C)}, \quad \text{(d)} \leftrightarrow \text{(B)}}
    \]

### Exercise 76

**Task.** The lateral surface of a water bottle is a circular cylinder of radius \(2\) and height \(6\), topped by a truncated hyperboloid of one sheet of height \(2\) whose top circle has radius \(\frac12\). Find two equations that together give the lateral surface (answers may vary).

??? success "Solution"
    **Setup.** Put the axis of the bottle on the \(z\)-axis with the bottom at \(z = 0\), as in the book's figure. The cylinder occupies \(0 \le z \le 6\) and the hyperboloid \(6 \le z \le 8\).

    **Cylinder.** A circular cylinder of radius \(2\) about the \(z\)-axis:

    \[
    x^2 + y^2 = 4, \qquad 0 \le z \le 6 .
    \]

    **Hyperboloid.** Horizontal traces must be circles centered on the \(z\)-axis, so use a hyperboloid of one sheet with axis the \(z\)-axis and equal \(x\) and \(y\) coefficients, centered at a height \(z_0\):

    \[
    \frac{x^2 + y^2}{a^2} - \frac{(z - z_0)^2}{c^2} = 1 .
    \]

    Its trace at height \(z\) is a circle of radius \(\rho(z) = a\sqrt{1 + \frac{(z - z_0)^2}{c^2}}\), smallest (radius \(a\)) at \(z = z_0\). The bottle narrows from radius \(2\) at \(z = 6\) to radius \(\frac12\) at \(z = 8\). One simple choice (this is where answers vary) is to put the narrowest circle at the top: \(z_0 = 8\) and \(a = \frac12\), so \(a^2 = \frac14\):

    \[
    4(x^2 + y^2) - \frac{(z - 8)^2}{c^2} = 1 .
    \]

    The circle at \(z = 6\) must have radius \(2\), so \(x^2 + y^2 = 4\) there:

    \[
    4\cdot 4 - \frac{(6 - 8)^2}{c^2} = 1 \;\Longrightarrow\; 16 - \frac{4}{c^2} = 1 \;\Longrightarrow\; \frac{4}{c^2} = 15 \;\Longrightarrow\; c^2 = \frac{4}{15} .
    \]

    So \(\frac{(z - 8)^2}{c^2} = \frac{15(z - 8)^2}{4}\), and the hyperboloid is

    \[
    4x^2 + 4y^2 - \frac{15}{4}(z - 8)^2 = 1, \qquad 6 \le z \le 8 .
    \]

    **Check.** At \(z = 8\): \(4(x^2 + y^2) = 1\), radius \(\frac12\). At \(z = 6\): \(4(x^2 + y^2) = 1 + \frac{15}{4}\cdot 4 = 16\), so \(x^2 + y^2 = 4\), radius \(2\), which matches the top of the cylinder. Between them the radius \(\sqrt{\frac14 + \frac{15}{16}(z - 8)^2}\) decreases steadily as \(z\) goes from \(6\) to \(8\).

    ![My own drawing of the bottle: the cylinder x^2 + y^2 = 4 for z from 0 to 6 (blue) and the hyperboloid 4x^2 + 4y^2 - (15/4)(z - 8)^2 = 1 for z from 6 to 8 (red).](../figures/13-review-ex76.svg){ .figure }

    \[
    \boxed{\begin{gathered} x^2 + y^2 = 4, \quad 0 \le z \le 6 \\ 4x^2 + 4y^2 - \tfrac{15}{4}(z - 8)^2 = 1, \quad 6 \le z \le 8 \end{gathered}}
    \]

    Other answers are possible. Keeping the radius \(2\) at \(z = 6\) and \(\frac12\) at \(z = 8\), the center can be moved: solving the two radius conditions for \(a^2\) and \(c^2\) gives positive values exactly when \(7.6 < z_0 < \frac{26}{3}\). The choice \(z_0 = 8\) gives the simplest numbers.
