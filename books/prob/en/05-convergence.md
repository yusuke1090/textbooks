# 5. Convergence of random variables

Limit theorems are stated only after fixing "in what sense" things converge. Here we derive four modes of convergence and their relations.

## Four modes of convergence

**Definition** For random variables $X_n$, $X$
- **almost sure convergence**: $P(X_n \to X) = 1$
- **convergence in probability**: $P(\lvert X_n - X\rvert > \varepsilon) \to 0$ for every $\varepsilon > 0$
- **convergence in $L^p$**: $E\lvert X_n - X\rvert^p \to 0$
- **convergence in distribution**: $F_n(x) \to F(x)$ at every continuity point $x$ of $F$ ($F_n$, $F$ the distribution functions)

Convergence in distribution concerns only the distributions; the $X_n$ may even live on different probability spaces. We restrict to continuity points because even for $X_n = \frac{1}{n}$, $X = 0$ we have $F_n(0) = 0 \not\to 1 = F(0)$.

> **Theorem 5.1** (1) a.s. convergence ⇒ convergence in probability　(2) $L^p$ convergence ⇒ convergence in probability　(3) convergence in probability ⇒ some subsequence converges a.s.　(4) convergence in probability ⇒ convergence in distribution

**Proof** (1) Bounded convergence for $1_{\{\lvert X_n - X\rvert > \varepsilon\}} \to 0$ a.s. (2) Markov's inequality $P(\lvert X_n - X\rvert > \varepsilon) \le \varepsilon^{-p}E\lvert X_n - X\rvert^p$. (3) Choose $n_k$ with $P(\lvert X_{n_k} - X\rvert > 2^{-k}) < 2^{-k}$; by Borel–Cantelli I, a.s. $\lvert X_{n_k} - X\rvert \le 2^{-k}$ for all large $k$. (4) For $\varepsilon > 0$

$$F(x - \varepsilon) - P(\lvert X_n - X\rvert > \varepsilon) \le F_n(x) \le F(x + \varepsilon) + P(\lvert X_n - X\rvert > \varepsilon)$$

(if $X_n \le x$ then $X \le x + \varepsilon$ or $\lvert X_n - X\rvert > \varepsilon$; the lower bound is similar). Let $n \to \infty$ and then $\varepsilon \to 0$: if $x$ is a continuity point, $F_n(x) \to F(x)$. ∎

None of the converses hold. The sequence of Measure Theory, Example 9-1 converges in $L^p$ and in probability but not a.s. $n1_{(0, 1/n)}$ converges a.s. but not in $L^1$. If $X$ is standard normal and $X_n = -X$, all the distributions are the same, so $X_n$ converges in distribution, but $P(\lvert X_n - X\rvert > \varepsilon) = P(2\lvert X\rvert > \varepsilon)$ does not tend to $0$.

## Reformulating convergence in distribution

> **Theorem 5.2** (Skorokhod representation) If $X_n \to X$ in distribution, there are $Y_n$, $Y$ on $((0, 1), \mathcal{B}, \lambda)$ with $Y_n$ distributed as $X_n$, $Y$ as $X$, and $Y_n \to Y$ a.s.

**Proof** Let $U(u) = u$ and put $Y_n = F_n^{-1}(U)$, $Y = F^{-1}(U)$ (Theorem 2.2). We show $F_n^{-1}(u) \to F^{-1}(u)$ at every $u$ where $F^{-1}$ is continuous; a monotone function has countably many discontinuities, so this gives a.s. convergence.

For $\varepsilon > 0$ take a continuity point $x$ of $F$ with $F^{-1}(u) - \varepsilon < x < F^{-1}(u)$ (continuity points are dense). By the equivalence in the proof of Theorem 2.2, $F(x) < u$. For large $n$, $F_n(x) < u$, so $F_n^{-1}(u) > x$. Hence $\liminf F_n^{-1}(u) \ge F^{-1}(u) - \varepsilon$.

From above, take $u < u' < 1$ and a continuity point $y$ with $F^{-1}(u') < y < F^{-1}(u') + \varepsilon$; then $F(y) \ge u' > u$. For large $n$, $F_n(y) > u$, so $F_n^{-1}(u) \le y$. Hence $\limsup F_n^{-1}(u) \le F^{-1}(u') + \varepsilon$. Letting $u' \downarrow u$, if $F^{-1}$ is continuous at $u$ then $\limsup F_n^{-1}(u) \le F^{-1}(u)$. ∎

> **Theorem 5.3** $X_n \to X$ in distribution $\iff$ $E[g(X_n)] \to E[g(X)]$ for every bounded continuous $g$.

**Proof** ⇒: with the $Y_n \to Y$ a.s. of Theorem 5.2, $g(Y_n) \to g(Y)$, and bounded convergence gives $E[g(Y_n)] \to E[g(Y)]$; expectations depend only on distributions. ⇐: for a continuity point $x$ of $F$ and $\varepsilon > 0$, take the continuous $g$ that is $1$ on $(-\infty, x]$, $0$ on $[x + \varepsilon, \infty)$ and linear in between. Then

$$\limsup F_n(x) \le \lim E[g(X_n)] = E[g(X)] \le F(x + \varepsilon)$$

Likewise, the function that is $1$ on $(-\infty, x - \varepsilon]$ and $0$ on $[x, \infty)$ gives $\liminf F_n(x) \ge F(x - \varepsilon)$. Let $\varepsilon \to 0$. ∎

> **Corollary 5.4** (continuous mapping theorem) If $h$ is continuous and $X_n \to X$ in distribution, then $h(X_n) \to h(X)$ in distribution.

**Proof** If $g$ is bounded continuous, so is $g \circ h$. ∎

> **Theorem 5.5** (Slutsky's theorem) If $X_n \to X$ in distribution and $Y_n \to c$ (a constant) in probability, then $X_n + Y_n \to X + c$ and $X_nY_n \to cX$ in distribution.

**Proof** We prove the sum. Let $x - c$ be a continuity point of $F_X$ and choose $\varepsilon > 0$ with $x - c \pm \varepsilon$ also continuity points. Then

$$P(X_n + Y_n \le x) \le P(X_n \le x - c + \varepsilon) + P(\lvert Y_n - c\rvert > \varepsilon)$$

$$P(X_n + Y_n \le x) \ge P(X_n \le x - c - \varepsilon) - P(\lvert Y_n - c\rvert > \varepsilon)$$

Letting $n \to \infty$ and $\varepsilon \to 0$, both tend to $F_X(x - c) = P(X + c \le x)$. The product is an exercise. ∎

## Uniform integrability

**Definition** $\{X_n\}$ is **uniformly integrable** if $\lim_{M \to \infty}\sup_n E[\lvert X_n\rvert; \lvert X_n\rvert > M] = 0$.

If $\sup_n E\lvert X_n\rvert^p < \infty$ for some $p > 1$, the family is uniformly integrable, since $E[\lvert X_n\rvert; \lvert X_n\rvert > M] \le \frac{E\lvert X_n\rvert^p}{M^{p-1}}$.

> **Theorem 5.6** (Vitali's convergence theorem) If $X_n \to X$ in probability and $\{X_n\}$ is uniformly integrable, then $X \in L^1$ and $E\lvert X_n - X\rvert \to 0$.

**Proof** Uniform integrability makes $E\lvert X_n\rvert \le M + E[\lvert X_n\rvert; \lvert X_n\rvert > M]$ bounded. With an a.s. convergent subsequence (Theorem 5.1) and Fatou's lemma, $E\lvert X\rvert \le \sup_n E\lvert X_n\rvert < \infty$. With $\phi_M(x) = \max(-M, \min(x, M))$,

$$E\lvert X_n - X\rvert \le E\lvert X_n - \phi_M(X_n)\rvert + E\lvert\phi_M(X_n) - \phi_M(X)\rvert + E\lvert\phi_M(X) - X\rvert$$

The first term is at most $E[\lvert X_n\rvert; \lvert X_n\rvert > M]$, small for large $M$ uniformly in $n$. The third is also small by dominated convergence. By $\lvert\phi_M(x) - \phi_M(y)\rvert \le \min(\lvert x - y\rvert, 2M)$, the second is at most $\varepsilon + 2MP(\lvert X_n - X\rvert > \varepsilon)$, which is at most $\varepsilon$ in the limit $n \to \infty$. ∎

## Exercises

```quiz
Q: If $X_n = \frac{1}{n}$ and $X = 0$, what is $\lim_n F_n(0)$?
A: 0
E: It differs from $F(0) = 1$, but $0$ is a discontinuity point of $F$, so this does not contradict convergence in distribution.

Q: If $X_n$ equals $n$ with probability $\frac{1}{n}$ and $0$ otherwise, what is $E[X_n]$?
A: 1
E: $X_n \to 0$ in probability but not in $L^1$ (the family is not uniformly integrable).

Q: If $X_n \to Z$ (standard normal) in distribution and $Y_n \to 2$ in probability, what is $\lim P(X_n + Y_n \le 2)$?
A: 0.5 | 1/2

Q: If $X_n$ is uniform on $\{\frac{1}{n}, \frac{2}{n}, \dots, 1\}$, what is the limiting distribution function at $x = 0.3$?
A: 0.3

Q: If $E[X_n^2] \le 4$, what upper bound (the inequality in the text) do we get for $E[\lvert X_n\rvert; \lvert X_n\rvert > 10]$?
A: 0.4
E: $\frac{4}{10}$.
```

```proof
Q: Prove the product part of Slutsky's theorem, $X_nY_n \to cX$.
---
$X_nY_n = cX_n + (Y_n - c)X_n$. $cX_n \to cX$ by Corollary 5.4. If we show $(Y_n - c)X_n \to 0$ in probability, the sum case gives the result. For $\eta > 0$ choose $M$ with $\pm M$ continuity points of $F_X$ and $P(\lvert X\rvert > M) < \eta$; then for large $n$, $P(\lvert X_n\rvert > M) < 2\eta$. Hence

$$P(\lvert(Y_n - c)X_n\rvert > \varepsilon) \le P(\lvert X_n\rvert > M) + P\Big(\lvert Y_n - c\rvert > \frac{\varepsilon}{M}\Big) < 3\eta$$

for large $n$.
```

```proof
Q: Show that convergence in distribution to a constant $c$ is equivalent to convergence in probability.
---
Convergence in probability implies convergence in distribution by Theorem 5.1. Conversely, the distribution function of $X = c$ is continuous except at $c$, so $F_n(c - \varepsilon) \to 0$ and $F_n(c + \varepsilon) \to 1$. Hence $P(\lvert X_n - c\rvert > \varepsilon) \le F_n(c - \varepsilon) + 1 - F_n(c + \varepsilon) \to 0$.
```

```proof
Q: Show that if $\{X_n\}$ is uniformly integrable, then for every $\varepsilon > 0$ there is $\delta > 0$ with $P(A) < \delta \implies \sup_n E[\lvert X_n\rvert; A] < \varepsilon$.
---
$E[\lvert X_n\rvert; A] \le MP(A) + E[\lvert X_n\rvert; \lvert X_n\rvert > M]$. Choose $M$ with $\sup_n E[\lvert X_n\rvert; \lvert X_n\rvert > M] < \frac{\varepsilon}{2}$ and set $\delta = \frac{\varepsilon}{2M}$.
```
