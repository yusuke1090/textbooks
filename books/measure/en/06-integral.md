# 6. The Lebesgue integral and the monotone convergence theorem

We build the integral on a measure space $(X, \mathcal{F}, \mu)$ in the order **simple functions → nonnegative measurable functions (supremum) → general functions (split into positive and negative parts)**.

## Integrals of simple functions

For a nonnegative simple function $\varphi$ with distinct values $a_1, \dots, a_m$ and $A_i = \{\varphi = a_i\}$, define

$$\int \varphi\,d\mu = \sum_{i=1}^{m}a_i\,\mu(A_i) \qquad (0 \cdot \infty = 0)$$

a sum of "height × measure of the base".

> **Lemma 6.1** For nonnegative simple $\varphi$, $\psi$
> (1) however we write $\varphi = \sum_j b_j 1_{B_j}$ ($b_j \ge 0$, $B_j$ disjoint), $\int\varphi = \sum_j b_j\mu(B_j)$
> (2) for $a, b \ge 0$, $\int(a\varphi + b\psi) = a\int\varphi + b\int\psi$
> (3) if $\varphi \le \psi$ then $\int\varphi \le \int\psi$

**Proof** (1) $A_i$ is the union of the $B_j$ on which the value is $a_i$, so by finite additivity $a_i\mu(A_i) = \sum_{b_j = a_i}b_j\mu(B_j)$. (2) Write both using the disjoint sets $A_i \cap B_j$ (the $A_i$ of $\varphi$ and the $B_j$ of $\psi$); there $a\varphi + b\psi$ equals $aa_i + bb_j$. By (1)

$$\int(a\varphi + b\psi) = \sum_{i,j}(aa_i + bb_j)\mu(A_i \cap B_j) = a\sum_i a_i\mu(A_i) + b\sum_j b_j\mu(B_j)$$

(3) With the same splitting, $a_i \le b_j$ on each nonempty $A_i \cap B_j$. ∎

## Integrals of nonnegative measurable functions

**Definition** For measurable $f: X \to [0, \infty]$

$$\int f\,d\mu = \sup\Big\{\int\varphi\,d\mu \ \Big|\ \varphi \text{ simple},\ 0 \le \varphi \le f\Big\}$$

and for $A \in \mathcal{F}$, $\int_A f\,d\mu = \int f1_A\,d\mu$. By Lemma 6.1 (3) this agrees with the earlier definition for simple functions, and $f \le g$ implies $\int f \le \int g$.

> **Theorem 6.2** (monotone convergence theorem) If measurable $0 \le f_1 \le f_2 \le \cdots$ converge pointwise to $f$, then
> $$\int f_n\,d\mu \uparrow \int f\,d\mu$$

**Proof** $f$ is measurable (Theorem 5.4). The $\int f_n$ increase, and $f_n \le f$ gives a limit $L \le \int f$. For the reverse, take a simple $0 \le \varphi = \sum a_i 1_{A_i} \le f$ and $0 < c < 1$, and put

$$E_n = \{f_n \ge c\varphi\}$$

The $E_n$ increase and $E_n \uparrow X$ (if $\varphi(x) = 0$, $x$ is in from the start; if $\varphi(x) > 0$, then $f(x) \ge \varphi(x) > c\varphi(x)$ and $f_n(x) \to f(x)$, so eventually $f_n(x) \ge c\varphi(x)$). Hence

$$\int f_n \ge \int_{E_n}f_n \ge c\int_{E_n}\varphi = c\sum_i a_i\,\mu(A_i \cap E_n) \xrightarrow{n \to \infty} c\sum_i a_i\,\mu(A_i) = c\int\varphi$$

(continuity of measure from below). So $L \ge c\int\varphi$; letting $c \uparrow 1$ and taking the sup over $\varphi$ gives $L \ge \int f$. ∎

This is our first result of the form **limits and integrals may be interchanged**, with no uniform convergence needed. Using the $\varphi_n \uparrow f$ of Theorem 5.5, we can compute $\int f = \lim\int\varphi_n$.

> **Corollary 6.3** For nonnegative measurable functions (1) $\int(af + bg) = a\int f + b\int g$ ($a, b \ge 0$)　(2) $\int\sum_n f_n = \sum_n\int f_n$

**Proof** (1) Take $\varphi_n \uparrow f$, $\psi_n \uparrow g$ by Theorem 5.5; then $a\varphi_n + b\psi_n \uparrow af + bg$. Let $n \to \infty$ in Lemma 6.1 (2) (Theorem 6.2). (2) Apply (1) to the partial sums and Theorem 6.2 to partial sums $\uparrow \sum f_n$. ∎

> **Proposition 6.4** For measurable $f \ge 0$
> (1) (Markov's inequality) for $t > 0$, $\mu(f \ge t) \le \frac{1}{t}\int f\,d\mu$
> (2) $\int f = 0 \iff f = 0$ a.e.　(3) $\int f < \infty \implies f < \infty$ a.e.

**Proof** (1) Integrate $t\,1_{\{f \ge t\}} \le f$. (2) ⇒: $\mu(f > \frac{1}{n}) \le n\int f = 0$ and $\{f > 0\} = \bigcup_n\{f > \frac{1}{n}\}$. ⇐: $f \le \infty \cdot 1_{\{f > 0\}}$, and $\infty \cdot 1_N$ has integral $\infty \cdot 0 = 0$ (Theorem 6.2 for $n1_N \uparrow \infty \cdot 1_N$). (3) $\mu(f = \infty) \le \mu(f \ge t) \le \frac{1}{t}\int f \to 0$. ∎

By (2), **changing values on a null set does not change the integral**.

## Integrable functions

**Definition** A measurable $f$ with $\int\lvert f\rvert\,d\mu < \infty$ is **integrable**; the set of these is $L^1(\mu)$. With $f^+ = \max(f, 0)$, $f^- = \max(-f, 0)$ ($f = f^+ - f^-$, $\lvert f\rvert = f^+ + f^-$),

$$\int f\,d\mu = \int f^+\,d\mu - \int f^-\,d\mu$$

> **Theorem 6.5** If $f, g \in L^1$ and $a, b \in \mathbb{R}$, then $af + bg \in L^1$ and $\int(af + bg) = a\int f + b\int g$. Also $\left\lvert\int f\right\rvert \le \int\lvert f\rvert$.

**Proof** $\lvert af + bg\rvert \le \lvert a\rvert\lvert f\rvert + \lvert b\rvert\lvert g\rvert$ and Corollary 6.3 give integrability. $\int af = a\int f$ for $a \ge 0$ is from the definition, and $\int(-f) = -\int f$ from $(-f)^\pm = f^\mp$. For the sum, with $h = f + g$,

$$h^+ - h^- = f^+ - f^- + g^+ - g^- \implies h^+ + f^- + g^- = h^- + f^+ + g^+$$

Both sides are nonnegative, so Corollary 6.3 integrates them; all terms are finite, so rearranging gives $\int h = \int f + \int g$. Finally $\left\lvert\int f\right\rvert = \left\lvert\int f^+ - \int f^-\right\rvert \le \int f^+ + \int f^-$. ∎

- Counting measure on $\mathbb{N}$: $\int f\,d\mu = \sum_n f(n)$ (an absolutely convergent series)
- Dirac measure: $\int f\,d\delta_x = f(x)$
- Lebesgue measure: $\int 1_{\mathbb{Q}}\,d\lambda = 1 \cdot \lambda(\mathbb{Q}) = 0$. Functions that were not Riemann integrable can be integrated

## Relation to the Riemann integral

> **Theorem 6.6** If a bounded $f$ is Riemann integrable on $[a, b]$, it is integrable with respect to (completed) Lebesgue measure and the two integrals are equal.

**Proof** Take partitions $P_n$ of $[a, b]$ that get finer (each contains the previous points) with mesh $\to 0$. Let $\ell_n$, $u_n$ be the step functions taking the infimum and supremum of $f$ on each subinterval. Then $\ell_n \uparrow$, $u_n \downarrow$, $\ell_n \le f \le u_n$, and

$$\int\ell_n\,d\lambda = L(P_n) \to I, \qquad \int u_n\,d\lambda = U(P_n) \to I$$

($L$, $U$ are the lower and upper sums and $I$ the Riemann integral; endpoints have measure 0, so the step functions integrate to the lower and upper sums). $\ell = \lim\ell_n$ and $u = \lim u_n$ are Borel measurable with $\ell \le f \le u$. With $\lvert f\rvert \le M$, Theorem 6.2 applied to $\ell_n + M \uparrow \ell + M$ and $M - u_n \uparrow M - u$ gives $\int\ell = \int u = I$. Since $u - \ell \ge 0$ has integral 0, Proposition 6.4 (2) gives $\ell = u$ a.e., hence $f = \ell$ a.e. ($f$ is measurable for the completion) and $\int f\,d\lambda = I$. ∎

From now on, $\int_a^b f(x)\,dx$ means the Lebesgue integral. Improper integrals of $f \ge 0$ are also covered: by monotone convergence, $\int_0^\infty f\,dx = \lim_{N}\int_0^N f\,dx$.

## Image measures and densities

> **Theorem 6.7** (change of variables) Let $T: (X, \mathcal{F}) \to (Y, \mathcal{G})$ be a measurable map and $\nu = \mu \circ T^{-1}$ ($\nu(B) = \mu(T^{-1}(B))$, the **image measure**). If $g \ge 0$ is measurable, or $g \circ T \in L^1(\mu)$, then
> $$\int_Y g\,d\nu = \int_X g \circ T\,d\mu$$

**Proof** For $g = 1_B$ both sides are $\mu(T^{-1}(B))$. Simple functions are linear combinations (Lemma 6.1). For $g \ge 0$ take simple $\varphi_n \uparrow g$; then $\varphi_n \circ T \uparrow g \circ T$, and Theorem 6.2 applies to both sides. For general $g$ split into $g^\pm$. ∎

In probability this is $E[g(X)] = \int g\,dP_X$: **the expectation depends only on the distribution of the values**.

> **Theorem 6.8** For measurable $f \ge 0$, $\nu(A) = \int_A f\,d\mu$ is a measure, and $\int g\,d\nu = \int gf\,d\mu$ for measurable $g \ge 0$.

**Proof** For disjoint $A_n$, $1_{\bigcup A_n}f = \sum_n 1_{A_n}f$, so Corollary 6.3 (2) gives countable additivity. The second part is the definition for $g = 1_A$, linear combinations for simple functions, and Theorem 6.2 in general. ∎

$f$ is the **density** of $\nu$ with respect to $\mu$. A probability distribution with a density, $P(X \in A) = \int_A f(x)\,dx$, is of this kind.

## Exercises

```quiz
Q: For $\varphi = 2 \cdot 1_{[0, 3]} + 5 \cdot 1_{[1, 2]}$, what is $\int\varphi\,d\lambda$?
A: 11
E: By Lemma 6.1 (2), $2 \cdot 3 + 5 \cdot 1$.

Q: For counting measure on $\mathbb{N} = \{1, 2, \dots\}$, what is the integral of $f(n) = 2^{-n}$?
A: 1

Q: For $\mu = \delta_1 + \delta_2$, what is $\int x^2\,d\mu(x)$?
A: 5

Q: What is $\int_{[0, 1]}1_{\mathbb{Q}^c}\,d\lambda$?
A: 1
E: $1_{\mathbb{Q}^c} = 1$ a.e.

Q: If $f \ge 0$ and $\int f\,d\mu = 3$, what upper bound does Markov's inequality give for $\mu(f \ge 6)$?
A: 0.5 | 1/2
```

```proof
Q: Show with $f_n = 1_{[n, \infty)}$ (Lebesgue measure) that monotone convergence fails for decreasing sequences. Also show that if $f_1 \ge f_2 \ge \cdots \ge 0$ and $\int f_1 < \infty$, then $\int f_n \to \int\lim f_n$.
---
$f_n \downarrow 0$, but $\int f_n = \infty$, which does not tend to $0$. For the second part let $f = \lim f_n$; then $f_1 - f_n \uparrow f_1 - f$ (since $\int f_1 < \infty$, $f_1 < \infty$ a.e.; set it to 0 outside). Monotone convergence and Theorem 6.5 give

$$\int f_1 - \int f_n = \int(f_1 - f_n) \to \int(f_1 - f) = \int f_1 - \int f$$

and since $\int f_1$ is finite we may subtract: $\int f_n \to \int f$.
```

```proof
Q: Compute $\int_0^1 \frac{1}{\sqrt{x}}\,dx$ using the monotone convergence theorem.
---
$f_n = x^{-1/2}1_{[1/n, 1]} \uparrow x^{-1/2}1_{(0, 1]}$, and $\{0\}$ has measure 0. $f_n$ is continuous on $[\frac{1}{n}, 1]$, so by Theorem 6.6 it can be computed as a Riemann integral:

$$\int f_n\,d\lambda = \Big[2\sqrt{x}\Big]_{1/n}^{1} = 2 - \frac{2}{\sqrt{n}} \to 2$$

By monotone convergence, $\int_0^1 x^{-1/2}\,dx = 2$.
```

```proof
Q: Show that if measurable $f_n \ge 0$ satisfy $\sum_n\int f_n\,d\mu < \infty$, then $\sum_n f_n(x)$ converges a.e. and $f_n \to 0$ a.e.
---
By Corollary 6.3 (2), $\int\sum_n f_n = \sum_n\int f_n < \infty$. By Proposition 6.4 (3), $\sum_n f_n < \infty$ a.e. The terms of a convergent series tend to 0, so $f_n \to 0$ a.e.
```
