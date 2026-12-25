# 10. Martingales

A martingale is the mathematics of a "fair game". Even without independence, conditional expectation alone yields theorems on stopping, inequalities and convergence.

## Definition and examples

**Definition** An increasing sequence of σ-algebras $\mathcal{F}_0 \subset \mathcal{F}_1 \subset \cdots \subset \mathcal{F}$ is a **filtration** (the information up to time $n$). If each $X_n$ is $\mathcal{F}_n$-measurable and integrable and

$$E[X_{n+1} \mid \mathcal{F}_n] = X_n$$

then $(X_n)$ is a **martingale**; with $\le$ it is a **supermartingale**, and with $\ge$ a **submartingale**. By Theorem 9.3 (6), $E[X_m \mid \mathcal{F}_n] = X_n$ for $m > n$ too, and in particular $E X_n = E X_0$.

- If the $\xi_k$ are independent with $E\xi_k = 0$, $S_n = \xi_1 + \cdots + \xi_n$ and $\mathcal{F}_n = \sigma(\xi_1, \dots, \xi_n)$, then $S_n$ is a martingale (Theorem 9.3 (4), (7))
- If moreover $E\xi_k^2 = \sigma^2$, then $S_n^2 - n\sigma^2$ is also a martingale: $E[S_{n+1}^2 \mid \mathcal{F}_n] = S_n^2 + 2S_nE[\xi_{n+1}] + \sigma^2$
- If $Z \in L^1$, then $X_n = E[Z \mid \mathcal{F}_n]$ is a martingale (Doob's martingale)
- If $X_n$ is a martingale, $\varphi$ is convex and $\varphi(X_n) \in L^1$, then $\varphi(X_n)$ is a submartingale (Theorem 9.4)

**Betting strategies** If $H_n$ is $\mathcal{F}_{n-1}$-measurable (**predictable**: the stake at time $n$ is chosen with the information just before) and bounded, then

$$(H \cdot X)_n = \sum_{k=1}^{n}H_k(X_k - X_{k-1})$$

is also a martingale: $E[H_{n+1}(X_{n+1} - X_n) \mid \mathcal{F}_n] = H_{n+1}E[X_{n+1} - X_n \mid \mathcal{F}_n] = 0$ (Theorem 9.3 (5)). **However cleverly you bet, a fair game stays fair.** If $H \ge 0$, a supermartingale stays a supermartingale.

## Stopping times

**Definition** $\tau: \Omega \to \{0, 1, \dots, \infty\}$ is a **stopping time** if $\{\tau \le n\} \in \mathcal{F}_n$ for all $n$ (whether to stop is decided with the information up to that time).

"The first time $a$ is reached" is a stopping time, but "the last time at $a$" is not, since it cannot be decided without looking ahead.

> **Theorem 10.1** If $X$ is a martingale and $\tau$ a stopping time, then $X_{\tau \wedge n}$ is also a martingale.

**Proof** $H_k = 1_{\{\tau \ge k\}}$ is predictable, since $\{\tau \ge k\} = \{\tau \le k - 1\}^c \in \mathcal{F}_{k-1}$, and $X_{\tau \wedge n} = X_0 + (H \cdot X)_n$. ∎

> **Theorem 10.2** (optional stopping theorem) Let $X$ be a martingale and $\tau$ a stopping time. If one of the following holds, then $E X_\tau = E X_0$.
> (a) $\tau \le N$ (a constant)
> (b) $\tau < \infty$ a.s. and $\lvert X_{\tau \wedge n}\rvert \le K$ for all $n$
> (c) $E\tau < \infty$ and $\lvert X_n - X_{n-1}\rvert \le K$

**Proof** By Theorem 10.1, $E X_{\tau \wedge n} = E X_0$. (a) Take $n = N$. (b) Bounded convergence for $X_{\tau \wedge n} \to X_\tau$ a.s. (c) $\lvert X_{\tau \wedge n} - X_0\rvert \le \sum_{k=1}^{\tau}\lvert X_k - X_{k-1}\rvert \le K\tau$ is integrable, so dominated convergence applies. ∎

### Example 10-1 (gambler's ruin)

Let $S_n$ be simple random walk from $0$ ($\xi_k = \pm 1$ with probability $\frac{1}{2}$ each), $a, b > 0$ integers, and $\tau = \min\{n \mid S_n = -a \text{ or } b\}$.

In each block of length $a + b$, if every step is $+1$ the walk must exit, so $P(\tau > k(a + b)) \le (1 - 2^{-(a+b)})^k$. Hence $\tau < \infty$ a.s. and $E\tau < \infty$. Since $\lvert S_{\tau \wedge n}\rvert \le \max(a, b)$, (b) gives

$$0 = E S_\tau = bP(S_\tau = b) - a(1 - P(S_\tau = b)) \implies P(S_\tau = b) = \frac{a}{a + b}$$

Next, Theorem 10.1 for $S_n^2 - n$ gives $E[S_{\tau \wedge n}^2] = E[\tau \wedge n]$. Letting $n \to \infty$, by bounded convergence on the left and monotone convergence on the right,

$$E\tau = E[S_\tau^2] = b^2\frac{a}{a + b} + a^2\frac{b}{a + b} = ab$$

## Doob's inequalities

> **Theorem 10.3** (Doob's maximal inequality) If $X$ is a nonnegative submartingale, then for $\lambda > 0$
> $$\lambda P\Big(\max_{k \le n}X_k \ge \lambda\Big) \le E\Big[X_n; \max_{k \le n}X_k \ge \lambda\Big] \le E X_n$$

**Proof** The events $A_k = \{X_k \ge \lambda,\ X_j < \lambda\ (j < k)\} \in \mathcal{F}_k$ are disjoint with union the event on the left. As $X$ is a submartingale, $E[X_n \mid \mathcal{F}_k] \ge X_k$, so

$$\lambda P(A_k) \le E[X_k; A_k] \le E[X_n; A_k]$$

Sum over $k$. ∎

Kolmogorov's maximal inequality (Theorem 6.3) is the case $X_k = S_k^2$.

> **Lemma 10.4** (upcrossing inequality) Let $X$ be a submartingale, $a < b$, and $U_n$ the number of times $X_0, \dots, X_n$ cross $[a, b]$ from below to above. Then
> $$(b - a)E U_n \le E(X_n - a)^+ - E(X_0 - a)^+$$

**Proof** $Y_n = (X_n - a)^+$ is a submartingale ($x \mapsto (x - a)^+$ is convex and nondecreasing), and upcrossings of $[a, b]$ by $X$ are upcrossings of $[0, b - a]$ by $Y$. Let $\sigma_1 = \min\{k \mid X_k \le a\}$, $\tau_1 = \min\{k > \sigma_1 \mid X_k \ge b\}$, $\sigma_{j+1} = \min\{k > \tau_j \mid X_k \le a\}$, and so on, and let $H_k = 1$ if $\sigma_j < k \le \tau_j$ for some $j$, and $0$ otherwise. Since

$$\{\sigma_j < k \le \tau_j\} = \{\sigma_j \le k - 1\} \cap \{\tau_j \le k - 1\}^c \in \mathcal{F}_{k-1}$$

$H$ is predictable. Each completed upcrossing gains at least $b - a$, and the final incomplete one gains at least $0$ since $Y \ge 0$, so $(H \cdot Y)_n \ge (b - a)U_n$. As $K = 1 - H \ge 0$, $(K \cdot Y)$ is a submartingale and $E(K \cdot Y)_n \ge 0$. From $Y_n - Y_0 = (H \cdot Y)_n + (K \cdot Y)_n$,

$$(b - a)E U_n \le E(H \cdot Y)_n \le E Y_n - E Y_0$$

∎

## The convergence theorem

> **Theorem 10.5** (martingale convergence theorem) If $X$ is a submartingale with $\sup_n E X_n^+ < \infty$, then $X_n$ converges a.s. to an integrable $X_\infty$.

**Proof** Since $E(X_n - a)^+ \le E X_n^+ + \lvert a\rvert$, Lemma 10.4 and monotone convergence give a total number of upcrossings $U_\infty$ with $E U_\infty < \infty$, so $U_\infty < \infty$ a.s. Hence $\{\liminf X_n < a < b < \limsup X_n\} \subset \{U_\infty = \infty\}$ is a null set, and taking the union over rational $a < b$ gives $\liminf X_n = \limsup X_n$ a.s. From $E\lvert X_n\rvert = 2E X_n^+ - E X_n \le 2\sup E X_n^+ - E X_0$ and Fatou's lemma, $E\lvert X_\infty\rvert < \infty$ (in particular it is finite). ∎

Applied to $-X$, every nonnegative supermartingale converges a.s.

### Example 10-2 (Pólya's urn)

Start with one red and one black ball. Draw a ball, note its color, and return it together with one more ball of the same color. Let $M_n$ be the proportion of red after $n$ draws ($n + 2$ balls, $R = M_n(n + 2)$ of them red). Then

$$E[M_{n+1} \mid \mathcal{F}_n] = M_n\frac{R + 1}{n + 3} + (1 - M_n)\frac{R}{n + 3} = \frac{R(R + 1) + (n + 2 - R)R}{(n + 2)(n + 3)} = M_n$$

Since $0 \le M_n \le 1$, it converges a.s. The limit is uniform on $(0, 1)$ (see the exercises).

## Uniformly integrable martingales

Almost sure convergence need not carry the expectation along. If the $\xi_k$ are independent and equal $0$ or $2$ (probability $\frac{1}{2}$ each), then $X_n = \xi_1\cdots\xi_n$ is a martingale with $E X_n = 1$, but $X_n \to 0$ a.s.

> **Theorem 10.6** For a martingale $X$ the following are equivalent. (1) uniformly integrable (2) convergent in $L^1$ (3) $X_n = E[Z \mid \mathcal{F}_n]$ for some $Z \in L^1$

**Proof** (1)⇒(2): uniform integrability gives boundedness in $L^1$, so Theorem 10.5 gives a.s. convergence and Theorem 5.6 gives $L^1$ convergence. (2)⇒(3): for $m > n$, $E[X_m \mid \mathcal{F}_n] = X_n$. Since $E\lvert E[X_m \mid \mathcal{F}_n] - E[X_\infty \mid \mathcal{F}_n]\rvert \le E\lvert X_m - X_\infty\rvert \to 0$, $X_n = E[X_\infty \mid \mathcal{F}_n]$. (3)⇒(1): for $Y = E[Z \mid \mathcal{G}]$, $\lvert Y\rvert \le E[\lvert Z\rvert \mid \mathcal{G}]$ and $\{\lvert Y\rvert > M\} \in \mathcal{G}$, so

$$E[\lvert Y\rvert; \lvert Y\rvert > M] \le E[\lvert Z\rvert; \lvert Y\rvert > M], \qquad P(\lvert Y\rvert > M) \le \frac{E\lvert Z\rvert}{M}$$

For a single integrable $\lvert Z\rvert$, "$P(A) < \delta \implies E[\lvert Z\rvert; A] < \varepsilon$" (exercises of Chapter 10 of Measure Theory), so for $M > \frac{E\lvert Z\rvert}{\delta}$ this is below $\varepsilon$ whatever $\mathcal{G}$ is. ∎

> **Theorem 10.7** (Lévy's upward theorem) If $Z \in L^1$ and $\mathcal{F}_\infty = \sigma(\bigcup_n\mathcal{F}_n)$, then $E[Z \mid \mathcal{F}_n] \to E[Z \mid \mathcal{F}_\infty]$ a.s. and in $L^1$.

**Proof** By Theorem 10.6, $X_n = E[Z \mid \mathcal{F}_n]$ converges a.s. and in $L^1$ to some $X_\infty$ ($\mathcal{F}_\infty$-measurable). For $A \in \mathcal{F}_n$ and $m \ge n$, $E[X_m; A] = E[Z; A]$, so $L^1$ convergence gives $E[X_\infty; A] = E[Z; A]$. The sets $A$ with $E[X_\infty; A] = E[Z; A]$ form a λ-system (increasing sequences by dominated convergence) containing the π-system $\bigcup_n\mathcal{F}_n$, so by the π-λ theorem they include $\mathcal{F}_\infty$. Hence $X_\infty = E[Z \mid \mathcal{F}_\infty]$. ∎

Kolmogorov's 0-1 law (Theorem 4.6) also follows. A tail event $A$ is independent of $\mathcal{F}_n = \sigma(X_1, \dots, X_n)$, so $P(A) = P(A \mid \mathcal{F}_n) \to 1_A$ a.s., hence $P(A) \in \{0, 1\}$.

## Exercises

```quiz
Q: In Example 10-1 with $a = 3$ and $b = 7$, what is the probability of reaching $7$ first?
A: 0.3 | 3/10

Q: In the same setting, what is $E\tau$?
A: 21

Q: For Pólya's urn in Example 10-2, what is $E[M_{10}]$?
A: 0.5 | 1/2
E: $E M_n = E M_0 = \frac{1}{2}$.

Q: For a nonnegative martingale with $E X_n = 1$, what upper bound does Doob's inequality give for $P(\max_{k \le n}X_k \ge 4)$?
A: 0.25 | 1/4

Q: What is the a.s. limit of $X_n = \xi_1\cdots\xi_n$ from the text ($\xi_k$ equal to $0$ or $2$)?
A: 0
E: $P(X_n \ne 0) = 2^{-n} \to 0$, and once it is $0$ it stays $0$.
```

```proof
Q: (Doob's $L^2$ inequality) Show that if $X$ is a nonnegative submartingale with $E[X_n^2] < \infty$, then $E[\max_{k \le n}X_k^2] \le 4E[X_n^2]$.
---
Let $M = \max_{k \le n}X_k$. Since $M^2 \le \sum_k X_k^2$, $E M^2 < \infty$ (for a submartingale $E X_k^2 \le E X_n^2$). By the exercise of Chapter 8 of Measure Theory ($p = 2$), Theorem 10.3, Tonelli's theorem and Cauchy–Schwarz,

$$E M^2 = \int_0^\infty 2\lambda P(M \ge \lambda)\,d\lambda \le \int_0^\infty 2E[X_n; M \ge \lambda]\,d\lambda = 2E[X_nM] \le 2\sqrt{E X_n^2}\sqrt{E M^2}$$

Divide by $\sqrt{E M^2}$ (trivial if it is $0$) and square.
```

```proof
Q: In Example 10-2, show that the number $R_n$ of red balls after $n$ draws is uniform on $\{1, \dots, n + 1\}$, and deduce that $M_\infty$ is uniform on $(0, 1)$.
---
Induction on $n$, with $R_0 = 1$. If $P(R_n = j) = \frac{1}{n + 1}$, then

$$P(R_{n+1} = k) = P(R_n = k - 1)\frac{k - 1}{n + 2} + P(R_n = k)\frac{n + 2 - k}{n + 2} = \frac{1}{n + 1} \cdot \frac{n + 1}{n + 2} = \frac{1}{n + 2}$$

So $M_n = \frac{R_n}{n + 2}$ is uniform on $\{\frac{1}{n + 2}, \dots, \frac{n + 1}{n + 2}\}$ and converges in distribution to the uniform distribution on $(0, 1)$. Almost sure convergence implies convergence in distribution, so $M_\infty$ is uniform.
```

```proof
Q: Let $S_n$ ($S_0 = 0$) be the random walk stepping $+1$ with probability $p \ne \frac{1}{2}$ and $-1$ with $q = 1 - p$, and let $r = \frac{q}{p}$. Show that $r^{S_n}$ is a martingale and find the probability of reaching $b$ before $-a$.
---
$E[r^{\xi}] = p\frac{q}{p} + q\frac{p}{q} = 1$, so $E[r^{S_{n+1}} \mid \mathcal{F}_n] = r^{S_n}E[r^{\xi_{n+1}}] = r^{S_n}$. As in Example 10-1, $\tau < \infty$ a.s., and $r^{S_{\tau \wedge n}}$ is bounded, so the optional stopping theorem (b) gives, with $P_b = P(S_\tau = b)$,

$$1 = P_br^b + (1 - P_b)r^{-a} \implies P_b = \frac{1 - r^{-a}}{r^b - r^{-a}}$$
```
