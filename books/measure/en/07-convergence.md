# 7. Fatou's lemma and the dominated convergence theorem

Monotone convergence only applies to increasing sequences. Here we derive conditions for interchanging limits and integrals for sequences that are not monotone. The key is **Fatou's lemma**, from which the **dominated convergence theorem** follows.

## Fatou's lemma

> **Theorem 7.1** (Fatou's lemma) For measurable $f_n \ge 0$
> $$\int\liminf_{n \to \infty}f_n\,d\mu \le \liminf_{n \to \infty}\int f_n\,d\mu$$

**Proof** Put $g_k = \inf_{n \ge k}f_n$. Then $g_k$ is measurable (Theorem 5.4) and $0 \le g_k \uparrow \liminf f_n$. For $n \ge k$, $g_k \le f_n$, so $\int g_k \le \inf_{n \ge k}\int f_n$. By monotone convergence (Theorem 6.2)

$$\int\liminf_n f_n = \lim_k\int g_k \le \lim_k\inf_{n \ge k}\int f_n = \liminf_n\int f_n$$

∎

Examples where equality fails: $f_n = n\,1_{(0, 1/n)}$ tends to $0$ pointwise, but $\int f_n = 1$. The "mass" of the integral concentrates at a point and disappears. With $f_n = 1_{[n, n+1]}$ the mass escapes to infinity.

## The dominated convergence theorem

> **Theorem 7.2** (dominated convergence theorem) If measurable $f_n$ converge a.e. to $f$ and there is $g \in L^1$ with $\lvert f_n\rvert \le g$ a.e. for every $n$, then $f \in L^1$ and
> $$\int\lvert f_n - f\rvert\,d\mu \to 0, \qquad \int f_n\,d\mu \to \int f\,d\mu$$

**Proof** There are countably many exceptional null sets, so changing $f_n$, $f$ to $0$ on their union (a null set) does not change the integrals (Proposition 6.4). So we may assume pointwise convergence and $\lvert f_n\rvert \le g$; then $\lvert f\rvert \le g$ gives $f \in L^1$. Apply Fatou's lemma to $2g - \lvert f_n - f\rvert \ge 0$; since $\lvert f_n - f\rvert \to 0$,

$$\int 2g = \int\liminf_n\big(2g - \lvert f_n - f\rvert\big) \le \liminf_n\int\big(2g - \lvert f_n - f\rvert\big) = \int 2g - \limsup_n\int\lvert f_n - f\rvert$$

Subtracting $\int 2g < \infty$ from both sides gives $\limsup\int\lvert f_n - f\rvert \le 0$. Finally $\left\lvert\int f_n - \int f\right\rvert \le \int\lvert f_n - f\rvert$ (Theorem 6.5). ∎

The role of the **dominating function** $g$ is to stop mass from concentrating or escaping, as in the examples above. For $f_n = n\,1_{(0, 1/n)}$, $\sup_n f_n$ is about $\frac{1}{x}$, which is not integrable.

> **Corollary 7.3** (bounded convergence theorem) If $\mu(X) < \infty$, $\lvert f_n\rvert \le M$ and $f_n \to f$ a.e., then $\int f_n \to \int f$.

**Proof** The constant $g = M$ is integrable. ∎

> **Corollary 7.4** If measurable $f_n$ satisfy $\sum_n\int\lvert f_n\rvert < \infty$, then $\sum_n f_n$ converges absolutely a.e., is integrable, and $\int\sum_n f_n = \sum_n\int f_n$.

**Proof** $G = \sum_n\lvert f_n\rvert$ has $\int G = \sum_n\int\lvert f_n\rvert < \infty$ by Corollary 6.3 (2), so $G < \infty$ a.e. (Proposition 6.4). There the series converges absolutely and the partial sums are bounded by $G$. Apply dominated convergence to the partial sums. ∎

### Example 7-1

We find $\displaystyle\lim_{n \to \infty}\int_0^n\Big(1 - \frac{x}{n}\Big)^n dx$. With $f_n = (1 - \frac{x}{n})^n 1_{[0, n]}$, $\log(1 - u) \le -u$ gives

$$0 \le f_n(x) \le e^{-x}, \qquad f_n(x) \to e^{-x}$$

$e^{-x}$ is integrable on $[0, \infty)$ (integral 1), so by dominated convergence the limit is $\int_0^\infty e^{-x}\,dx = 1$. Direct computation agrees: $\int_0^n(1 - \frac{x}{n})^n dx = \frac{n}{n + 1} \to 1$.

## Integrals depending on a parameter

> **Theorem 7.5** Let $I \subset \mathbb{R}$ be an open interval and $f: X \times I \to \mathbb{R}$ with $f(\cdot, t) \in L^1$ for each $t$, and put $F(t) = \int f(x, t)\,d\mu(x)$.
> (1) If $t \mapsto f(x, t)$ is continuous at $t_0$ for a.e. $x$ and there is $g \in L^1$ with $\lvert f(x, t)\rvert \le g(x)$ for all $t$, then $F$ is continuous at $t_0$.
> (2) If $\frac{\partial f}{\partial t}(x, t)$ exists for all $x$, $t$ and there is $g \in L^1$ with $\left\lvert\frac{\partial f}{\partial t}(x, t)\right\rvert \le g(x)$, then $F$ is differentiable and
> $$F'(t) = \int\frac{\partial f}{\partial t}(x, t)\,d\mu(x)$$

**Proof** (1) For $t_n \to t_0$, $f(x, t_n) \to f(x, t_0)$ a.e., bounded by $g$, so dominated convergence gives $F(t_n) \to F(t_0)$. (2) Take $t_n \to t$ ($t_n \ne t$) and

$$h_n(x) = \frac{f(x, t_n) - f(x, t)}{t_n - t} \to \frac{\partial f}{\partial t}(x, t)$$

$\frac{\partial f}{\partial t}(\cdot, t)$ is measurable as the limit of the measurable $h_n$. By the mean value theorem $h_n(x) = \frac{\partial f}{\partial t}(x, \xi)$ ($\xi$ between $t$ and $t_n$), so $\lvert h_n\rvert \le g$. Dominated convergence gives $\frac{F(t_n) - F(t)}{t_n - t} = \int h_n \to \int\frac{\partial f}{\partial t}(x, t)\,d\mu$. ∎

### Example 7-2

For $t > 0$, $\int_0^\infty e^{-tx}\,dx = \frac{1}{t}$. Differentiating $n$ times in $t$,

$$\int_0^\infty x^n e^{-tx}\,dx = \frac{n!}{t^{n+1}}$$

For $t \in (a, \infty)$ ($a > 0$), $\left\lvert\frac{\partial^k}{\partial t^k}e^{-tx}\right\rvert = x^k e^{-tx} \le x^k e^{-ax}$ is integrable, so Theorem 7.5 (2) applies for $k = 1, \dots, n$ in turn. Setting $t = 1$,

$$\Gamma(n + 1) = \int_0^\infty x^n e^{-x}\,dx = n!$$

## Exercises

```quiz
Q: What is $\displaystyle\lim_{n \to \infty}\int_0^\infty\frac{n}{1 + n^2x^2}\,dx$ (to 3 decimal places)?
A: 1.571 | π/2
E: With $y = nx$, for every $n$ it is $\int_0^\infty\frac{dy}{1 + y^2} = \frac{\pi}{2}$. The pointwise limit is $0$ (for $x > 0$), so limit and integral cannot be interchanged.

Q: For $f_n = 1_{[n, n+1]}$, what is $\int\liminf_n f_n\,d\lambda$?
A: 0
E: $\liminf f_n = 0$, but $\liminf\int f_n = 1$: an example where Fatou's inequality is strict.

Q: What is $\int_0^\infty x^3e^{-x}\,dx$?
A: 6

Q: What is $\displaystyle\lim_{n \to \infty}\int_0^n\Big(1 - \frac{x}{n}\Big)^n x\,dx$?
A: 1
E: As in Example 7-1 it is dominated by $x e^{-x}$, and $\int_0^\infty xe^{-x}\,dx = 1$.

Q: For $F(t) = \int_0^1 e^{tx}\,dx$, what is $F'(0)$?
A: 0.5 | 1/2
E: By Theorem 7.5 (2), $F'(0) = \int_0^1 x\,dx$.
```

```proof
Q: Show that $\displaystyle\lim_{n \to \infty}\int_0^\infty\Big(1 + \frac{x}{n}\Big)^{-n}\sin\frac{x}{n}\,dx = 0$.
---
For $n \ge 2$, the first three terms of the binomial expansion give

$$\Big(1 + \frac{x}{n}\Big)^n \ge 1 + x + \frac{n - 1}{2n}x^2 \ge 1 + \frac{x^2}{4}$$

so the absolute value of the integrand is at most $\frac{1}{1 + x^2/4}$, which is integrable (integral $\pi$). Pointwise $\sin\frac{x}{n} \to 0$, so by dominated convergence the limit is $0$.
```

```proof
Q: For measurable $f_n$ and $g \in L^1$ with $f_n \le g$ for all $n$, show $\displaystyle\limsup_n\int f_n \le \int\limsup_n f_n$ (the right side may be $-\infty$).
---
Since $f_n^+ \le g^+$, $\int f_n$ and $\int\limsup f_n$ are defined with values in $[-\infty, \infty)$. As $g - f_n \ge 0$ and $\liminf_n(g - f_n) = g - \limsup_n f_n$, Fatou's lemma gives

$$\int g - \int\limsup_n f_n = \int\big(g - \limsup_n f_n\big) \le \liminf_n\int(g - f_n) = \int g - \limsup_n\int f_n$$

Subtract the finite $\int g$.
```

```proof
Q: (Scheffé's lemma) Show that if $f_n, f \ge 0$, $f_n \to f$ a.e. and $\int f_n \to \int f < \infty$, then $\int\lvert f_n - f\rvert \to 0$.
---
Checking cases, $\lvert f_n - f\rvert = (f_n - f) + 2(f - f_n)^+$. Since $0 \le (f - f_n)^+ \le f$ and $(f - f_n)^+ \to 0$ a.e., dominated convergence gives $\int(f - f_n)^+ \to 0$. For large $n$, $\int f_n < \infty$, so

$$\int\lvert f_n - f\rvert = \int f_n - \int f + 2\int(f - f_n)^+ \to 0$$
```
