# 8. The central limit theorem

The law of large numbers said $\frac{S_n}{n} \to \mu$. The deviation $S_n - n\mu$ is of size $\sqrt{n}$, and **its distribution approaches the normal distribution**. With characteristic functions it suffices to show pointwise convergence (Theorem 7.7).

> **Lemma 8.1** If the complex numbers $z_k$, $w_k$ satisfy $\lvert z_k\rvert, \lvert w_k\rvert \le 1$, then
> $$\Big\lvert\prod_{k=1}^{n}z_k - \prod_{k=1}^{n}w_k\Big\rvert \le \sum_{k=1}^{n}\lvert z_k - w_k\rvert$$

**Proof** Induction on $n$: $\prod_{k=1}^{n}z_k - \prod_{k=1}^{n}w_k = z_1\big(\prod_{k \ge 2}z_k - \prod_{k \ge 2}w_k\big) + (z_1 - w_1)\prod_{k \ge 2}w_k$, with $\lvert z_1\rvert, \lvert\prod w_k\rvert \le 1$. ∎

## The identically distributed case

> **Theorem 8.2** (central limit theorem) If the $X_n$ are i.i.d. with $E X_1 = \mu$ and $\mathrm{Var}\,X_1 = \sigma^2 \in (0, \infty)$, then
> $$\frac{S_n - n\mu}{\sigma\sqrt{n}} \to N(0, 1) \quad (\text{in distribution})$$

**Proof** We may take $\mu = 0$, $\sigma = 1$. The characteristic function of $\frac{S_n}{\sqrt{n}}$ is $\varphi(\frac{t}{\sqrt{n}})^n$. By $(*)$ of Chapter 7

$$\Big\lvert\varphi\Big(\frac{t}{\sqrt{n}}\Big) - \Big(1 - \frac{t^2}{2n}\Big)\Big\rvert \le \frac{t^2}{n}E\Big[\min\Big(\frac{\lvert t\rvert\lvert X\rvert^3}{6\sqrt{n}},\ X^2\Big)\Big]$$

The quantity inside the expectation is bounded by $X^2$ and tends to $0$ pointwise, so by dominated convergence $E[\cdots] \to 0$. For $n \ge \frac{t^2}{2}$, $\lvert 1 - \frac{t^2}{2n}\rvert \le 1$, so Lemma 8.1 gives

$$\Big\lvert\varphi\Big(\frac{t}{\sqrt{n}}\Big)^n - \Big(1 - \frac{t^2}{2n}\Big)^n\Big\rvert \le n \cdot \frac{t^2}{n}E[\cdots] \to 0$$

Since $(1 - \frac{t^2}{2n})^n \to e^{-t^2/2}$, we get $\varphi(\frac{t}{\sqrt{n}})^n \to e^{-t^2/2}$. This is continuous and is the characteristic function of $N(0, 1)$, so Theorem 7.7 (2) applies. ∎

The proof used only moments up to order 2. The limiting normal distribution forgets the shape of the distribution of $X$, keeping only its mean and variance.

## Lindeberg's condition

> **Theorem 8.3** (Lindeberg–Feller theorem) Suppose that for each $n$, $X_{n,1}, \dots, X_{n,k_n}$ are independent with $E X_{n,k} = 0$ and $\sum_k E[X_{n,k}^2] = 1$, and that for every $\varepsilon > 0$
> $$L_n(\varepsilon) = \sum_k E[X_{n,k}^2; \lvert X_{n,k}\rvert > \varepsilon] \to 0 \qquad (\text{Lindeberg's condition})$$
> Then $S_n = \sum_k X_{n,k} \to N(0, 1)$ in distribution.

**Proof** Let $\sigma_{n,k}^2 = E[X_{n,k}^2]$ and $\varphi_{n,k}$ be the characteristic functions. First, $\sigma_{n,k}^2 \le \varepsilon^2 + L_n(\varepsilon)$ gives $\max_k\sigma_{n,k}^2 \to 0$. Applying $(*)$ of Chapter 7 separately on $\lvert X\rvert \le \varepsilon$ and $> \varepsilon$,

$$\Big\lvert\varphi_{n,k}(t) - \Big(1 - \frac{t^2\sigma_{n,k}^2}{2}\Big)\Big\rvert \le \frac{\lvert t\rvert^3\varepsilon}{6}\sigma_{n,k}^2 + t^2E[X_{n,k}^2; \lvert X_{n,k}\rvert > \varepsilon]$$

Summing over $k$ gives at most $\frac{\lvert t\rvert^3\varepsilon}{6} + t^2L_n(\varepsilon)$, which tends to $0$ as $n \to \infty$ and then $\varepsilon \to 0$. For large $n$, $\lvert 1 - \frac{t^2\sigma_{n,k}^2}{2}\rvert \le 1$, so by Lemma 8.1

$$\Big\lvert\prod_k\varphi_{n,k}(t) - \prod_k\Big(1 - \frac{t^2\sigma_{n,k}^2}{2}\Big)\Big\rvert \to 0$$

Finally, $\lvert e^{-a} - (1 - a)\rvert \le \frac{a^2}{2}$ for $a \ge 0$ and Lemma 8.1 give

$$\Big\lvert e^{-t^2/2} - \prod_k\Big(1 - \frac{t^2\sigma_{n,k}^2}{2}\Big)\Big\rvert \le \sum_k\frac{t^4\sigma_{n,k}^4}{8} \le \frac{t^4}{8}\max_k\sigma_{n,k}^2 \to 0$$

($e^{-t^2/2} = \prod_k e^{-t^2\sigma_{n,k}^2/2}$). Theorem 7.7 (2) finishes the proof. ∎

If $\sum_k E\lvert X_{n,k}\rvert^{2+\delta} \to 0$ for some $\delta > 0$ (**Lyapunov's condition**), Lindeberg's condition holds, since $E[X^2; \lvert X\rvert > \varepsilon] \le \frac{E\lvert X\rvert^{2+\delta}}{\varepsilon^\delta}$.

### Example 8-1

For independent Bernoulli variables $B_k$ with success probabilities $p_k$ that vary from trial to trial, if $s_n^2 = \sum_{k \le n}p_k(1 - p_k) \to \infty$, then

$$\frac{\sum_{k \le n}(B_k - p_k)}{s_n} \to N(0, 1)$$

$X_{n,k} = \frac{B_k - p_k}{s_n}$ satisfies $\lvert X_{n,k}\rvert \le \frac{1}{s_n} \to 0$, so for large $n$ the sets $\{\lvert X_{n,k}\rvert > \varepsilon\}$ are empty and $L_n(\varepsilon) = 0$.

## The delta method

> **Theorem 8.4** (delta method) If $\sqrt{n}(Y_n - \theta) \to N(0, \sigma^2)$ in distribution and $g$ is differentiable at $\theta$, then
> $$\sqrt{n}(g(Y_n) - g(\theta)) \to N(0, g'(\theta)^2\sigma^2)$$

**Proof** By Slutsky's theorem (product), $Y_n - \theta = \frac{1}{\sqrt{n}} \cdot \sqrt{n}(Y_n - \theta) \to 0$, hence in probability (exercises of Chapter 5). $h(y) = \frac{g(y) - g(\theta)}{y - \theta}$ ($y \ne \theta$), $h(\theta) = g'(\theta)$ is continuous at $\theta$, so for a suitable $\delta$, $P(\lvert h(Y_n) - g'(\theta)\rvert > \varepsilon) \le P(\lvert Y_n - \theta\rvert > \delta) \to 0$. Apply Slutsky's theorem to

$$\sqrt{n}(g(Y_n) - g(\theta)) = h(Y_n) \cdot \sqrt{n}(Y_n - \theta)$$

∎

The approximate distributions of estimators in the statistics textbook have this form.

## Exercises

```quiz
Q: What is the standard deviation of the number of heads $S$ in $100$ tosses of a fair coin?
A: 5
E: $\sqrt{100 \times \frac{1}{4}}$.

Q: In $10000$ tosses of a fair coin, what is the approximate probability, by the central limit theorem, that the proportion of heads lies between $0.49$ and $0.51$ (to 2 decimal places)?
A: 0.95
E: The standard deviation is $\frac{0.5}{100} = 0.005$, so it is $P(\lvert Z\rvert \le 2) \approx 0.954$.

Q: If $\sqrt{n}(\bar{X}_n - 2) \to N(0, 1)$, what is the variance of the limiting normal distribution of $\sqrt{n}(\bar{X}_n^2 - 4)$?
A: 16
E: $g(x) = x^2$, $g'(2)^2 = 16$.

Q: For i.i.d. variables with $\mathrm{Var}\,X_1 = 4$, what is the variance of the limiting normal distribution of $\frac{S_n - n\mu}{\sqrt{n}}$?
A: 4

Q: For $X_i = \pm 1$ (probability $\frac{1}{2}$ each), what is $\lim_n\cos(\frac{1}{\sqrt{n}})^n$ (to 3 decimal places)?
A: 0.607
E: It is the characteristic function of $\frac{S_n}{\sqrt{n}}$ at $t = 1$, which tends to $e^{-1/2}$.
```

```proof
Q: Show that $e^{-n}\sum_{k=0}^{n}\frac{n^k}{k!} \to \frac{1}{2}$.
---
The sum $N_n$ of $n$ independent Poisson variables with parameter $1$ is, by multiplying characteristic functions, Poisson with parameter $n$, and the left side is $P(N_n \le n)$. The mean and variance are $1$, so by the central limit theorem

$$P(N_n \le n) = P\Big(\frac{N_n - n}{\sqrt{n}} \le 0\Big) \to \Phi(0) = \frac{1}{2}$$

($0$ is a continuity point of $\Phi$).
```

```proof
Q: Show that if the $X_n$ are i.i.d. with $E X_1 = 0$ and $E[X_1^2] = 1$, then $\frac{S_n}{\sqrt{n}}$ does not converge in probability.
---
If it did, $\frac{S_{2n}}{\sqrt{2n}} - \frac{S_n}{\sqrt{n}} \to 0$ in probability. But

$$\frac{S_{2n}}{\sqrt{2n}} - \frac{S_n}{\sqrt{n}} = \Big(\frac{1}{\sqrt{2}} - 1\Big)\frac{S_n}{\sqrt{n}} + \frac{1}{\sqrt{2}} \cdot \frac{S_{2n} - S_n}{\sqrt{n}}$$

and the two terms are independent and converge in distribution to $N(0, (\frac{1}{\sqrt{2}} - 1)^2)$ and $N(0, \frac{1}{2})$. Multiplying characteristic functions, the sum converges in distribution to $N(0, 2 - \sqrt{2})$, not to $0$.
```

```proof
Q: Let the $X_i$ be i.i.d. Bernoulli with probability $p \in (0, 1)$ and $\hat{p} = \frac{S_n}{n}$. Find the limiting distribution of $\sqrt{n}(\hat{p}(1 - \hat{p}) - p(1 - p))$.
---
By the central limit theorem, $\sqrt{n}(\hat{p} - p) \to N(0, p(1 - p))$. The delta method with $g(x) = x(1 - x)$, $g'(p) = 1 - 2p$ gives $N(0, (1 - 2p)^2p(1 - p))$. For $p = \frac{1}{2}$ the variance is $0$ and the limit is the constant $0$ (a faster scaling in $n$ is needed).
```
