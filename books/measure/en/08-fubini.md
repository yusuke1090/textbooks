# 8. Product measures and Fubini's theorem

We build a measure on the plane from two measure spaces and derive **when a double integral may be computed as an iterated integral (one variable at a time)**. Throughout this chapter $(X, \mathcal{F}, \mu)$ and $(Y, \mathcal{G}, \nu)$ are σ-finite.

## Product σ-algebras and sections

**Definition** Sets $A \times B$ ($A \in \mathcal{F}$, $B \in \mathcal{G}$) are **measurable rectangles**; the σ-algebra they generate is written $\mathcal{F} \otimes \mathcal{G}$. Measurable rectangles form a π-system ($(A \times B) \cap (A' \times B') = (A \cap A') \times (B \cap B')$).

The **sections** of $E \subset X \times Y$ are $E_x = \{y \mid (x, y) \in E\}$ and $E^y = \{x \mid (x, y) \in E\}$.

> **Lemma 8.1** If $E \in \mathcal{F} \otimes \mathcal{G}$, then $E_x \in \mathcal{G}$ for all $x$ and $E^y \in \mathcal{F}$ for all $y$. If $f$ is $\mathcal{F} \otimes \mathcal{G}$-measurable, then $f(x, \cdot)$ is $\mathcal{G}$-measurable and $f(\cdot, y)$ is $\mathcal{F}$-measurable.

**Proof** The good sets principle. $\mathcal{D} = \{E \mid E_x \in \mathcal{G} \text{ for all } x\}$ contains the rectangles ($(A \times B)_x$ is $B$ or $\varnothing$), and sections commute with complements and countable unions ($(E^c)_x = (E_x)^c$, $(\bigcup E_n)_x = \bigcup(E_n)_x$), so it is a σ-algebra. Hence $\mathcal{D} \supset \mathcal{F} \otimes \mathcal{G}$. For functions, $\{f(x, \cdot) \in B\} = (f^{-1}(B))_x$. ∎

> **Lemma 8.2** If $E \in \mathcal{F} \otimes \mathcal{G}$, then $x \mapsto \nu(E_x)$ is $\mathcal{F}$-measurable, $y \mapsto \mu(E^y)$ is $\mathcal{G}$-measurable, and
> $$\int_X\nu(E_x)\,d\mu(x) = \int_Y\mu(E^y)\,d\nu(y)$$

**Proof** First let $\mu$, $\nu$ be finite, and let $\mathcal{D}$ be the set of $E$ for which the claim holds. For rectangles $\nu((A \times B)_x) = 1_A(x)\nu(B)$, and both sides are $\mu(A)\nu(B)$. $\mathcal{D}$ is a λ-system:

- $X \times Y \in \mathcal{D}$ (a rectangle)
- if $E \subset F$ are both in $\mathcal{D}$, then $\nu((F \setminus E)_x) = \nu(F_x) - \nu(E_x)$ (finite) is measurable, and the integrals subtract
- if $E_n \uparrow E$, then $\nu((E_n)_x) \uparrow \nu(E_x)$ is measurable, and the integrals follow by monotone convergence

By the π-λ theorem (Theorem 1.5), $\mathcal{D} \supset \mathcal{F} \otimes \mathcal{G}$. In the σ-finite case take $X_m \uparrow X$, $Y_m \uparrow Y$ of finite measure and apply this to the finite measures $\mu_m = \mu(\cdot \cap X_m)$, $\nu_m = \nu(\cdot \cap Y_m)$. Since $\nu_m(E_x) \uparrow \nu(E_x)$ the function is measurable, and by $\int g\,d\mu_m = \int g1_{X_m}\,d\mu$ (Theorem 6.8) and monotone convergence the identity survives as $m \to \infty$. ∎

> **Theorem 8.3** (product measure) There is a unique measure $\mu \times \nu$ on $\mathcal{F} \otimes \mathcal{G}$ with $(\mu \times \nu)(A \times B) = \mu(A)\nu(B)$, and
> $$(\mu \times \nu)(E) = \int_X\nu(E_x)\,d\mu(x) = \int_Y\mu(E^y)\,d\nu(y)$$

**Proof** Define it by the right side. If the $E_n$ are disjoint, so are the $(\bigcup E_n)_x = \bigcup(E_n)_x$, so countable additivity of $\nu$ and Corollary 6.3 (2) give countable additivity. The value on rectangles is as in the proof of Lemma 8.2. Uniqueness follows from Theorem 2.3, since rectangles form a π-system and $X_m \times Y_m \uparrow X \times Y$ have finite measure. ∎

On $\mathbb{R}^2$, $\mathcal{B}(\mathbb{R}) \otimes \mathcal{B}(\mathbb{R}) = \mathcal{B}(\mathbb{R}^2)$ (open sets are countable unions of open rectangles with rational endpoints). The completion of $\lambda \times \lambda$ is two-dimensional Lebesgue measure $\lambda^2$.

## Tonelli's theorem and Fubini's theorem

> **Theorem 8.4** (Tonelli's theorem) If $f \ge 0$ is $\mathcal{F} \otimes \mathcal{G}$-measurable, then $x \mapsto \int_Y f(x, y)\,d\nu(y)$ is $\mathcal{F}$-measurable, $y \mapsto \int_X f(x, y)\,d\mu(x)$ is $\mathcal{G}$-measurable, and
> $$\int_{X \times Y}f\,d(\mu \times \nu) = \int_X\Big(\int_Y f(x, y)\,d\nu(y)\Big)d\mu(x) = \int_Y\Big(\int_X f(x, y)\,d\mu(x)\Big)d\nu(y)$$

**Proof** For $f = 1_E$, $\int_Y 1_E(x, y)\,d\nu(y) = \nu(E_x)$, so this is exactly Lemma 8.2 and Theorem 8.3. Simple functions follow by linearity. For general $f$ take simple $\varphi_n \uparrow f$ (Theorem 5.5); for each $x$ the inner integrals increase by monotone convergence, so the limit is measurable, and monotone convergence once more handles the outer integral. ∎

> **Theorem 8.5** (Fubini's theorem) If $f \in L^1(\mu \times \nu)$, then $f(x, \cdot) \in L^1(\nu)$ for a.e. $x$, the function $x \mapsto \int_Y f(x, y)\,d\nu(y)$ (defined a.e.) is in $L^1(\mu)$, and the identity of Theorem 8.4 holds. The same holds in $y$.

**Proof** Tonelli's theorem for $\lvert f\rvert$ gives $\int_X\big(\int_Y\lvert f(x, y)\rvert\,d\nu\big)d\mu = \int\lvert f\rvert < \infty$, so the inner integral is finite a.e. (Proposition 6.4). On the null set $N$ where it is infinite, set it to $0$. Tonelli's theorem for $f^+$ and $f^-$ gives only finite values, and subtracting yields the identity. ∎

The usage is fixed: **first compute $\int\!\!\int\lvert f\rvert$ in either order by Tonelli's theorem; if it is finite, swap the order by Fubini's theorem**.

### Example 8-1

Without integrability the value can depend on the order. On $(0, 1]^2$ let $f(x, y) = \frac{x^2 - y^2}{(x^2 + y^2)^2}$. Since $\frac{\partial}{\partial y}\frac{y}{x^2 + y^2} = \frac{x^2 - y^2}{(x^2 + y^2)^2}$,

$$\int_0^1\Big(\int_0^1 f(x, y)\,dy\Big)dx = \int_0^1\frac{dx}{1 + x^2} = \frac{\pi}{4}$$

As $f(y, x) = -f(x, y)$, the other order gives $-\frac{\pi}{4}$. By Fubini's theorem, $\int\!\!\int\lvert f\rvert = \infty$.

### Example 8-2

We compute the Gaussian integral $I = \int_0^\infty e^{-x^2}dx$ without polar coordinates.

$$I^2 = \int_0^\infty\Big(\int_0^\infty e^{-(x^2 + y^2)}dy\Big)dx$$

Fix $x > 0$ and substitute $y = xs$ ($dy = x\,ds$); the inner integral becomes $\int_0^\infty xe^{-x^2(1 + s^2)}ds$. The integrand is nonnegative, so Tonelli's theorem lets us swap the order:

$$I^2 = \int_0^\infty\Big(\int_0^\infty xe^{-x^2(1 + s^2)}dx\Big)ds = \int_0^\infty\frac{ds}{2(1 + s^2)} = \frac{\pi}{4}$$

Hence $I = \frac{\sqrt{\pi}}{2}$ and $\int_{-\infty}^\infty e^{-x^2/2}dx = \sqrt{2\pi}$. This is where the constant in the normal density comes from.

## The layer cake formula

> **Corollary 8.6** If $\mu$ is σ-finite and $f \ge 0$ is measurable, then
> $$\int f\,d\mu = \int_0^\infty\mu(f > t)\,dt$$

**Proof** $f(x) = \int_0^\infty 1_{\{t < f(x)\}}\,dt$. The set $E = \{(x, t) \mid t < f(x)\} = \bigcup_{q \in \mathbb{Q}_{>0}}\{f > q\} \times [0, q)$ is $\mathcal{F} \otimes \mathcal{B}$-measurable, so by Tonelli's theorem (Lebesgue measure on $[0, \infty)$ is σ-finite) we may swap the order, and $E^t = \{f > t\}$ gives the right side. ∎

In probability, for $X \ge 0$, $E[X] = \int_0^\infty P(X > t)\,dt$.

## Exercises

```quiz
Q: What is $\int_0^1\big(\int_0^x dy\big)dx$?
A: 0.5 | 1/2

Q: What is $\int_{[0, 1]^2}xy\,d\lambda^2$?
A: 0.25 | 1/4

Q: What is $\int_0^\infty e^{-x^2}dx$ (to 3 decimal places)?
A: 0.886 | √π/2

Q: What is $\int_0^1\big(\int_0^1 f(x, y)\,dy\big)dx$ in Example 8-1 (to 3 decimal places)?
A: 0.785 | π/4

Q: If $f \ge 0$ and $\mu(f > t) = e^{-2t}$ ($t \ge 0$), what is $\int f\,d\mu$?
A: 0.5 | 1/2
E: By Corollary 8.6, $\int_0^\infty e^{-2t}dt$.
```

```proof
Q: Show that if $\mu$ is σ-finite and $0 < p < \infty$, then $\displaystyle\int\lvert f\rvert^p\,d\mu = p\int_0^\infty t^{p-1}\mu(\lvert f\rvert > t)\,dt$.
---
$\lvert f(x)\rvert^p = \int_0^{\lvert f(x)\rvert}pt^{p-1}dt = \int_0^\infty pt^{p-1}1_{\{t < \lvert f(x)\rvert\}}\,dt$. As in the proof of Corollary 8.6, $\{(x, t) \mid t < \lvert f(x)\rvert\}$ is measurable, and the integrand is nonnegative, so Tonelli's theorem lets us swap the order:

$$\int\lvert f\rvert^p\,d\mu = \int_0^\infty pt^{p-1}\mu(\lvert f\rvert > t)\,dt$$
```

```proof
Q: On $[0, 1]$ let $\lambda$ be Lebesgue measure, $c$ counting measure and $D = \{(x, x)\}$ the diagonal. Show $\int\big(\int 1_D\,dc(y)\big)d\lambda(x) \ne \int\big(\int 1_D\,d\lambda(x)\big)dc(y)$, and say which hypothesis of Tonelli's theorem fails.
---
$D$ is closed, so it is in $\mathcal{B} \otimes \mathcal{B}$ and hence in $\mathcal{B} \otimes 2^{[0,1]}$. $D_x = \{x\}$, so $c(D_x) = 1$ and the left side is $\int 1\,d\lambda = 1$. $D^y = \{y\}$, so $\lambda(D^y) = 0$ and the right side is $0$. Since $[0, 1]$ is uncountable, $c$ is not σ-finite (sets of finite measure are finite, and a countable union of them is countable).
```

```proof
Q: For Borel measurable $f, g \in L^1(\mathbb{R})$, show that $(f * g)(x) = \int f(x - y)g(y)\,dy$ is defined for a.e. $x$ and $\lVert f * g\rVert_1 \le \lVert f\rVert_1\lVert g\rVert_1$.
---
$(x, y) \mapsto x - y$ is continuous, so $(x, y) \mapsto f(x - y)g(y)$ is $\mathcal{B}(\mathbb{R}^2)$-measurable. By Tonelli's theorem and translation invariance (Proposition 4.3, Theorem 6.7)

$$\int\!\!\int\lvert f(x - y)g(y)\rvert\,dx\,dy = \int\Big(\int\lvert f(x - y)\rvert\,dx\Big)\lvert g(y)\rvert\,dy = \lVert f\rVert_1\lVert g\rVert_1 < \infty$$

By Fubini's theorem, $y \mapsto f(x - y)g(y)$ is integrable for a.e. $x$, and $\int\lvert f * g\rvert\,dx \le \int\!\!\int\lvert f(x - y)g(y)\rvert\,dy\,dx = \lVert f\rVert_1\lVert g\rVert_1$.
```
