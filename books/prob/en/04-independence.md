# 4. Independence

What separates probability theory from measure theory is the idea of independence.

## Definition and the π-system criterion

**Definition** Events $A_1, \dots, A_n$ are **independent** if $P(\bigcap_{i \in I}A_i) = \prod_{i \in I}P(A_i)$ for every $I \subset \{1, \dots, n\}$. σ-algebras $\mathcal{F}_1, \dots, \mathcal{F}_n$ are independent if every choice $A_i \in \mathcal{F}_i$ is independent. An infinite family is independent if every finite subfamily is. Random variables $X_i$ are independent if the $\sigma(X_i)$ are.

> **Theorem 4.1** If $\mathcal{P}_1, \dots, \mathcal{P}_n$ are π-systems with $\Omega \in \mathcal{P}_i$ and $P(A_1 \cap \cdots \cap A_n) = \prod_i P(A_i)$ for every choice $A_i \in \mathcal{P}_i$, then $\sigma(\mathcal{P}_1), \dots, \sigma(\mathcal{P}_n)$ are independent.

**Proof** Since $\Omega \in \mathcal{P}_i$, setting some $A_i$ to $\Omega$ gives the product formula for subfamilies too. Fix $A_2, \dots, A_n$ and let $C = A_2 \cap \cdots \cap A_n$. Then

$$\mathcal{D} = \{A \in \mathcal{F} \mid P(A \cap C) = P(A)P(C)\}$$

is a λ-system containing $\mathcal{P}_1$ (if $B \supset A$, $P((B \setminus A) \cap C) = (P(B) - P(A))P(C)$; increasing sequences by continuity). By the π-λ theorem (Measure Theory, Theorem 1.5), $\mathcal{D} \supset \sigma(\mathcal{P}_1)$. Replace $\mathcal{P}_1$ by $\sigma(\mathcal{P}_1)$ (a π-system) and repeat for the second coordinate, and so on. ∎

> **Corollary 4.2** $X_1, \dots, X_n$ are independent $\iff$ $P(X_1 \le x_1, \dots, X_n \le x_n) = \prod_i P(X_i \le x_i)$ for all $x_i$ $\iff$ the joint distribution is the product $P_{X_1} \times \cdots \times P_{X_n}$ of the marginals.

**Proof** The sets $\{X_i \le x\}$ together with $\Omega$ form a π-system generating $\sigma(X_i)$, so Theorem 4.1 applies. A product measure is determined by its values on rectangles (Measure Theory, Theorem 8.3). ∎

By the same idea, **if an independent family is split into disjoint groups, the σ-algebras of the groups are independent** (finite intersections within each group form a π-system). For example, if $X_1, X_2, X_3, X_4$ are independent, then $X_1 + X_2$ and $X_3X_4$ are independent.

> **Theorem 4.3** If $X$ and $Y$ are independent and integrable, then $XY$ is integrable and $E[XY] = E[X]E[Y]$.

**Proof** By Corollary 4.2, $P_{(X, Y)} = P_X \times P_Y$. By Tonelli's theorem

$$E\lvert XY\rvert = \int\!\!\int\lvert x\rvert\lvert y\rvert\,dP_X\,dP_Y = E\lvert X\rvert\,E\lvert Y\rvert < \infty$$

and Fubini's theorem for $xy$ gives $E[XY] = E[X]E[Y]$ by the same computation. ∎

In particular, independence implies $\mathrm{Cov}(X, Y) = 0$ and $\mathrm{Var}(X + Y) = \mathrm{Var}\,X + \mathrm{Var}\,Y$.

## Existence of independent random variables

> **Theorem 4.4** Given probability distributions $\mu_1, \mu_2, \dots$ on $\mathbb{R}$, there are independent $X_1, X_2, \dots$ on $([0, 1], \mathcal{B}, \lambda)$ with $X_k$ distributed as $\mu_k$.

**Proof** The binary digits $\xi_1, \xi_2, \dots$ of Example 1-2 are independent, since $P(\xi_1 = a_1, \dots, \xi_n = a_n) = 2^{-n} = \prod P(\xi_i = a_i)$, and each is a fair coin. Using a bijection $\mathbb{N} \to \mathbb{N} \times \mathbb{N}$, $n \mapsto (k, j)$, split the digits into infinitely many groups and put

$$U_k = \sum_{j \ge 1}\xi_{n(k, j)}2^{-j}$$

The digits of $U_k$ are independent fair coins, so $U_k$ lies in a dyadic interval $[\frac{m}{2^j}, \frac{m+1}{2^j})$ with probability $2^{-j}$. Dyadic intervals (with $\varnothing$) form a π-system generating $\mathcal{B}([0, 1])$, so $U_k$ is uniform (Measure Theory, Theorem 2.3). The groups are disjoint, so $U_1, U_2, \dots$ are independent. Put $X_k = F_k^{-1}(U_k)$ (Theorem 2.2). ∎

Infinite products of general probability spaces can be built with Kolmogorov's extension theorem.

## Distributions of sums

If $X$ and $Y$ are independent with densities $f$ and $g$, then $X + Y$ has the **convolution** $f * g(z) = \int f(z - y)g(y)\,dy$ as its density. By Tonelli's theorem and the translation $x = u - y$,

$$P(X + Y \le z) = \int\Big(\int_{-\infty}^{z - y}f(x)\,dx\Big)g(y)\,dy = \int_{-\infty}^{z}\Big(\int f(u - y)g(y)\,dy\Big)du$$

### Example 4-1

If $X$ and $Y$ are independent with density $e^{-x}$ ($x > 0$), then for $z > 0$, $f * g(z) = \int_0^z e^{-(z - y)}e^{-y}dy = ze^{-z}$ (a gamma distribution).

## The second Borel–Cantelli lemma

> **Theorem 4.5** (Borel–Cantelli lemma II) If the $A_n$ are independent and $\sum P(A_n) = \infty$, then $P(\limsup A_n) = 1$.

**Proof** $\{A_n, \Omega\}$ is a π-system, so by Theorem 4.1 the $\sigma(A_n)$ are independent, and so are the $A_n^c$. Then $1 - x \le e^{-x}$ gives

$$P\Big(\bigcap_{n=k}^{m}A_n^c\Big) = \prod_{n=k}^{m}(1 - P(A_n)) \le \exp\Big(-\sum_{n=k}^{m}P(A_n)\Big) \xrightarrow{m \to \infty} 0$$

So $P(\bigcup_{n \ge k}A_n) = 1$ for every $k$, and the limit of this decreasing sequence, $\limsup A_n$, also has probability $1$. ∎

Together with the first part (Measure Theory, Theorem 2.2: $\sum P(A_n) < \infty \implies P(\limsup A_n) = 0$), for independent events $P(\limsup A_n)$ is $0$ or $1$. If a fair coin is tossed forever, "$r$ heads in a row" almost surely happens infinitely often (disjoint blocks of length $r$ are independent, each with probability $2^{-r}$).

## Kolmogorov's 0-1 law

**Definition** $\mathcal{T} = \bigcap_n\sigma(X_n, X_{n+1}, \dots)$ is the **tail σ-algebra**. It consists of events unaffected by changing finitely many $X_n$, such as $\{\sum X_n \text{ converges}\}$ and $\{\limsup\frac{X_1 + \cdots + X_n}{n} \le c\}$.

> **Theorem 4.6** (Kolmogorov's 0-1 law) If $X_1, X_2, \dots$ are independent, then $P(A) = 0$ or $1$ for $A \in \mathcal{T}$.

**Proof** By grouping, $\sigma(X_1, \dots, X_n)$ and $\sigma(X_{n+1}, \dots)$ are independent. Since $\mathcal{T} \subset \sigma(X_{n+1}, \dots)$, $\mathcal{T}$ is independent of every $\sigma(X_1, \dots, X_n)$. $\bigcup_n\sigma(X_1, \dots, X_n)$ is a π-system generating $\sigma(X_1, X_2, \dots)$, so by Theorem 4.1, $\mathcal{T}$ is independent of $\sigma(X_1, X_2, \dots) \supset \mathcal{T}$. Hence $A \in \mathcal{T}$ is independent of itself: $P(A) = P(A)^2$. ∎

## Exercises

```quiz
Q: If $A$ and $B$ are independent with $P(A) = 0.3$ and $P(B) = 0.5$, what is $P(A \cap B)$?
A: 0.15

Q: If $X$ and $Y$ are independent with $\mathrm{Var}\,X = 2$ and $\mathrm{Var}\,Y = 3$, what is $\mathrm{Var}(X - Y)$?
A: 5

Q: What is the density of $X + Y$ in Example 4-1 at $z = 1$ (to 3 decimal places)?
A: 0.368 | 1/e

Q: A die is rolled twice. What is the probability that both rolls are even?
A: 0.25 | 1/4

Q: If the $A_n$ are independent with $P(A_n) = \frac{1}{n}$, what is $P(\limsup A_n)$?
A: 1
E: $\sum\frac{1}{n} = \infty$, so Theorem 4.5 applies.
```

```proof
Q: Show that if $A$ and $B$ are independent, so are $A$ and $B^c$.
---
$P(A \cap B^c) = P(A) - P(A \cap B) = P(A) - P(A)P(B) = P(A)P(B^c)$.
```

```proof
Q: Toss a coin twice and let $A$ = "first toss heads", $B$ = "second toss heads", $C$ = "both tosses the same". Show that any two of $A$, $B$, $C$ are independent but the three are not.
---
$P(A) = P(B) = P(C) = \frac{1}{2}$. $A \cap B = A \cap C = B \cap C = \{\text{HH}\}$ with probability $\frac{1}{4}$, so any two are independent. But $P(A \cap B \cap C) = \frac{1}{4} \ne \frac{1}{8}$.
```

```proof
Q: Show that if the $X_n$ are independent with $P(X_n > x) = e^{-x}$ ($x \ge 0$), then $\displaystyle\limsup_n\frac{X_n}{\log n} = 1$ a.s.
---
$P(X_n > c\log n) = n^{-c}$. For $c > 1$, $\sum n^{-c} < \infty$, so by Borel–Cantelli I, a.s. $X_n \le c\log n$ for all large $n$, hence $\limsup \le c$. Letting $c \downarrow 1$ (countably many) gives $\limsup \le 1$. For $c = 1$, $\sum n^{-1} = \infty$ and the events are independent, so by Theorem 4.5, $X_n > \log n$ happens infinitely often a.s., and $\limsup \ge 1$.
```
