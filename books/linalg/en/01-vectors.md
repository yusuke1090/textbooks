# 1. Vectors

This book covers linear algebra as it is taught to mathematics majors, in the order **definition → theorem → proof**. Each proof uses only earlier results and is written so that it can be followed line by line through the formulas. Worked examples check the results with numbers. High-school mathematics and the language of sets and maps are enough to read it. Every chapter ends with exercises and answers.

## The space $\mathbb{R}^n$

An ordered column of $n$ real numbers is an **$n$-dimensional numerical vector**, and the set of all of them is written $\mathbb{R}^n$.

$$\boldsymbol{a} = \begin{pmatrix} a_1 \\ \vdots \\ a_n \end{pmatrix} \in \mathbb{R}^n$$

In running text we also write it sideways as $\boldsymbol{a} = (a_1, \dots, a_n)$.

Addition and multiplication by a real number (**scalar multiplication**) are defined componentwise.

$$\boldsymbol{a} + \boldsymbol{b} = \begin{pmatrix} a_1 + b_1 \\ \vdots \\ a_n + b_n \end{pmatrix}, \qquad k\boldsymbol{a} = \begin{pmatrix} k a_1 \\ \vdots \\ k a_n \end{pmatrix}$$

Because everything is componentwise, the rules of arithmetic for real numbers carry over (commutativity $\boldsymbol{a} + \boldsymbol{b} = \boldsymbol{b} + \boldsymbol{a}$, distributivity $k(\boldsymbol{a} + \boldsymbol{b}) = k\boldsymbol{a} + k\boldsymbol{b}$, and so on). In Chapter 6 we extract just these rules and use them to define a "vector space".

For $n = 2, 3$ a vector can be pictured as the arrow from the origin to the point $(a_1, a_2)$. The sum is the diagonal of the parallelogram, and $k$ times a vector points the same way and is $k$ times as long (the opposite way if $k < 0$).

![The sum of vectors. The diagonal of the parallelogram made by a and b is a + b](images/en/vectors.svg)

### Example 1-1

For $\boldsymbol{a} = (2, 1)$ and $\boldsymbol{b} = (1, 3)$, find $\boldsymbol{a} + \boldsymbol{b}$ and $2\boldsymbol{a} - \boldsymbol{b}$.

**Solution** $\boldsymbol{a} + \boldsymbol{b} = (3, 4)$, $2\boldsymbol{a} - \boldsymbol{b} = (4 - 1,\ 2 - 3) = (3, -1)$.

## Inner product and norm

**Definition** (standard inner product) The **inner product** of $\boldsymbol{a}, \boldsymbol{b} \in \mathbb{R}^n$ is the number (scalar)

$$\boldsymbol{a} \cdot \boldsymbol{b} = a_1 b_1 + a_2 b_2 + \cdots + a_n b_n = \sum_{i=1}^{n} a_i b_i$$

> **Proposition 1.1** (properties of the inner product) For $\boldsymbol{a}, \boldsymbol{b}, \boldsymbol{c} \in \mathbb{R}^n$ and $k \in \mathbb{R}$
> (1) $\boldsymbol{a} \cdot \boldsymbol{b} = \boldsymbol{b} \cdot \boldsymbol{a}$　(2) $(\boldsymbol{a} + \boldsymbol{b}) \cdot \boldsymbol{c} = \boldsymbol{a} \cdot \boldsymbol{c} + \boldsymbol{b} \cdot \boldsymbol{c}$, $(k\boldsymbol{a}) \cdot \boldsymbol{b} = k(\boldsymbol{a} \cdot \boldsymbol{b})$　(3) $\boldsymbol{a} \cdot \boldsymbol{a} \ge 0$, with equality only when $\boldsymbol{a} = \boldsymbol{0}$

**Proof** (1) and (2) follow from $\sum a_i b_i = \sum b_i a_i$ and $\sum (a_i + b_i)c_i = \sum a_i c_i + \sum b_i c_i$. For (3), $\boldsymbol{a} \cdot \boldsymbol{a} = \sum a_i^2 \ge 0$, and it is 0 only when every $a_i = 0$. ∎

Any result proved from these three properties alone (symmetry, linearity, positive definiteness) holds unchanged for the general inner products of Chapter 9. The proofs below use only these three wherever possible.

**Definition** (norm) $\lvert\boldsymbol{a}\rvert = \sqrt{\boldsymbol{a} \cdot \boldsymbol{a}} = \sqrt{a_1^2 + \cdots + a_n^2}$. For $n = 2, 3$ this is the length of the arrow, by Pythagoras. A vector with $\lvert\boldsymbol{a}\rvert = 1$ is a **unit vector**; if $\boldsymbol{a} \ne \boldsymbol{0}$, then $\boldsymbol{a}/\lvert\boldsymbol{a}\rvert$ is a unit vector (because $\lvert k\boldsymbol{a}\rvert = \lvert k\rvert\lvert\boldsymbol{a}\rvert$).

### Example 1-2

Find the length of $\boldsymbol{a} = (3, 4)$ and the unit vector in the same direction.

**Solution** $\lvert\boldsymbol{a}\rvert = \sqrt{9 + 16} = 5$. The unit vector is $\frac{1}{5}(3, 4) = \left(\frac{3}{5}, \frac{4}{5}\right)$.

## The Cauchy–Schwarz inequality

> **Theorem 1.2** (Cauchy–Schwarz inequality) For $\boldsymbol{a}, \boldsymbol{b} \in \mathbb{R}^n$
> $$\lvert\boldsymbol{a} \cdot \boldsymbol{b}\rvert \le \lvert\boldsymbol{a}\rvert\,\lvert\boldsymbol{b}\rvert$$
> Equality holds only when one is a real multiple of the other (when they are parallel).

**Proof** If $\boldsymbol{a} = \boldsymbol{0}$ both sides are 0. Let $\boldsymbol{a} \ne \boldsymbol{0}$. For every real $t$, by Proposition 1.1

$$0 \le \lvert t\boldsymbol{a} + \boldsymbol{b}\rvert^2 = (t\boldsymbol{a} + \boldsymbol{b}) \cdot (t\boldsymbol{a} + \boldsymbol{b}) = \lvert\boldsymbol{a}\rvert^2 t^2 + 2(\boldsymbol{a} \cdot \boldsymbol{b})\,t + \lvert\boldsymbol{b}\rvert^2$$

A quadratic in $t$ that is never negative has a discriminant that is not positive.

$$\frac{D}{4} = (\boldsymbol{a} \cdot \boldsymbol{b})^2 - \lvert\boldsymbol{a}\rvert^2\lvert\boldsymbol{b}\rvert^2 \le 0$$

Equality holds when the quadratic has a root $t_0$, that is, when $t_0\boldsymbol{a} + \boldsymbol{b} = \boldsymbol{0}$ ($\boldsymbol{b} = -t_0\boldsymbol{a}$). ∎

> **Corollary 1.3** (triangle inequality) $\lvert\boldsymbol{a} + \boldsymbol{b}\rvert \le \lvert\boldsymbol{a}\rvert + \lvert\boldsymbol{b}\rvert$

**Proof** $\lvert\boldsymbol{a} + \boldsymbol{b}\rvert^2 = \lvert\boldsymbol{a}\rvert^2 + 2\,\boldsymbol{a} \cdot \boldsymbol{b} + \lvert\boldsymbol{b}\rvert^2 \le \lvert\boldsymbol{a}\rvert^2 + 2\lvert\boldsymbol{a}\rvert\lvert\boldsymbol{b}\rvert + \lvert\boldsymbol{b}\rvert^2 = (\lvert\boldsymbol{a}\rvert + \lvert\boldsymbol{b}\rvert)^2$. ∎

## Angles and orthogonality

By Theorem 1.2, if $\boldsymbol{a}, \boldsymbol{b} \ne \boldsymbol{0}$ then $-1 \le \dfrac{\boldsymbol{a} \cdot \boldsymbol{b}}{\lvert\boldsymbol{a}\rvert\lvert\boldsymbol{b}\rvert} \le 1$. So we define the **angle** $\theta \in [0, \pi]$ in $\mathbb{R}^n$ by

$$\cos\theta = \frac{\boldsymbol{a} \cdot \boldsymbol{b}}{\lvert\boldsymbol{a}\rvert\,\lvert\boldsymbol{b}\rvert}, \qquad\text{that is}\qquad \boldsymbol{a} \cdot \boldsymbol{b} = \lvert\boldsymbol{a}\rvert\lvert\boldsymbol{b}\rvert\cos\theta$$

**Agreement with the angle in the plane** For $n = 2, 3$, the third side of the triangle with sides $\boldsymbol{a}, \boldsymbol{b}$ is $\boldsymbol{b} - \boldsymbol{a}$. Put the law of cosines next to the expansion by the inner product.

$$\lvert\boldsymbol{b} - \boldsymbol{a}\rvert^2 = \lvert\boldsymbol{a}\rvert^2 + \lvert\boldsymbol{b}\rvert^2 - 2\lvert\boldsymbol{a}\rvert\lvert\boldsymbol{b}\rvert\cos\theta \qquad \lvert\boldsymbol{b} - \boldsymbol{a}\rvert^2 = \lvert\boldsymbol{a}\rvert^2 + \lvert\boldsymbol{b}\rvert^2 - 2\,\boldsymbol{a} \cdot \boldsymbol{b}$$

Comparing them gives $\boldsymbol{a} \cdot \boldsymbol{b} = \lvert\boldsymbol{a}\rvert\lvert\boldsymbol{b}\rvert\cos\theta$. The angle measured in a picture is the same as the one defined above.

**Definition** When $\boldsymbol{a} \cdot \boldsymbol{b} = 0$, $\boldsymbol{a}$ and $\boldsymbol{b}$ are **orthogonal**, written $\boldsymbol{a} \perp \boldsymbol{b}$ ($\boldsymbol{0}$ is orthogonal to everything). For orthogonal vectors $\lvert\boldsymbol{a} + \boldsymbol{b}\rvert^2 = \lvert\boldsymbol{a}\rvert^2 + \lvert\boldsymbol{b}\rvert^2$ (**Pythagorean theorem**).

### Example 1-3

Find the angle $\theta$ between $\boldsymbol{a} = (2, 1)$ and $\boldsymbol{b} = (1, 3)$.

**Solution** $\boldsymbol{a} \cdot \boldsymbol{b} = 5$, $\lvert\boldsymbol{a}\rvert = \sqrt{5}$, $\lvert\boldsymbol{b}\rvert = \sqrt{10}$, so

$$\cos\theta = \frac{5}{\sqrt{5}\sqrt{10}} = \frac{5}{5\sqrt{2}} = \frac{1}{\sqrt{2}}, \qquad \theta = \frac{\pi}{4}$$

### Example 1-4

Show that $\boldsymbol{a} = (1, 2, 2)$ and $\boldsymbol{b} = (2, 1, -2)$ are orthogonal.

**Solution** $\boldsymbol{a} \cdot \boldsymbol{b} = 2 + 2 - 4 = 0$.

## Orthogonal projection

> **Theorem 1.4** (orthogonal decomposition) Let $\boldsymbol{a} \ne \boldsymbol{0}$. Every $\boldsymbol{b}$ can be written in exactly one way as a real multiple of $\boldsymbol{a}$ plus a vector orthogonal to $\boldsymbol{a}$.
> $$\boldsymbol{b} = t\boldsymbol{a} + \boldsymbol{c}, \quad \boldsymbol{c} \perp \boldsymbol{a} \qquad\Longleftrightarrow\qquad t = \frac{\boldsymbol{a} \cdot \boldsymbol{b}}{\lvert\boldsymbol{a}\rvert^2}$$
> Moreover, $t\boldsymbol{a}$ is the point of the line $\{s\boldsymbol{a}\}$ closest to $\boldsymbol{b}$.

**Proof** The condition for $\boldsymbol{c} = \boldsymbol{b} - t\boldsymbol{a}$ to be orthogonal to $\boldsymbol{a}$ is

$$(\boldsymbol{b} - t\boldsymbol{a}) \cdot \boldsymbol{a} = \boldsymbol{a} \cdot \boldsymbol{b} - t\lvert\boldsymbol{a}\rvert^2 = 0 \iff t = \frac{\boldsymbol{a} \cdot \boldsymbol{b}}{\lvert\boldsymbol{a}\rvert^2}$$

so $t$ is determined uniquely. For any other $s$, the two parts of $\boldsymbol{b} - s\boldsymbol{a} = \boldsymbol{c} + (t - s)\boldsymbol{a}$ are orthogonal, so by Pythagoras

$$\lvert\boldsymbol{b} - s\boldsymbol{a}\rvert^2 = \lvert\boldsymbol{c}\rvert^2 + (t - s)^2\lvert\boldsymbol{a}\rvert^2 \ge \lvert\boldsymbol{c}\rvert^2 = \lvert\boldsymbol{b} - t\boldsymbol{a}\rvert^2 \qquad \blacksquare$$

$t\boldsymbol{a}$ is the **orthogonal projection** of $\boldsymbol{b}$ onto $\boldsymbol{a}$, written $\mathrm{proj}_{\boldsymbol{a}}\boldsymbol{b}$.

$$\mathrm{proj}_{\boldsymbol{a}}\,\boldsymbol{b} = \frac{\boldsymbol{a} \cdot \boldsymbol{b}}{\lvert\boldsymbol{a}\rvert^2}\,\boldsymbol{a}$$

![The projection of b onto a. The remaining part (red dotted line) is orthogonal to a](images/en/projection.svg)

The pattern "make the remainder orthogonal and you get the closest point" is used again in Gram–Schmidt orthogonalization (Chapter 9) and least squares (Chapter 10).

### Example 1-5

For $\boldsymbol{a} = (2, 1)$ and $\boldsymbol{b} = (1, 3)$, find the projection of $\boldsymbol{b}$ onto $\boldsymbol{a}$ and check that the remainder is orthogonal to $\boldsymbol{a}$.

**Solution** $\boldsymbol{a} \cdot \boldsymbol{b} = 5$ and $\lvert\boldsymbol{a}\rvert^2 = 5$, so $\mathrm{proj}_{\boldsymbol{a}}\boldsymbol{b} = (2, 1)$. The remainder $(1, 3) - (2, 1) = (-1, 2)$ has inner product $-2 + 2 = 0$ with $\boldsymbol{a}$.

## The cross product ($\mathbb{R}^3$)

**Definition** The **cross product** of $\boldsymbol{a} = (a_1, a_2, a_3)$ and $\boldsymbol{b} = (b_1, b_2, b_3)$ is

$$\boldsymbol{a} \times \boldsymbol{b} = (a_2 b_3 - a_3 b_2,\ a_3 b_1 - a_1 b_3,\ a_1 b_2 - a_2 b_1)$$

> **Theorem 1.5** (1) $\boldsymbol{a} \cdot (\boldsymbol{a} \times \boldsymbol{b}) = \boldsymbol{b} \cdot (\boldsymbol{a} \times \boldsymbol{b}) = 0$　(2) $\lvert\boldsymbol{a} \times \boldsymbol{b}\rvert^2 = \lvert\boldsymbol{a}\rvert^2\lvert\boldsymbol{b}\rvert^2 - (\boldsymbol{a} \cdot \boldsymbol{b})^2$ (Lagrange's identity). Hence $\lvert\boldsymbol{a} \times \boldsymbol{b}\rvert = \lvert\boldsymbol{a}\rvert\lvert\boldsymbol{b}\rvert\sin\theta$ is the area of the parallelogram spanned by $\boldsymbol{a}, \boldsymbol{b}$　(3) $\boldsymbol{b} \times \boldsymbol{a} = -\boldsymbol{a} \times \boldsymbol{b}$

**Proof** (1) Expanding, all the terms cancel.

$$\boldsymbol{a} \cdot (\boldsymbol{a} \times \boldsymbol{b}) = a_1(a_2b_3 - a_3b_2) + a_2(a_3b_1 - a_1b_3) + a_3(a_1b_2 - a_2b_1) = 0$$

The same holds for $\boldsymbol{b}$. (2) The three components of the cross product are $\pm(a_ib_j - a_jb_i)$ for the pairs $i < j$. On the other hand

$$\lvert\boldsymbol{a}\rvert^2\lvert\boldsymbol{b}\rvert^2 - (\boldsymbol{a} \cdot \boldsymbol{b})^2 = \sum_{i,j} a_i^2 b_j^2 - \sum_{i,j} a_ib_i\,a_jb_j = \sum_{i<j}\big(a_i^2b_j^2 + a_j^2b_i^2 - 2a_ib_ja_jb_i\big) = \sum_{i<j}(a_ib_j - a_jb_i)^2$$

(the terms with $i = j$ cancel). The right-hand side is $\lvert\boldsymbol{a} \times \boldsymbol{b}\rvert^2$. Further, it equals $\lvert\boldsymbol{a}\rvert^2\lvert\boldsymbol{b}\rvert^2(1 - \cos^2\theta) = (\lvert\boldsymbol{a}\rvert\lvert\boldsymbol{b}\rvert\sin\theta)^2$, the square of the area of the parallelogram with base $\lvert\boldsymbol{a}\rvert$ and height $\lvert\boldsymbol{b}\rvert\sin\theta$. (3) Swapping $a$ and $b$ in each component changes its sign. ∎

The direction is the one a right-handed screw advances when turned from $\boldsymbol{a}$ to $\boldsymbol{b}$ ($\boldsymbol{e}_1 \times \boldsymbol{e}_2 = \boldsymbol{e}_3$). The components of the cross product reappear as determinants (cofactors) in Chapter 5.

### Example 1-6

Find the cross product of $\boldsymbol{a} = (1, 2, 0)$ and $\boldsymbol{b} = (0, 1, 3)$, and the area of the parallelogram they span.

**Solution**

$$\boldsymbol{a} \times \boldsymbol{b} = (2 \cdot 3 - 0 \cdot 1,\ 0 \cdot 0 - 1 \cdot 3,\ 1 \cdot 1 - 2 \cdot 0) = (6, -3, 1)$$

Check: $\boldsymbol{a} \cdot (6, -3, 1) = 0$ and $\boldsymbol{b} \cdot (6, -3, 1) = 0$. The area is $\sqrt{36 + 9 + 1} = \sqrt{46}$. Lagrange's identity also gives $\lvert\boldsymbol{a}\rvert^2\lvert\boldsymbol{b}\rvert^2 - (\boldsymbol{a} \cdot \boldsymbol{b})^2 = 5 \cdot 10 - 2^2 = 46$.

## Exercises

1. For $\boldsymbol{a} = (1, -2)$ and $\boldsymbol{b} = (3, 1)$, find $3\boldsymbol{a} + 2\boldsymbol{b}$ and $\lvert\boldsymbol{a} - \boldsymbol{b}\rvert$.
2. Find the angle between $\boldsymbol{a} = (1, 1, 0)$ and $\boldsymbol{b} = (1, 0, 1)$.
3. Find $k$ so that $(1, k, 2)$ and $(3, 1, -1)$ are orthogonal.
4. Find a unit vector orthogonal to both $\boldsymbol{a} = (1, 1, 1)$ and $\boldsymbol{b} = (1, 2, 3)$.
5. (Proof) Prove the **parallelogram law** $\lvert\boldsymbol{a} + \boldsymbol{b}\rvert^2 + \lvert\boldsymbol{a} - \boldsymbol{b}\rvert^2 = 2(\lvert\boldsymbol{a}\rvert^2 + \lvert\boldsymbol{b}\rvert^2)$.
6. (Proof) Show that $(x_1 + \cdots + x_n)^2 \le n(x_1^2 + \cdots + x_n^2)$ for real $x_1, \dots, x_n$, and state when equality holds.

## Answers to the exercises

1. $3\boldsymbol{a} + 2\boldsymbol{b} = (9, -4)$. $\boldsymbol{a} - \boldsymbol{b} = (-2, -3)$, so $\lvert\boldsymbol{a} - \boldsymbol{b}\rvert = \sqrt{13}$
2. $\boldsymbol{a} \cdot \boldsymbol{b} = 1$ and $\lvert\boldsymbol{a}\rvert = \lvert\boldsymbol{b}\rvert = \sqrt{2}$, so $\cos\theta = \frac{1}{2}$, $\theta = \frac{\pi}{3}$
3. $3 + k - 2 = 0$ gives $k = -1$
4. $\boldsymbol{a} \times \boldsymbol{b} = (3 - 2,\ 1 - 3,\ 2 - 1) = (1, -2, 1)$ (orthogonal to both by Theorem 1.5 (1)). Dividing by the length $\sqrt{6}$ gives $\pm\frac{1}{\sqrt{6}}(1, -2, 1)$
5. Adding $\lvert\boldsymbol{a} \pm \boldsymbol{b}\rvert^2 = \lvert\boldsymbol{a}\rvert^2 \pm 2\,\boldsymbol{a} \cdot \boldsymbol{b} + \lvert\boldsymbol{b}\rvert^2$, the terms $\pm 2\,\boldsymbol{a} \cdot \boldsymbol{b}$ cancel and leave $2(\lvert\boldsymbol{a}\rvert^2 + \lvert\boldsymbol{b}\rvert^2)$
6. Apply Cauchy–Schwarz to $\boldsymbol{a} = (1, \dots, 1)$ and $\boldsymbol{x} = (x_1, \dots, x_n)$: $(\boldsymbol{a} \cdot \boldsymbol{x})^2 \le \lvert\boldsymbol{a}\rvert^2\lvert\boldsymbol{x}\rvert^2 = n\sum x_i^2$. Equality holds when $\boldsymbol{x}$ is a real multiple of $\boldsymbol{a}$, that is, when $x_1 = \cdots = x_n$
