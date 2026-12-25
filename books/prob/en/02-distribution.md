# 2. Random variables and distributions

## Random variables and distribution functions

**Definition** A measurable function $X: \Omega \to \mathbb{R}$ is a **random variable**; the image measure $P_X = P \circ X^{-1}$ ($P_X(B) = P(X \in B)$) is its **distribution**, and $F(x) = P(X \le x)$ its **distribution function**.

> **Theorem 2.1** A distribution function $F$ is (1) nondecreasing, (2) right-continuous, and (3) satisfies $F(-\infty) = 0$, $F(\infty) = 1$; and $P(X = x) = F(x) - F(x-)$. Conversely, every $F$ with (1)–(3) is the distribution function of some random variable, and the distribution is determined by $F$.

**Proof** (1) is monotonicity; (2) follows from $\{X \le x + \frac{1}{n}\} \downarrow \{X \le x\}$ and continuity from above; (3) from $\{X \le -n\} \downarrow \varnothing$ and $\{X \le n\} \uparrow \Omega$. From $\{X < x\} = \bigcup_n\{X \le x - \frac{1}{n}\}$, $P(X < x) = F(x-)$. That $F$ determines the distribution is Measure Theory, Corollary 2.4. Existence is Measure Theory, Theorem 4.2 (take the Lebesgue–Stieltjes measure $\mu_F$ and $X(\omega) = \omega$), or Theorem 2.2 below. ∎

There are three typical kinds of distributions.

- **Discrete**: there is a countable set $\{x_k\}$ with $\sum_k P(X = x_k) = 1$
- **With a density**: if $P_X \ll \lambda$, the Radon–Nikodym theorem (Measure Theory, Theorem 10.1) gives $f = \frac{dP_X}{d\lambda}$ with $P(X \in B) = \int_B f(x)\,dx$
- **Singular continuous**: $F$ is continuous but $P_X \perp \lambda$ (a distribution on the Cantor set, Measure Theory, Example 4-1)

By the Lebesgue decomposition (Measure Theory, Theorem 10.2), every distribution is a sum of these three.

## The quantile transform

**Definition** The **generalized inverse** of $F$ is $F^{-1}(u) = \inf\{x \mid F(x) \ge u\}$ ($0 < u < 1$).

> **Theorem 2.2** If $U$ is uniform on $(0, 1)$, then $X = F^{-1}(U)$ has distribution function $F$.

**Proof** First we show, for $0 < u < 1$,

$$F^{-1}(u) \le x \iff u \le F(x)$$

⇐: if $u \le F(x)$, then $x$ lies in the set $\{y \mid F(y) \ge u\}$, so its infimum is at most $x$. ⇒: by monotonicity of $F$ that set is an interval extending to the right, and by right-continuity it contains its left end $F^{-1}(u)$. So $F(F^{-1}(u)) \ge u$, and $x \ge F^{-1}(u)$ gives $F(x) \ge u$. Hence

$$P(F^{-1}(U) \le x) = P(U \le F(x)) = F(x)$$

∎

So a random variable with any distribution can be built on $([0, 1], \mathcal{B}, \lambda)$. For the exponential distribution $F(x) = 1 - e^{-x}$ ($x \ge 0$), for example, $F^{-1}(u) = -\log(1 - u)$.

## Transforming densities

> **Theorem 2.3** Let $X$ have density $f$ with $P(X \in (a, b)) = 1$, and let $g: (a, b) \to \mathbb{R}$ be $C^1$ with $g' \ne 0$. Then $Y = g(X)$ has density, on the range of $g$,
> $$f_Y(y) = f(g^{-1}(y))\,\big\lvert(g^{-1})'(y)\big\rvert$$

**Proof** Let $J = g((a, b))$ and $\psi = g^{-1}: J \to (a, b)$. We show, for nonnegative Borel $h$,

$$\int_a^b h(x)\,dx = \int_J h(\psi(y))\lvert\psi'(y)\rvert\,dy \qquad (*)$$

For $h = 1_{(s, t]}$, the right side is the integral of $\lvert\psi'\rvert$ over the interval of $y$ with $\psi(y) \in (s, t]$, which is $t - s$ by the fundamental theorem of calculus. For $h = 1_E$ both sides are measures in $E$ that agree and are finite on intervals (a π-system), so they agree on Borel sets (Measure Theory, Theorem 2.3). Simple functions follow by linearity and general $h$ by monotone convergence. Applying $(*)$ to $h = f1_{g^{-1}(B)}$,

$$P(Y \in B) = \int_{g^{-1}(B)}f(x)\,dx = \int_B f(\psi(y))\lvert\psi'(y)\rvert\,dy$$

∎

### Example 2-1

When $g$ is not monotone, work directly with the distribution function. Let $X$ be standard normal (density $\varphi(x) = \frac{1}{\sqrt{2\pi}}e^{-x^2/2}$, distribution function $\Phi$) and $Y = X^2$. For $y > 0$

$$P(Y \le y) = P(-\sqrt{y} \le X \le \sqrt{y}) = 2\Phi(\sqrt{y}) - 1$$

$\varphi$ is continuous, so we can differentiate: $f_Y(y) = \frac{\varphi(\sqrt{y})}{\sqrt{y}} = \frac{1}{\sqrt{2\pi y}}e^{-y/2}$. This is the $\chi^2$ distribution with one degree of freedom.

## Random vectors

A measurable map $X = (X_1, \dots, X_d): \Omega \to \mathbb{R}^d$ is a **random vector**; $P_X$ is the **joint distribution** and the $P_{X_i}$ are the **marginal distributions**. If there is a joint density $f(x, y)$, Tonelli's theorem (Measure Theory, Theorem 8.4) gives

$$P(X \in A) = P((X, Y) \in A \times \mathbb{R}) = \int_A\Big(\int f(x, y)\,dy\Big)dx$$

so $X$ has density $f_X(x) = \int f(x, y)\,dy$.

## Exercises

```quiz
Q: If $F(x) = 0$ ($x < 0$), $\frac{1}{2}$ ($0 \le x < 1$), $1$ ($x \ge 1$), what is $P(X = 1)$?
A: 0.5 | 1/2

Q: For the exponential distribution $F(x) = 1 - e^{-x}$, what is $F^{-1}(0.5)$ (to 3 decimal places)?
A: 0.693 | log 2
E: $-\log(1 - 0.5) = \log 2$.

Q: If $X$ is uniform on $(0, 1)$ and $Y = 2X + 1$, what is the density of $Y$ at $y = 2$?
A: 0.5 | 1/2

Q: If $X$ is uniform on $(0, 1)$ and $Y = -\log X$, what is $P(Y > 2)$ (to 3 decimal places)?
A: 0.135
E: $P(X < e^{-2}) = e^{-2}$.

Q: If the joint density is $f(x, y) = 2$ on $0 < y < x < 1$, what is the density of $X$ at $x = 0.5$?
A: 1
E: $\int_0^x 2\,dy = 2x$.
```

```proof
Q: Show that a distribution function has at most countably many discontinuities.
---
Since the jumps sum to at most $1$, fewer than $n$ points have a jump $F(x) - F(x-)$ larger than $\frac{1}{n}$. The set of discontinuities is the union of these over $n$, so it is countable.
```

```proof
Q: Show that if $F$ is continuous, then $F(X)$ is uniform on $(0, 1)$.
---
Take $0 < u < 1$. The set $\{x \mid F(x) = u\}$ is nonempty by the intermediate value theorem, closed by continuity, and bounded above since $F(\infty) = 1 > u$, so it has a maximum $x_u$. Since $F$ is monotone,

$$F(x) \le u \iff x \le x_u$$

(if $x > x_u$ then $F(x) \ge u$ and $F(x) \ne u$, so $F(x) > u$). Hence $P(F(X) \le u) = P(X \le x_u) = F(x_u) = u$.
```

```proof
Q: Show that if $U$ is uniform on $(-\frac{\pi}{2}, \frac{\pi}{2})$, then $\tan U$ has density $\frac{1}{\pi(1 + y^2)}$.
---
$g = \tan$ is $C^1$ on $(-\frac{\pi}{2}, \frac{\pi}{2})$ with $g' > 0$ and range $\mathbb{R}$. $g^{-1} = \arctan$ and $(g^{-1})'(y) = \frac{1}{1 + y^2}$. By Theorem 2.3 the density is $\frac{1}{\pi} \cdot \frac{1}{1 + y^2}$ (the Cauchy distribution).
```
