# 4. Lebesgue measure

We extend the length of intervals to all of $\mathcal{B}(\mathbb{R})$ using the extension theorem of Chapter 3. Slightly more generally, we build, from a monotone function $F$, the measure with "weight of $(a, b]$ $= F(b) - F(a)$". $F(x) = x$ gives Lebesgue measure; in probability, $F$ is a distribution function.

## The algebra of intervals

Let $F: \mathbb{R} \to \mathbb{R}$ be nondecreasing and right-continuous, and put $F(\pm\infty) = \lim_{x \to \pm\infty}F(x)$ (possibly $\pm\infty$). On the algebra $\mathcal{A}_0$ of Chapter 1 (finite disjoint unions of intervals $(a, b]$ with $-\infty \le a < b \le \infty$, reading $(a, \infty]$ as $(a, \infty)$) define

$$\mu_0\Big(\bigcup_{i=1}^{m}(a_i, b_i]\Big) = \sum_{i=1}^{m}\big(F(b_i) - F(a_i)\big)$$

If one interval is split into finitely many, ordering the endpoints $a = c_0 < c_1 < \cdots < c_k = b$ makes the sum telescope to $F(b) - F(a)$. Comparing two representations through a common refinement shows that $\mu_0$ is well defined and finitely additive. Finite additivity also makes it monotone and finitely subadditive on $\mathcal{A}_0$ (as in the proof of Theorem 2.1).

> **Lemma 4.1** $\mu_0$ is a premeasure on $\mathcal{A}_0$.

**Proof** If $A = \bigcup_n A_n$ (disjoint, all in $\mathcal{A}_0$), split $A$ and the $A_n$ into intervals, and then into intersections of intervals (again of the form $(a, b]$). This reduces to **the case of a single interval $(a, b] = \bigcup_n (a_n, b_n]$ (disjoint)**.

**$\ge$**: for every $N$, $(a_1, b_1], \dots, (a_N, b_N]$ are disjoint intervals inside $(a, b]$, so finite additivity and monotonicity give $\sum_{n \le N}(F(b_n) - F(a_n)) \le F(b) - F(a)$.

**$\le$**: first let $a$, $b$ be finite and $\varepsilon > 0$. By right-continuity of $F$ there are $\delta > 0$ (with $a + \delta < b$) and $\delta_n > 0$ with

$$F(a + \delta) < F(a) + \varepsilon, \qquad F(b_n + \delta_n) < F(b_n) + \varepsilon 2^{-n}$$

The **compact set** $[a + \delta, b]$ is covered by the open intervals $(a_n, b_n + \delta_n)$, hence by finitely many, $n \le N$. Then $(a + \delta, b] \subset \bigcup_{n \le N}(a_n, b_n + \delta_n]$, and finite subadditivity gives

$$F(b) - F(a + \delta) \le \sum_{n \le N}\big(F(b_n + \delta_n) - F(a_n)\big) \le \sum_{n=1}^{\infty}\big(F(b_n) - F(a_n)\big) + \varepsilon$$

So $F(b) - F(a) \le \sum_n(F(b_n) - F(a_n)) + 2\varepsilon$. If $a = -\infty$ or $b = \infty$, apply this to $(a, b] \cap (-M, M]$ (the right-hand side only gets smaller) and let $M \to \infty$. ∎

**Reducing infinitely many to finitely many by compactness (Heine–Borel)** is the heart of this lemma.

> **Theorem 4.2** For nondecreasing right-continuous $F$ there is exactly one measure $\mu_F$ on $\mathcal{B}(\mathbb{R})$ with $\mu_F((a, b]) = F(b) - F(a)$ for all $a < b$.

**Proof** Existence by Lemma 4.1 and the extension theorem (Theorem 3.2). Uniqueness because $\mu_0((-n, n]) < \infty$ makes it σ-finite. ∎

$\mu_F$ is the **Lebesgue–Stieltjes measure**; for $F(x) = x$ it is **Lebesgue measure** $\lambda$, and the elements of $\mathcal{M}$ in Theorem 3.1 are the **Lebesgue measurable sets**. Continuity from above ($(x - \frac{1}{n}, x] \downarrow \{x\}$) gives

$$\mu_F(\{x\}) = F(x) - F(x-)$$

so the jumps of $F$ are the point masses. Conversely, a measure $\mu$ on $\mathcal{B}(\mathbb{R})$ that is finite on bounded intervals equals $\mu_F$ for $F(x) = \mu((0, x])$ ($x \ge 0$), $-\mu((x, 0])$ ($x < 0$) (Theorem 2.3).

## Properties of Lebesgue measure

> **Proposition 4.3** (1) $\lambda(\{x\}) = 0$. Countable sets have measure 0; in particular $\lambda(\mathbb{Q}) = 0$
> (2) For $A \in \mathcal{B}(\mathbb{R})$ and $t \in \mathbb{R}$, $\lambda(A + t) = \lambda(A)$ (translation invariance)
> (3) For $c \ne 0$, $\lambda(cA) = \lvert c\rvert\lambda(A)$

**Proof** (1) $\lambda(\{x\}) = x - x = 0$; countable sets by countable additivity. (2) $x \mapsto x + t$ is a homeomorphism, so it maps open sets to open sets and Borel sets to Borel sets. $\nu(A) = \lambda(A + t)$ is a measure with $\nu((a, b]) = (b + t) - (a + t) = b - a$. By the uniqueness in Theorem 4.2, $\nu = \lambda$. (3) For $\nu(A) = \lambda(cA)/\lvert c\rvert$: if $c > 0$, $c(a, b] = (ca, cb]$; if $c < 0$, it is $[cb, ca)$; by (1) both have length $\lvert c\rvert(b - a)$. Uniqueness again. ∎

The outer measure $\lambda^*$ is also translation invariant (shift the covers), so the family $\mathcal{M}$ of Lebesgue measurable sets and $\lambda$ on it are translation invariant too.

### Example 4-1 (the Cantor set)

Remove the open middle third from $C_0 = [0, 1]$ to get $C_1 = [0, \frac{1}{3}] \cup [\frac{2}{3}, 1]$, repeat in each interval to get $C_n$ ($2^n$ intervals of length $3^{-n}$), and put $C = \bigcap_n C_n$.

$$\lambda(C) \le \lambda(C_n) = \Big(\frac{2}{3}\Big)^n \to 0$$

so $\lambda(C) = 0$. On the other hand, $C$ is the set of numbers whose ternary expansion uses only the digits 0 and 2, and matching sequences of $0, 2$ with binary sequences of $0, 1$ shows it has the cardinality of $[0, 1]$ (uncountable). **Uncountable sets can have measure 0.**

## Regularity

> **Theorem 4.4** For a Lebesgue measurable set $A$
> $$\lambda(A) = \inf\{\lambda(U) \mid U \supset A,\ U \text{ open}\} = \sup\{\lambda(K) \mid K \subset A,\ K \text{ compact}\}$$

**Proof** **From outside**: we may assume $\lambda(A) < \infty$. Since $\lambda(A) = \lambda^*(A)$, there is a cover by intervals $A \subset \bigcup(a_n, b_n]$ with $\sum(b_n - a_n) \le \lambda(A) + \varepsilon$. Then $U = \bigcup(a_n, b_n + \varepsilon 2^{-n})$ is an open set containing $A$ with $\lambda(U) \le \lambda(A) + 2\varepsilon$.

**From inside**: first let $A \subset [-M, M]$. Apply "from outside" to $[-M, M] \setminus A$ to get an open $U \supset [-M, M] \setminus A$ with $\lambda(U) \le \lambda([-M, M] \setminus A) + \varepsilon$. $K = [-M, M] \setminus U$ is closed and bounded, hence compact, $K \subset A$, and

$$\lambda(K) \ge 2M - \lambda(U) \ge 2M - \lambda([-M, M] \setminus A) - \varepsilon = \lambda(A) - \varepsilon$$

For general $A$ use $A \cap [-M, M] \uparrow A$ and continuity from below. ∎

## A non-measurable set

> **Theorem 4.5** (Vitali) $[0, 1]$ has a subset that is not Lebesgue measurable.

**Proof** $x \sim y \iff x - y \in \mathbb{Q}$ is an equivalence relation on $[0, 1]$. Let $V$ contain exactly one element of each equivalence class (**axiom of choice**). With $Q = \mathbb{Q} \cap [-1, 1]$:

- For $q \ne q'$ in $Q$, $(V + q) \cap (V + q') = \emptyset$: if $v + q = v' + q'$, then $v - v' \in \mathbb{Q}$, so they are in the same class and $v = v'$, hence $q = q'$
- $[0, 1] \subset \bigcup_{q \in Q}(V + q) \subset [-1, 2]$: for $x \in [0, 1]$ with class representative $v$, $x - v \in Q$

If $V$ were measurable, translation invariance would give $\lambda(V + q) = \lambda(V)$. $Q$ is countable, so countable additivity gives

$$1 \le \sum_{q \in Q}\lambda(V) \le 3$$

If $\lambda(V) = 0$ the left inequality fails; if $\lambda(V) > 0$ the sum is $\infty$ and the right one fails. Contradiction. ∎

This is why measures are defined on σ-algebras rather than on all subsets.

## Exercises

```quiz
Q: What is $\lambda(\mathbb{Q} \cap [0, 1])$?
A: 0

Q: What is $\lambda\left(\bigcup_{n \ge 1}(n, n + 2^{-n})\right)$?
A: 1
E: The intervals are disjoint, so the measure is $\sum 2^{-n} = 1$.

Q: What is the total length of the open intervals removed from $[0, 1]$ to make the Cantor set?
A: 1
E: $\frac{1}{3} + \frac{2}{9} + \frac{4}{27} + \cdots = \frac{1/3}{1 - 2/3} = 1$.

Q: For $F(x) = x + 1_{[0, \infty)}(x)$, what is $\mu_F([0, 1])$?
A: 2
E: $\mu_F = \lambda + \delta_0$: $\mu_F(\{0\}) = F(0) - F(0-) = 1$ plus length 1.

Q: For $F(x) = \lfloor x\rfloor$ (the greatest integer at most $x$), what is $\mu_F((0, 3.5])$?
A: 3
E: $F(3.5) - F(0) = 3$. $\mu_F$ puts weight 1 on each integer.
```

```proof
Q: For a finite measure $\mu$, show that $F(x) = \mu((-\infty, x])$ is right-continuous and $\mu(\{x\}) = F(x) - F(x-)$.
---
If $x_n \downarrow x$, then $(-\infty, x_n] \downarrow (-\infty, x]$, and since $\mu$ is finite, continuity from above gives $F(x_n) \to F(x)$. As $F$ is monotone, this is right-continuity. If $x_n \uparrow x$ ($x_n < x$), then $(-\infty, x_n] \uparrow (-\infty, x)$, and continuity from below gives $F(x-) = \mu((-\infty, x))$. Hence $\mu(\{x\}) = \mu((-\infty, x]) - \mu((-\infty, x)) = F(x) - F(x-)$.
```

```proof
Q: Show directly with covers by intervals that a countable set $\{x_1, x_2, \dots\}$ has Lebesgue outer measure 0.
---
Given $\varepsilon > 0$, $x_n \in (x_n - \varepsilon 2^{-n-1}, x_n + \varepsilon 2^{-n-1}]$, so

$$\lambda^*(\{x_1, x_2, \dots\}) \le \sum_n \varepsilon 2^{-n} = \varepsilon$$

Since $\varepsilon$ is arbitrary, it is 0. The Cantor set (Example 4-1) shows the converse (measure 0 implies countable) is false.
```

```proof
Q: For a Lebesgue measurable set $A$ with $\lambda(A) < \infty$, show that $f(x) = \lambda(A \cap (-\infty, x])$ satisfies $\lvert f(x) - f(y)\rvert \le \lvert x - y\rvert$.
---
If $x < y$, then $(-\infty, y] = (-\infty, x] \cup (x, y]$, so

$$0 \le f(y) - f(x) = \lambda(A \cap (x, y]) \le \lambda((x, y]) = y - x$$

In particular $f$ is continuous, and by the intermediate value theorem every $c$ with $0 \le c \le \lambda(A)$ is $\lambda(B)$ for some measurable $B \subset A$.
```
