# 7. Characteristic functions

We map distributions to functions by the Fourier transform. Independent sums become **products** and convergence in distribution becomes **pointwise convergence**, which makes this the tool for the central limit theorem.

## Definition and examples

**Definition** $\varphi_X(t) = E[e^{itX}] = E[\cos tX] + iE[\sin tX]$ ($t \in \mathbb{R}$) is the **characteristic function**. A complex-valued integral is the integral of the real and imaginary parts.

The integrand has absolute value $1$, so every distribution has one. Its properties:

- $\varphi(0) = 1$, $\lvert\varphi(t)\rvert \le 1$, $\varphi(-t) = \overline{\varphi(t)}$
- uniformly continuous: $\lvert\varphi(t + h) - \varphi(t)\rvert \le E\lvert e^{ihX} - 1\rvert \to 0$ as $h \to 0$ (dominated convergence)
- $\varphi_{aX + b}(t) = e^{itb}\varphi_X(at)$
- if $X$ and $Y$ are independent, $\varphi_{X + Y} = \varphi_X\varphi_Y$ (Theorem 4.3 applied to real and imaginary parts)

### Example 7-1

- $P(X = \pm 1) = \frac{1}{2}$: $\varphi(t) = \cos t$
- Poisson distribution: $\varphi(t) = \sum_n e^{-\lambda}\frac{(\lambda e^{it})^n}{n!} = e^{\lambda(e^{it} - 1)}$
- uniform on $(-1, 1)$: $\varphi(t) = \frac{1}{2}\int_{-1}^{1}\cos tx\,dx = \frac{\sin t}{t}$
- density $e^{-x}$ ($x > 0$): $\varphi(t) = \int_0^\infty e^{(it - 1)x}dx = \frac{1}{1 - it}$

### Example 7-2

Let $\phi(x) = \frac{1}{\sqrt{2\pi}}e^{-x^2/2}$ be the standard normal density. The odd part vanishes, so $\varphi(t) = \int\cos(tx)\phi(x)\,dx$. Since $\lvert x\sin tx\,\phi(x)\rvert \le \lvert x\rvert\phi(x)$ is integrable, we may differentiate under the integral (Measure Theory, Theorem 7.5), and integrating by parts with $\phi'(x) = -x\phi(x)$ gives

$$\varphi'(t) = -\int x\sin(tx)\phi(x)\,dx = \int\sin(tx)\phi'(x)\,dx = -t\int\cos(tx)\phi(x)\,dx = -t\varphi(t)$$

With $\varphi(0) = 1$, $\varphi(t) = e^{-t^2/2}$. For $N(\mu, \sigma^2)$ it is $e^{i\mu t - \sigma^2t^2/2}$.

## Moments and Taylor expansion

> **Theorem 7.1** If $E\lvert X\rvert^n < \infty$, then $\varphi$ is $C^n$ and $\varphi^{(k)}(0) = i^kE[X^k]$ ($k \le n$).

**Proof** $\lvert\frac{\partial^k}{\partial t^k}e^{itx}\rvert = \lvert x\rvert^k$ is integrable, so apply Measure Theory, Theorem 7.5, $k$ times. Continuity follows by dominated convergence. ∎

> **Lemma 7.2** For real $x$ and $n \ge 1$
> $$\Big\lvert e^{ix} - \sum_{k=0}^{n}\frac{(ix)^k}{k!}\Big\rvert \le \min\Big(\frac{\lvert x\rvert^{n+1}}{(n + 1)!},\ \frac{2\lvert x\rvert^n}{n!}\Big)$$

**Proof** Call the quantity inside $R_n(x)$. Integration by parts and induction on $n$ give

$$R_n(x) = \frac{i^{n+1}}{n!}\int_0^x(x - s)^ne^{is}\,ds$$

(for $n = 0$ it is $i\int_0^x e^{is}ds = e^{ix} - 1$). Its absolute value is at most $\frac{1}{n!}\lvert\int_0^x\lvert x - s\rvert^nds\rvert = \frac{\lvert x\rvert^{n+1}}{(n+1)!}$. Also, from $R_n = R_{n-1} - \frac{(ix)^n}{n!}$ and $\frac{x^n}{n} = \int_0^x(x - s)^{n-1}ds$,

$$R_n(x) = \frac{i^n}{(n - 1)!}\int_0^x(x - s)^{n-1}(e^{is} - 1)\,ds$$

and $\lvert e^{is} - 1\rvert \le 2$ gives the bound $\frac{2\lvert x\rvert^n}{n!}$. ∎

For $n = 2$, if $E X = 0$ and $E[X^2] = \sigma^2$,

$$\Big\lvert\varphi(t) - \Big(1 - \frac{\sigma^2t^2}{2}\Big)\Big\rvert \le E\Big[\min\Big(\frac{\lvert tX\rvert^3}{6},\ \lvert tX\rvert^2\Big)\Big] \qquad (*)$$

This is the heart of the proof of the central limit theorem.

## The inversion formula and uniqueness

> **Theorem 7.3** (inversion formula) If $a < b$ and $P(X = a) = P(X = b) = 0$, then
> $$P(a < X < b) = \lim_{T \to \infty}\frac{1}{2\pi}\int_{-T}^{T}\frac{e^{-ita} - e^{-itb}}{it}\varphi(t)\,dt$$

**Proof** First we show $S(y) = \int_0^y\frac{\sin x}{x}dx \to \frac{\pi}{2}$ as $y \to \infty$. Using $\frac{1}{x} = \int_0^\infty e^{-xu}du$ and $\int_0^y\!\int_0^\infty\lvert\sin x\rvert e^{-xu}\,du\,dx = \int_0^y\frac{\lvert\sin x\rvert}{x}dx < \infty$, Fubini's theorem gives

$$S(y) = \int_0^\infty\Big(\int_0^y e^{-xu}\sin x\,dx\Big)du = \int_0^\infty\frac{1 - e^{-uy}(u\sin y + \cos y)}{1 + u^2}\,du$$

For $y \ge 1$ the integrand is bounded by $\frac{1 + (u + 1)e^{-u}}{1 + u^2} \le \frac{2}{1 + u^2}$, so dominated convergence gives $S(y) \to \int_0^\infty\frac{du}{1 + u^2} = \frac{\pi}{2}$. $S$ is odd and bounded.

Next, $\lvert\frac{e^{-ita} - e^{-itb}}{it}\rvert = \lvert\int_a^b e^{-itx}dx\rvert \le b - a$, so Fubini's theorem applies on $[-T, T] \times \Omega$. The $\frac{\cos}{t}$ part is odd and vanishes, and $\int_{-T}^{T}\frac{\sin ct}{t}dt = 2S(cT)$, so

$$\frac{1}{2\pi}\int_{-T}^{T}\frac{e^{-ita} - e^{-itb}}{it}\varphi(t)\,dt = E\Big[\frac{S(T(X - a)) - S(T(X - b))}{\pi}\Big]$$

As $T \to \infty$ the quantity inside tends to $1$ if $a < X < b$, to $\frac{1}{2}$ if $X = a$ or $b$, and to $0$ otherwise; it is bounded, so bounded convergence gives $P(a < X < b) + \frac{1}{2}P(X \in \{a, b\})$. ∎

> **Corollary 7.4** (uniqueness) If $\varphi_X = \varphi_Y$, then $X$ and $Y$ have the same distribution.

**Proof** For $a < b$ that are atoms of neither $X$ nor $Y$ (all but countably many points), $P(a < X < b) = P(a < Y < b)$. Letting $a \to -\infty$, $F_X(b) = F_Y(b)$ for such $b$, and by right-continuity for all $b$. ∎

For example, the sum of independent $N(0, a)$ and $N(0, b)$ has characteristic function $e^{-at^2/2}e^{-bt^2/2}$, so it is $N(0, a + b)$.

## Lévy's continuity theorem

> **Theorem 7.5** (Helly's selection theorem) Every sequence of distribution functions $F_n$ has a subsequence $F_{n_k}$ and a nondecreasing right-continuous $G$ with $0 \le G \le 1$ such that $F_{n_k}(x) \to G(x)$ at the continuity points of $G$.

**Proof** Enumerate the rationals and, by a diagonal argument, take a subsequence with $F_{n_k}(q) \to H(q)$ for every $q \in \mathbb{Q}$. $G(x) = \inf_{q > x}H(q)$ is nondecreasing and right-continuous. For a continuity point $x$ of $G$ and rationals $r < x < s$, $F_{n_k}(r) \le F_{n_k}(x) \le F_{n_k}(s)$ gives

$$G(r') \le H(r) \le \liminf F_{n_k}(x) \le \limsup F_{n_k}(x) \le H(s) \qquad (r' < r)$$

As $s \downarrow x$ the right end tends to $G(x)$, and as $r' \uparrow x$ the left end tends to $G(x-) = G(x)$. ∎

For $G$ to be a distribution function ($G(-\infty) = 0$, $G(\infty) = 1$), probability must not escape to infinity. $\{X_n\}$ is **tight** if for every $\varepsilon$ there is $M$ with $\sup_n P(\lvert X_n\rvert > M) < \varepsilon$. If so, $G \ge 1 - \varepsilon$ and $G \le \varepsilon$ at continuity points beyond $\pm M$, and $G$ is a distribution function.

> **Lemma 7.6** For $u > 0$, $P(\lvert X\rvert > \frac{2}{u}) \le \frac{1}{u}\int_{-u}^{u}(1 - \varphi(t))\,dt$.

**Proof** By Fubini's theorem the right side is $E[2 - \frac{2\sin uX}{uX}]$. Since $\lvert\frac{\sin y}{y}\rvert \le 1$, the quantity inside is nonnegative, and where $\lvert uX\rvert \ge 2$ it is at least $2 - \frac{2}{\lvert uX\rvert} \ge 1$. ∎

> **Theorem 7.7** (Lévy's continuity theorem) (1) If $X_n \to X$ in distribution, then $\varphi_n(t) \to \varphi(t)$ for all $t$. (2) If $\varphi_n(t) \to \varphi(t)$ for all $t$ and $\varphi$ is continuous at $0$, then $\varphi$ is the characteristic function of some $X$ and $X_n \to X$ in distribution.

**Proof** (1) $\cos tx$ and $\sin tx$ are bounded and continuous, so Theorem 5.3 applies. (2) Tightness: since $\lvert 1 - \varphi_n\rvert \le 2$, bounded convergence gives $\frac{1}{u}\int_{-u}^{u}(1 - \varphi_n) \to \frac{1}{u}\int_{-u}^{u}(1 - \varphi)$. As $\varphi(0) = 1$ and $\varphi$ is continuous at $0$, the right side is below $\varepsilon$ for small $u$. By Lemma 7.6, $P(\lvert X_n\rvert > \frac{2}{u}) < 2\varepsilon$ for large $n$; the finitely many remaining $n$ are handled by enlarging $M$.

By Helly's theorem and tightness, every subsequence has a further subsequence converging in distribution, and by (1) its limit has characteristic function $\varphi$. By Corollary 7.4 the limit distribution is unique (call it that of $X$). If $X_n \not\to X$, there would be a continuity point $x$ of $F$ and a subsequence with $\lvert F_{n_k}(x) - F(x)\rvert \ge \delta$, contradicting that a further subsequence converges to $X$ in distribution. ∎

## Exercises

```quiz
Q: If $P(X = \pm 1) = \frac{1}{2}$, what is $\varphi(\frac{\pi}{3})$?
A: 0.5 | 1/2

Q: If the characteristic function is $e^{-t^2}$, what is $E[X^2]$?
A: 2
E: By Theorem 7.1, $\varphi''(0) = -E[X^2]$, and $\varphi''(0) = -2$.

Q: The sum of independent Poisson variables with parameters $2$ and $3$ is Poisson with what parameter?
A: 5
E: $e^{2(e^{it} - 1)}e^{3(e^{it} - 1)} = e^{5(e^{it} - 1)}$, and Corollary 7.4.

Q: What is $\int_0^\infty\frac{\sin x}{x}dx$ ($\lim_{y \to \infty}S(y)$) (to 3 decimal places)?
A: 1.571 | π/2

Q: For the distribution with density $e^{-x}$ ($x > 0$), what is $\lvert\varphi(1)\rvert$ (to 3 decimal places)?
A: 0.707 | 1/√2
E: $\lvert\frac{1}{1 - i}\rvert = \frac{1}{\sqrt{2}}$.
```

```proof
Q: Show that $\varphi_X$ is real-valued if and only if $X$ and $-X$ have the same distribution.
---
$\varphi_{-X}(t) = \varphi_X(-t) = \overline{\varphi_X(t)}$. So $\varphi_X$ is real $\iff$ $\varphi_{-X} = \varphi_X$ $\iff$ (Corollary 7.4) $-X$ and $X$ have the same distribution.
```

```proof
Q: Show that if $\lvert\varphi(t_0)\rvert = 1$ for some $t_0 \ne 0$, then $X$ takes values a.s. in a lattice $\{a + \frac{2\pi}{t_0}k \mid k \in \mathbb{Z}\}$.
---
Write $\varphi(t_0) = e^{i\theta}$. Then $E[e^{i(t_0X - \theta)}] = 1$, and taking real parts, $E[1 - \cos(t_0X - \theta)] = 0$. The quantity inside is nonnegative, so $\cos(t_0X - \theta) = 1$ a.s., that is, $t_0X - \theta \in 2\pi\mathbb{Z}$. Take $a = \frac{\theta}{t_0}$.
```

```proof
Q: Show with characteristic functions that the binomial distribution $B(n, \frac{\lambda}{n})$ converges in distribution to the Poisson distribution with parameter $\lambda$.
---
$B(n, p)$ is a sum of $n$ independent Bernoulli variables, so $\varphi_n(t) = (1 + p(e^{it} - 1))^n = \big(1 + \frac{\lambda(e^{it} - 1)}{n}\big)^n$. For complex $z$, $(1 + \frac{z}{n})^n \to e^z$, so $\varphi_n(t) \to e^{\lambda(e^{it} - 1)}$. This is the Poisson characteristic function and is continuous, so Theorem 7.7 (2) applies.
```
