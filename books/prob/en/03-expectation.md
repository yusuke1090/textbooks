# 3. Expectation

## Expectation and distribution

**Definition** For $X \ge 0$ or $X \in L^1(P)$, $E[X] = \int X\,dP$ is the **expectation**. We also write $E[X; A] = E[X1_A]$.

By the change of variables for image measures (Measure Theory, Theorem 6.7) and densities (Measure Theory, Theorem 6.8), expectations can be computed from the distribution alone:

$$E[g(X)] = \int g\,dP_X = \begin{cases}\sum_k g(x_k)P(X = x_k) & \text{(discrete)}\\[4pt] \int g(x)f(x)\,dx & \text{(density } f\text{)}\end{cases}$$

For $X \in L^2$, the **variance** is $\mathrm{Var}\,X = E[(X - E X)^2] = E[X^2] - (E X)^2$. For probability measures $L^2 \subset L^1$ (exercises of Chapter 9 of Measure Theory).

> **Proposition 3.1** For $X \ge 0$, $E[X] = \int_0^\infty P(X > t)\,dt$. If $X$ takes nonnegative integer values, $E[X] = \sum_{n \ge 1}P(X \ge n)$.

**Proof** The first part is Measure Theory, Corollary 8.6. For the second, $P(X > t) = P(X \ge n)$ for $t \in [n - 1, n)$. ∎

### Example 3-1

The number $X$ of trials with success probability $p$ until the first success (geometric distribution) has $P(X \ge n) = (1 - p)^{n-1}$, so $E[X] = \sum_{n \ge 1}(1 - p)^{n-1} = \frac{1}{p}$.

## Inequalities

> **Theorem 3.2** (1) (Markov) For $t > 0$, $P(\lvert X\rvert \ge t) \le \frac{E\lvert X\rvert}{t}$
> (2) (Chebyshev) For $X \in L^2$ and $t > 0$, $P(\lvert X - E X\rvert \ge t) \le \frac{\mathrm{Var}\,X}{t^2}$

**Proof** (1) is Measure Theory, Proposition 6.4. For (2) apply (1) to $(X - E X)^2$ and $t^2$. ∎

> **Theorem 3.3** (Jensen's inequality) If $\varphi: \mathbb{R} \to \mathbb{R}$ is convex and $X$, $\varphi(X)$ are integrable, then $\varphi(E X) \le E\varphi(X)$.

**Proof** A convex function has a right derivative $c = \varphi'_+(m)$ at every point, and the supporting line at $m = E X$ satisfies $\varphi(x) \ge \varphi(m) + c(x - m)$. Put $x = X$ and take expectations: $E\varphi(X) \ge \varphi(m)$. ∎

With $\varphi(x) = \lvert x\rvert$, $\lvert E X\rvert \le E\lvert X\rvert$; with $\varphi(x) = x^2$, $(E X)^2 \le E[X^2]$; with $\varphi(x) = \lvert x\rvert^{r/p}$, $\lVert X\rVert_p \le \lVert X\rVert_r$ ($p \le r$).

Cauchy–Schwarz (Measure Theory, Theorem 9.1) gives $\lvert\mathrm{Cov}(X, Y)\rvert \le \sqrt{\mathrm{Var}\,X\,\mathrm{Var}\,Y}$, where $\mathrm{Cov}(X, Y) = E[(X - E X)(Y - E Y)]$, so the **correlation coefficient** $\rho = \frac{\mathrm{Cov}(X, Y)}{\sqrt{\mathrm{Var}\,X\,\mathrm{Var}\,Y}}$ satisfies $-1 \le \rho \le 1$.

## Moment generating functions

**Definition** $M(t) = E[e^{tX}]$ is the **moment generating function**.

> **Theorem 3.4** Suppose $M(t) < \infty$ for $\lvert t\rvert < \delta$, for some $\delta > 0$. Then all moments of $X$ are finite, and for $\lvert t\rvert < \delta$
> $$M(t) = \sum_{k=0}^{\infty}\frac{t^k}{k!}E[X^k], \qquad M^{(k)}(0) = E[X^k]$$

**Proof** Since $e^{\lvert tx\rvert} \le e^{tx} + e^{-tx}$, $E[e^{\lvert tX\rvert}] < \infty$ for $\lvert t\rvert < \delta$. $\sum_k\frac{\lvert tX\rvert^k}{k!} = e^{\lvert tX\rvert}$ is integrable, so termwise integration (Measure Theory, Corollary 7.4) gives $M(t) = \sum_k\frac{t^k}{k!}E[X^k]$. Each term gives $E\lvert X\rvert^k \le \frac{k!}{\lvert t\rvert^k}E[e^{\lvert tX\rvert}] < \infty$. A power series converging for $\lvert t\rvert < \delta$ can be differentiated termwise, so $M^{(k)}(0) = E[X^k]$. ∎

### Example 3-2

- Poisson distribution $P(X = n) = e^{-\lambda}\frac{\lambda^n}{n!}$: $M(t) = \sum_n e^{-\lambda}\frac{(\lambda e^t)^n}{n!} = e^{\lambda(e^t - 1)}$. From $M'(0) = \lambda$ and $M''(0) = \lambda^2 + \lambda$, $E X = \mathrm{Var}\,X = \lambda$
- Standard normal: completing the square, $tx - \frac{x^2}{2} = -\frac{(x - t)^2}{2} + \frac{t^2}{2}$, so $M(t) = e^{t^2/2} = \sum_k\frac{t^{2k}}{2^kk!}$. Comparing coefficients, $E[X^{2k}] = \frac{(2k)!}{2^kk!}$, and odd moments are $0$. $E[X^4] = 3$

## Exercises

```quiz
Q: What is the expectation of the exponential distribution with density $2e^{-2x}$ ($x > 0$)?
A: 0.5 | 1/2
E: By Proposition 3.1, $\int_0^\infty e^{-2t}dt$.

Q: What is the variance of the Poisson distribution with parameter $3$?
A: 3

Q: For the standard normal distribution, what is $E[X^4]$?
A: 3

Q: What upper bound does Chebyshev's inequality give for $P(\lvert X - \mu\rvert \ge 2\sigma)$?
A: 0.25 | 1/4

Q: What is the expectation of the geometric distribution with success probability $0.25$?
A: 4
```

```proof
Q: For $X \in L^2$, show that $\mathrm{Var}\,X = 0$ is equivalent to "$X$ is a.s. constant".
---
If $X = c$ a.s., then $E X = c$ and $\mathrm{Var}\,X = 0$. Conversely, if $E[(X - E X)^2] = 0$, then by Measure Theory, Proposition 6.4 (2), $(X - E X)^2 = 0$ a.s., that is, $X = E X$ a.s.
```

```proof
Q: Show that if $X \ge 0$ and $0 < E[X^2] < \infty$, then $P(X > 0) \ge \frac{(E X)^2}{E[X^2]}$.
---
Apply Cauchy–Schwarz to $X = X1_{\{X > 0\}}$:

$$E X = E[X1_{\{X > 0\}}] \le \sqrt{E[X^2]}\sqrt{P(X > 0)}$$

Square both sides and divide by $E[X^2]$.
```

```proof
Q: Show that if $X$ is integrable, then $\lim_{t \to \infty}tP(\lvert X\rvert > t) = 0$. Does the converse hold?
---
$tP(\lvert X\rvert > t) \le E[\lvert X\rvert; \lvert X\rvert > t]$. Since $\lvert X\rvert1_{\{\lvert X\rvert > t\}} \to 0$ ($\lvert X\rvert < \infty$ a.s.) and it is bounded by $\lvert X\rvert$, dominated convergence gives the limit $0$. The converse fails: with $P(X > t) = \frac{1}{t\log t}$ ($t \ge e$), $tP(X > t) \to 0$, but by Proposition 3.1, $E X \ge \int_e^\infty\frac{dt}{t\log t} = \infty$.
```
