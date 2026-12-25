# 6. Laws of large numbers

Let $S_n = X_1 + \cdots + X_n$. We derive "the average $\frac{S_n}{n}$ approaches the expectation" step by step, from the weak form (in probability) to the strong form (almost surely).

## The weak law

> **Theorem 6.1** ($L^2$ weak law) If the $X_n$ are uncorrelated with $E X_n = \mu$ and $\mathrm{Var}\,X_n \le C$, then $\frac{S_n}{n} \to \mu$ in $L^2$, hence in probability.

**Proof** For uncorrelated variables variances add, so

$$E\Big[\Big(\frac{S_n}{n} - \mu\Big)^2\Big] = \frac{\mathrm{Var}\,S_n}{n^2} = \frac{1}{n^2}\sum_{k=1}^{n}\mathrm{Var}\,X_k \le \frac{C}{n} \to 0$$

∎

### Example 6-1 (Weierstrass approximation theorem)

A continuous function $f$ on $[0, 1]$ can be approximated uniformly by polynomials. Let $S_n$ be binomial with success probability $x$ and consider the **Bernstein polynomial**

$$B_n(x) = E\Big[f\Big(\frac{S_n}{n}\Big)\Big] = \sum_{k=0}^{n}f\Big(\frac{k}{n}\Big)\binom{n}{k}x^k(1 - x)^{n-k}$$

For $\varepsilon > 0$, uniform continuity gives $\delta$ with $\lvert s - x\rvert < \delta \implies \lvert f(s) - f(x)\rvert < \varepsilon$, and Chebyshev's inequality gives

$$\lvert B_n(x) - f(x)\rvert \le \varepsilon + 2\lVert f\rVert_\infty P\Big(\Big\lvert\frac{S_n}{n} - x\Big\rvert \ge \delta\Big) \le \varepsilon + 2\lVert f\rVert_\infty\frac{x(1 - x)}{n\delta^2} \le \varepsilon + \frac{\lVert f\rVert_\infty}{2n\delta^2}$$

The right side does not depend on $x$, so $B_n \to f$ uniformly.

## A strong law via fourth moments

> **Theorem 6.2** If the $X_n$ are i.i.d. with $E[X_1^4] < \infty$, then $\frac{S_n}{n} \to E X_1$ a.s.

**Proof** We may assume $E X_1 = 0$. In $E[S_n^4] = \sum E[X_iX_jX_kX_l]$, independence kills every term in which some index appears exactly once. What remains are the $n$ terms $E[X_i^4]$ and the $3n(n - 1)$ terms with two indices appearing twice each, so

$$E[S_n^4] = nE[X_1^4] + 3n(n - 1)(E[X_1^2])^2 \le Cn^2$$

By Markov's inequality $P(\lvert\frac{S_n}{n}\rvert > \varepsilon) \le \frac{Cn^2}{n^4\varepsilon^4}$, which is summable, so by Borel–Cantelli I, a.s. $\lvert\frac{S_n}{n}\rvert \le \varepsilon$ for all large $n$. Take $\varepsilon = \frac{1}{m}$ (countably many). ∎

## Kolmogorov's strong law

We weaken the moment condition to $E\lvert X_1\rvert < \infty$. The tool is the convergence of random series.

> **Theorem 6.3** (Kolmogorov's maximal inequality) If the $X_k$ are independent with $E X_k = 0$ and $E[X_k^2] < \infty$, then
> $$P\Big(\max_{k \le n}\lvert S_k\rvert \ge t\Big) \le \frac{\mathrm{Var}\,S_n}{t^2}$$

**Proof** The events $A_k = \{\lvert S_k\rvert \ge t,\ \lvert S_j\rvert < t\ (j < k)\}$ are disjoint with union the event on the left. $S_k1_{A_k}$ is a function of $X_1, \dots, X_k$ and is independent of $S_n - S_k$, so $E[S_k(S_n - S_k); A_k] = 0$ by Theorem 4.3. Hence

$$E[S_n^2] \ge \sum_k E[S_n^2; A_k] \ge \sum_k E[S_k^2 + 2S_k(S_n - S_k); A_k] = \sum_k E[S_k^2; A_k] \ge t^2\sum_k P(A_k)$$

∎

The point is that the right side is the same as in Chebyshev's inequality, yet it bounds the **maximum**.

> **Theorem 6.4** If the $X_n$ are independent with $E X_n = 0$ and $\sum_n\mathrm{Var}\,X_n < \infty$, then $\sum_n X_n$ converges a.s.

**Proof** Letting $N \to \infty$ in the maximal inequality,

$$P\Big(\sup_{k > m}\lvert S_k - S_m\rvert > \varepsilon\Big) \le \frac{1}{\varepsilon^2}\sum_{k > m}\mathrm{Var}\,X_k \xrightarrow{m \to \infty} 0$$

$W_m = \sup_{j, k \ge m}\lvert S_j - S_k\rvert \le 2\sup_{k > m}\lvert S_k - S_m\rvert$ decreases in $m$, and its limit $W$ satisfies $P(W > 2\varepsilon) \le P(W_m > 2\varepsilon) \to 0$, so $W = 0$ a.s. That is, $(S_n)$ is a.s. Cauchy. ∎

For example, the harmonic series with fair random signs, $\sum\frac{\pm 1}{n}$, converges a.s.

> **Lemma 6.5** (Kronecker's lemma) If $0 < a_n \uparrow \infty$ and $\sum_n\frac{x_n}{a_n}$ converges, then $\frac{1}{a_n}\sum_{k=1}^{n}x_k \to 0$.

**Proof** Let $b_n = \sum_{k \le n}\frac{x_k}{a_k} \to b$ and $b_0 = 0$. Summation by parts gives

$$\sum_{k=1}^{n}x_k = \sum_{k=1}^{n}a_k(b_k - b_{k-1}) = a_nb_n - \sum_{k=1}^{n-1}(a_{k+1} - a_k)b_k$$

Divide by $a_n$. The second term is an average of the $b_k$ with weights $a_{k+1} - a_k \ge 0$ (summing to $a_n - a_1$), so it tends to $b$, and the whole tends to $b - b = 0$. ∎

> **Theorem 6.6** (Kolmogorov's strong law) If the $X_n$ are i.i.d. with $E\lvert X_1\rvert < \infty$, then $\frac{S_n}{n} \to E X_1$ a.s.

**Proof** Use the truncation $Y_k = X_k1_{\{\lvert X_k\rvert \le k\}}$.

(1) By Proposition 3.1, $\sum_k P(X_k \ne Y_k) = \sum_k P(\lvert X_1\rvert > k) \le E\lvert X_1\rvert < \infty$. By Borel–Cantelli I, a.s. $X_k = Y_k$ for all but finitely many $k$, so it suffices to prove the result for the $Y_k$.

(2) By dominated convergence $E Y_k = E[X_1; \lvert X_1\rvert \le k] \to E X_1$, so the averages also satisfy $\frac{1}{n}\sum_{k \le n}E Y_k \to E X_1$.

(3) By $\sum_{k \ge \max(1, \lvert x\rvert)}\frac{1}{k^2} \le \frac{2}{\max(1, \lvert x\rvert)}$ and Tonelli's theorem (swapping sum and expectation),

$$\sum_k\frac{\mathrm{Var}\,Y_k}{k^2} \le \sum_k\frac{E[X_1^2; \lvert X_1\rvert \le k]}{k^2} = E\Big[X_1^2\sum_{k \ge \lvert X_1\rvert}\frac{1}{k^2}\Big] \le 2E\lvert X_1\rvert < \infty$$

By Theorem 6.4, $\sum_k\frac{Y_k - E Y_k}{k}$ converges a.s., and by Lemma 6.5 ($a_k = k$), $\frac{1}{n}\sum_{k \le n}(Y_k - E Y_k) \to 0$ a.s. Combine with (2). ∎

If $E\lvert X_1\rvert = \infty$, $\frac{S_n}{n}$ does not converge (see the exercises). Integrability is exactly necessary and sufficient.

## Exercises

```quiz
Q: A fair coin is tossed $n = 100$ times, and $\frac{S_n}{n}$ is the proportion of heads. What upper bound does Chebyshev's inequality give for $P(\lvert\frac{S_n}{n} - \frac{1}{2}\rvert \ge 0.1)$?
A: 0.25 | 1/4
E: $\frac{1/4}{100 \times 0.01}$.

Q: If the $X_n$ are i.i.d. uniform on $(0, 1)$, what is the a.s. limit of $\frac{S_n}{n}$?
A: 0.5 | 1/2

Q: For the same $X_n$, what is the a.s. limit of $\frac{1}{n}\sum_{k \le n}X_k^2$ (to 3 decimal places)?
A: 0.333 | 1/3

Q: If the $X_i = \pm 1$ (probability $\frac{1}{2}$ each) are independent, what is $E[S_2^4]$?
A: 8
E: $nE[X^4] + 3n(n - 1) = 2 + 6$.

Q: If the $X_n$ are i.i.d. uniform on $(0, 1)$, what is the a.s. limit of $(X_1X_2\cdots X_n)^{1/n}$ (to 3 decimal places)?
A: 0.368 | 1/e
E: Taking logarithms, $\frac{1}{n}\sum\log X_k \to E[\log X_1] = -1$.
```

```proof
Q: Show that if the $X_n$ are i.i.d. with $E\lvert X_1\rvert = \infty$, then $\frac{S_n}{n}$ does not converge a.s. (to a finite value).
---
By Proposition 3.1, $\sum_n P(\lvert X_1\rvert \ge n) \ge E\lvert X_1\rvert - 1 = \infty$. By independence and Theorem 4.5, a.s. $\lvert X_n\rvert \ge n$ happens infinitely often. On the other hand, if $\frac{S_n}{n} \to L$ (finite), then

$$\frac{X_n}{n} = \frac{S_n}{n} - \frac{n - 1}{n}\cdot\frac{S_{n-1}}{n - 1} \to L - L = 0$$

a contradiction.
```

```proof
Q: Let $X_i > 0$ be i.i.d. with $E X_1 = \mu \in (0, \infty)$ and $N_t = \max\{n \mid S_n \le t\}$. Show $\frac{N_t}{t} \to \frac{1}{\mu}$ a.s. as $t \to \infty$.
---
Since $S_n < \infty$, $N_t \to \infty$ as $t \to \infty$. By definition $S_{N_t} \le t < S_{N_t + 1}$, so

$$\frac{S_{N_t}}{N_t} \le \frac{t}{N_t} < \frac{S_{N_t + 1}}{N_t + 1}\cdot\frac{N_t + 1}{N_t}$$

By the strong law both ends tend to $\mu$ a.s., so $\frac{t}{N_t} \to \mu$.
```

```proof
Q: Show that if the $X_n$ are i.i.d. with $E X_1 = 0$ and $E[X_1^2] = 1$, then $\sum_n\frac{X_n}{n^a}$ converges a.s. for $a > \frac{1}{2}$, and $\frac{S_n}{n^a} \to 0$ a.s.
---
$\sum_n\mathrm{Var}\frac{X_n}{n^a} = \sum_n n^{-2a} < \infty$, so Theorem 6.4 applies. For the second part apply Lemma 6.5 with $a_n = n^a$.
```
