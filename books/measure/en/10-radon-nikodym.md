# 10. Signed measures and the Radon–Nikodym theorem

In Theorem 6.8 we built a measure $\nu(A) = \int_A f\,d\mu$ from a density $f$. This chapter goes the other way: **when does a measure $\nu$ have a density?** The answer is "when every $\mu$-null set is also $\nu$-null", and conditional expectation in probability is built on this theorem.

## Absolute continuity and singularity

**Definition** For measures $\mu$, $\nu$ on $\mathcal{F}$
- if $\mu(A) = 0 \implies \nu(A) = 0$, then $\nu$ is **absolutely continuous** with respect to $\mu$, written $\nu \ll \mu$
- if there is $S$ with $\mu(S) = 0$ and $\nu(S^c) = 0$, then $\nu$ and $\mu$ are **mutually singular**, written $\nu \perp \mu$

If $\nu(A) = \int_A f\,d\mu$, then $\nu \ll \mu$. $\delta_0 \perp \lambda$ ($S = \{0\}$), and a distribution living on the Cantor set (Chapter 4) is also singular to $\lambda$.

> **Theorem 10.1** (Radon–Nikodym theorem) Let $\mu$, $\nu$ be σ-finite measures with $\nu \ll \mu$. Then there is a measurable $f \ge 0$ with
> $$\nu(A) = \int_A f\,d\mu \quad (\text{all } A \in \mathcal{F})$$
> unique $\mu$-a.e. We write $f = \frac{d\nu}{d\mu}$, the **Radon–Nikodym derivative**.

> **Theorem 10.2** (Lebesgue decomposition) If $\mu$, $\nu$ are σ-finite, then $\nu$ splits uniquely as $\nu = \nu_a + \nu_s$ with $\nu_a \ll \mu$ and $\nu_s \perp \mu$.

## Von Neumann's proof

We prove both theorems at once with the representation theorem in $L^2$ (Theorem 9.6).

**Proof** First let $\mu$, $\nu$ be finite. Put $\rho = \mu + \nu$ and consider the linear map $\varphi(h) = \int h\,d\nu$ on $L^2(\rho)$. By Cauchy–Schwarz

$$\lvert\varphi(h)\rvert \le \int\lvert h\rvert\,d\rho \le \rho(X)^{1/2}\lVert h\rVert_{L^2(\rho)}$$

so it is continuous (since $\nu \le \rho$, functions equal $\rho$-a.e. have the same $\nu$-integral, so $\varphi$ is well defined on $L^2(\rho)$). By Theorem 9.6 there is $g \in L^2(\rho)$ with

$$\int h\,d\nu = \int hg\,d\rho \quad (h \in L^2(\rho)) \qquad (*)$$

With $h = 1_A$, $0 \le \nu(A) = \int_A g\,d\rho \le \rho(A)$, so $0 \le g \le 1$ $\rho$-a.e.; after modification, $0 \le g \le 1$ everywhere. $(*)$ can be written

$$\int h(1 - g)\,d\nu = \int hg\,d\mu \qquad (**)$$

which holds for bounded $h$, and by $h \wedge n \uparrow h$ and monotone convergence for every measurable $h \ge 0$.

Let $S = \{g = 1\}$; putting $h = 1_S$ gives $0 = \mu(S)$. With $\nu_s(A) = \nu(A \cap S)$ and $\nu_a(A) = \nu(A \setminus S)$ we have $\nu_s \perp \mu$. Next put $h = 1_{A \setminus S}(1 + g + \cdots + g^{n-1})$:

$$\int_{A \setminus S}(1 - g^n)\,d\nu = \int_{A \setminus S}g(1 + g + \cdots + g^{n-1})\,d\mu$$

On $S^c$, $0 \le g < 1$, so $g^n \downarrow 0$. Monotone convergence on both sides gives, with $f = \frac{g}{1 - g}1_{S^c}$,

$$\nu_a(A) = \nu(A \setminus S) = \int_A f\,d\mu$$

So $\nu_a \ll \mu$, and we have the Lebesgue decomposition. If $\nu \ll \mu$, then $\mu(S) = 0$ gives $\nu(S) = 0$, so $\nu = \nu_a$: the Radon–Nikodym theorem.

**Uniqueness** If $f$ and $f'$ are both densities, then on $A = \{f > f'\}$, $\int_A(f - f')\,d\mu = 0$ (we may subtract since $\nu$ is finite). The integrand is positive on $A$, so $\mu(A) = 0$ (Proposition 6.4); the reverse is the same. For the decomposition, if $\nu_a + \nu_s = \nu_a' + \nu_s'$ and $S$, $S'$ are the sets for $\nu_s$, $\nu_s'$, then $N = S \cup S'$ has $\mu(N) = 0$, so

$$\nu_s(A) = \nu_s(A \cap N) = \nu(A \cap N) = \nu_s'(A \cap N) = \nu_s'(A)$$

($\nu_a$, $\nu_a'$ vanish on $N$). Since $\nu$ is finite, $\nu_a = \nu_a'$ follows.

**σ-finite case** Split $X$ into disjoint $X_m$ of finite measure for both $\mu$ and $\nu$ (intersect the two sequences), apply the above on each $X_m$, and set $f = \sum_m f_m1_{X_m}$. ∎

σ-finiteness cannot be dropped (see the exercises).

### Example 10-1

On $[0, 1]$ let $\nu = \lambda + \delta_{1/2}$. Its Lebesgue decomposition with respect to $\lambda$ is $\nu_a = \lambda$, $\nu_s = \delta_{1/2}$ ($S = \{\frac{1}{2}\}$). If $\nu(A) = \int_A 2x\,dx$, then $\frac{d\nu}{d\lambda} = 2x$. With respect to counting measure $c$ on $\mathbb{N}$, every measure satisfies $\nu \ll c$, with $\frac{d\nu}{dc}(n) = \nu(\{n\})$.

## Signed measures

**Definition** $\nu: \mathcal{F} \to \mathbb{R}$ with $\nu(\varnothing) = 0$ that is countably additive ($\nu(\bigcup A_n) = \sum\nu(A_n)$ for disjoint $A_n$) is a **finite signed measure**. The sum does not depend on the order, so it converges absolutely.

A set $P$ with $\nu(B) \ge 0$ for all measurable $B \subset P$ is a **positive set**; with $\le 0$ it is a **negative set**.

> **Lemma 10.3** If $\nu(A) < 0$, then $A$ contains a negative set $N$ with $\nu(N) \le \nu(A)$.

**Proof** Greedily remove the positive parts of $A$. Let $A_0 = A$, $t_k = \sup\{\nu(B) \mid B \subset A_{k-1}\} \ge 0$, choose $B_k \subset A_{k-1}$ with $\nu(B_k) \ge \min(\frac{t_k}{2}, 1)$, and let $A_k = A_{k-1} \setminus B_k$. The $B_k$ are disjoint, so $\sum\nu(B_k) = \nu(\bigcup B_k)$ is finite; hence $\nu(B_k) \to 0$ and $t_k \to 0$. A subset $B$ of $N = \bigcap_k A_k$ lies in every $A_{k-1}$, so $\nu(B) \le t_k \to 0$. Thus $N$ is negative, and $\nu(N) = \nu(A) - \sum\nu(B_k) \le \nu(A)$. ∎

> **Theorem 10.4** (Hahn decomposition theorem) For a finite signed measure $\nu$, $X$ splits as $X = P \cup N$ (disjoint) with $P$ positive and $N$ negative.

**Proof** Let $m = \inf\{\nu(N) \mid N \text{ negative}\}$ and take negative $N_k$ with $\nu(N_k) \to m$. $N = \bigcup N_k$ is negative (split a subset along $N_k \setminus \bigcup_{j<k}N_j$), and $\nu(N) = \nu(N_k) + \nu(N \setminus N_k) \le \nu(N_k)$, so $\nu(N) = m$. If $P = N^c$ were not positive, there would be $B \subset P$ with $\nu(B) < 0$, and Lemma 10.3 would give a negative $N' \subset B$ with $\nu(N') < 0$. Then $N \cup N'$ is negative with $\nu(N \cup N') = m + \nu(N') < m$, a contradiction. ∎

**Jordan decomposition** With $\nu^+(A) = \nu(A \cap P)$ and $\nu^-(A) = -\nu(A \cap N)$, $\nu^\pm$ are finite measures and

$$\nu = \nu^+ - \nu^-, \qquad \nu^+ \perp \nu^-$$

$\lvert\nu\rvert = \nu^+ + \nu^-$ is the **total variation**. If $\nu(A) = \int_A f\,d\mu$ ($f \in L^1$), then $P = \{f \ge 0\}$ and $\nu^\pm(A) = \int_A f^\pm\,d\mu$.

> **Corollary 10.5** Let $\mu$ be σ-finite and $\nu$ a finite signed measure with $\mu(A) = 0 \implies \nu(A) = 0$. Then there is $f \in L^1(\mu)$ with $\nu(A) = \int_A f\,d\mu$ for all $A$, and $f$ is unique $\mu$-a.e.

**Proof** With the Hahn decomposition, $\mu(A) = 0$ implies $\mu(A \cap P) = 0$ and so $\nu^+(A) = 0$; that is, $\nu^\pm \ll \mu$. Apply Theorem 10.1 to each and set $f = \frac{d\nu^+}{d\mu} - \frac{d\nu^-}{d\mu}$. Since $\nu^\pm$ are finite, $f \in L^1$. Uniqueness is as in Theorem 10.1. ∎

In Chapter 9 of the probability textbook, conditional expectation is built from this corollary.

## Exercises

```quiz
Q: On $[0, 1]$ with $\nu(A) = 2\lambda(A \cap [0, \frac{1}{2}])$, what is the value of $\frac{d\nu}{d\lambda}$ at $x = \frac{1}{4}$?
A: 2

Q: On $\{0, 1, 2\}$ with $\mu = \delta_0 + \delta_1 + \delta_2$ and $\nu = 3\delta_1 + \delta_2$, what is $\frac{d\nu}{d\mu}(1)$?
A: 3

Q: Is $\delta_0$ absolutely continuous with respect to Lebesgue measure $\lambda$ (yes/no)?
A: no
E: $\lambda(\{0\}) = 0$ but $\delta_0(\{0\}) = 1$.

Q: In the Lebesgue decomposition of $\nu = \lambda + \delta_0$ on $\mathbb{R}$ with respect to $\lambda$, what is $\nu_s((0, 1])$?
A: 0
E: $\nu_s = \delta_0$.

Q: On $[-1, 1]$ with $\nu(A) = \int_A x\,dx$, what is $\nu^-([-1, 1])$?
A: 0.5 | 1/2
E: $N = [-1, 0)$, so it is $\int_{-1}^0\lvert x\rvert\,dx$.
```

```proof
Q: (chain rule) Show that for σ-finite measures with $\lambda \ll \nu \ll \mu$, $\frac{d\lambda}{d\mu} = \frac{d\lambda}{d\nu}\frac{d\nu}{d\mu}$ ($\mu$-a.e.).
---
$\lambda \ll \mu$ is clear. Apply the second part of Theorem 6.8 ($\int g\,d\nu = \int g\frac{d\nu}{d\mu}\,d\mu$) to $g = 1_A\frac{d\lambda}{d\nu}$:

$$\lambda(A) = \int_A\frac{d\lambda}{d\nu}\,d\nu = \int_A\frac{d\lambda}{d\nu}\frac{d\nu}{d\mu}\,d\mu$$

The uniqueness in Theorem 10.1 gives the result.
```

```proof
Q: Let $\nu$ be a finite measure. Show that $\nu \ll \mu$ is equivalent to "for every $\varepsilon > 0$ there is $\delta > 0$ with $\mu(A) < \delta \implies \nu(A) < \varepsilon$".
---
The latter implies the former: if $\mu(A) = 0$, then $\nu(A) < \varepsilon$ for every $\varepsilon$. For the converse argue by contradiction. Suppose for some $\varepsilon$ there are $A_n$ with $\mu(A_n) < 2^{-n}$ and $\nu(A_n) \ge \varepsilon$, and let $B = \limsup A_n$. Since $\sum\mu(A_n) < \infty$, Borel–Cantelli (Theorem 2.2) gives $\mu(B) = 0$. On the other hand $\nu$ is finite, so continuity from above applies:

$$\nu(B) = \lim_k\nu\Big(\bigcup_{n \ge k}A_n\Big) \ge \varepsilon$$

contradicting $\nu \ll \mu$.
```

```proof
Q: On $[0, 1]$ let $\lambda$ be Lebesgue measure and $c$ counting measure. Show that $\lambda \ll c$ but there is no $f$ with $\lambda(A) = \int_A f\,dc$.
---
$c(A) = 0$ only for $A = \varnothing$, so $\lambda \ll c$. If $f$ existed, then for $A = \{x\}$, $0 = \lambda(\{x\}) = \int_{\{x\}}f\,dc = f(x)$. So $f = 0$ and $\lambda([0, 1]) = 0$, a contradiction. Since $c$ is not σ-finite, Theorem 10.1 does not apply.
```
