# 2. Measures

## Definition of a measure

In $[0, \infty]$ we agree that $a + \infty = \infty$ and $0 \cdot \infty = 0$.

**Definition** A map $\mu: \mathcal{F} \to [0, \infty]$ on a measurable space $(X, \mathcal{F})$ is a **measure** if

1. $\mu(\emptyset) = 0$
2. (**countable additivity**) for pairwise disjoint $A_1, A_2, \dots \in \mathcal{F}$, $\mu\left(\bigcup_n A_n\right) = \sum_n \mu(A_n)$

and $(X, \mathcal{F}, \mu)$ is then a **measure space**. If $\mu(X) < \infty$ it is a **finite measure**; if $\mu(X) = 1$ a **probability measure**; if there are $X_n \uparrow X$ with $\mu(X_n) < \infty$ it is **σ-finite**.

| Measure | Definition |
| --- | --- |
| Counting measure | $\mu(A) = $ number of elements of $A$ ($\infty$ if infinite) |
| Dirac measure $\delta_x$ | $\delta_x(A) = 1_A(x)$ |
| Point masses | $\mu = \sum_i p_i\,\delta_{x_i}$ ($p_i \ge 0$), $\mu(A) = \sum_{x_i \in A} p_i$ |
| Lebesgue measure $\lambda$ | The measure on $\mathcal{B}(\mathbb{R})$ with $\lambda((a, b]) = b - a$ (existence in Chapter 4) |

## Basic properties of measures

> **Theorem 2.1** For $A, B, A_n \in \mathcal{F}$
> (1) Finite additivity: if disjoint, $\mu(A \cup B) = \mu(A) + \mu(B)$
> (2) Monotonicity: $A \subset B \implies \mu(A) \le \mu(B)$. If moreover $\mu(A) < \infty$, then $\mu(B \setminus A) = \mu(B) - \mu(A)$
> (3) Countable subadditivity: $\mu\left(\bigcup_n A_n\right) \le \sum_n \mu(A_n)$
> (4) Continuity from below: $A_n \uparrow A \implies \mu(A_n) \uparrow \mu(A)$
> (5) Continuity from above: $A_n \downarrow A$, $\mu(A_1) < \infty \implies \mu(A_n) \downarrow \mu(A)$

**Proof** (1) Countable additivity with $A_1 = A$, $A_2 = B$ and the rest $\emptyset$. (2) $B = A \cup (B \setminus A)$ and (1) give $\mu(B) = \mu(A) + \mu(B \setminus A) \ge \mu(A)$.
(3) **Make them disjoint**: $B_1 = A_1$, $B_n = A_n \setminus (A_1 \cup \cdots \cup A_{n-1})$ are pairwise disjoint, $B_n \subset A_n$, and $\bigcup B_n = \bigcup A_n$. So

$$\mu\Big(\bigcup_n A_n\Big) = \sum_n \mu(B_n) \le \sum_n \mu(A_n)$$

(4) With $A_0 = \emptyset$, the sets $B_n = A_n \setminus A_{n-1}$ are disjoint, $A_n = B_1 \cup \cdots \cup B_n$ and $A = \bigcup B_n$.

$$\mu(A) = \sum_{k=1}^{\infty}\mu(B_k) = \lim_{n\to\infty}\sum_{k=1}^{n}\mu(B_k) = \lim_{n\to\infty}\mu(A_n)$$

(5) Apply (4) and (2) to $A_1 \setminus A_n \uparrow A_1 \setminus A$: $\mu(A_1) - \mu(A_n) \to \mu(A_1) - \mu(A)$. The subtraction is allowed because $\mu(A_1) < \infty$. ∎

The condition in (5) cannot be dropped. For counting measure on $\mathbb{N}$ and $A_n = \{n, n+1, \dots\}$, $\mu(A_n) = \infty$ but $\bigcap A_n = \emptyset$.

> **Theorem 2.2** (first Borel–Cantelli lemma) If $\sum_n \mu(A_n) < \infty$, then $\mu(\limsup A_n) = 0$.

**Proof** For every $n$, $\limsup A_k \subset \bigcup_{k \ge n} A_k$, so by (2) and (3)

$$\mu(\limsup A_k) \le \sum_{k \ge n}\mu(A_k) \xrightarrow{n \to \infty} 0$$

(the tail of a convergent series). ∎

"The points lying in infinitely many $A_n$ have measure 0." In probability: "if the probabilities have finite sum, the events do not happen infinitely often".

## Uniqueness of measures

> **Theorem 2.3** Let $\mathcal{P}$ be a π-system and $\mu$, $\nu$ measures on $\sigma(\mathcal{P})$. If $\mu = \nu$ on $\mathcal{P}$ and there are $E_n \in \mathcal{P}$ with $E_n \uparrow X$ and $\mu(E_n) < \infty$, then $\mu = \nu$ on $\sigma(\mathcal{P})$.

**Proof** Fix $E \in \mathcal{P}$ with $\mu(E) < \infty$ and put

$$\mathcal{D} = \{A \in \sigma(\mathcal{P}) \mid \mu(A \cap E) = \nu(A \cap E)\}$$

$\mathcal{D}$ is a λ-system: $X \in \mathcal{D}$ (since $\mu(E) = \nu(E)$). If $A \subset B$, the values are finite, so by Theorem 2.1 (2)

$$\mu((B \setminus A) \cap E) = \mu(B \cap E) - \mu(A \cap E) = \nu(B \cap E) - \nu(A \cap E) = \nu((B \setminus A) \cap E)$$

$A_n \uparrow A$ is Theorem 2.1 (4). Since $\mathcal{P}$ is a π-system, $\mathcal{P} \subset \mathcal{D}$. By the π-λ theorem (Theorem 1.5), $\mathcal{D} = \sigma(\mathcal{P})$. Finally take $E = E_n$: since $A \cap E_n \uparrow A$, Theorem 2.1 (4) gives $\mu(A) = \lim\mu(A \cap E_n) = \lim\nu(A \cap E_n) = \nu(A)$. ∎

> **Corollary 2.4** If probability measures $\mu$, $\nu$ on $\mathcal{B}(\mathbb{R})$ satisfy $\mu((-\infty, a]) = \nu((-\infty, a])$ for all $a$, then $\mu = \nu$.

**Proof** $\{(-\infty, a]\}$ is a π-system since $(-\infty, a] \cap (-\infty, b] = (-\infty, \min(a, b)]$; it generates $\mathcal{B}(\mathbb{R})$ by Proposition 1.3; and we can take $E_n = (-\infty, n]$. ∎

In probability this says "**the distribution function $F(x) = P(X \le x)$ determines the distribution**".

The finiteness condition cannot be dropped. On $\mathcal{P} = \{(a, b]\} \cup \{\emptyset\}$, counting measure $\mu$ and the measure $\nu$ that is $\infty$ on every nonempty set agree (both are $\infty$), but $\mu(\{0\}) = 1 \ne \infty = \nu(\{0\})$.

## Null sets and completion

A set $N \in \mathcal{F}$ with $\mu(N) = 0$ is a **null set**, and a property that holds outside a null set holds **almost everywhere** (a.e.). If every subset of a null set belongs to $\mathcal{F}$, $\mu$ is **complete**.

> **Theorem 2.5** $\overline{\mathcal{F}} = \{A \cup N \mid A \in \mathcal{F},\ N \text{ a subset of some null set}\}$ is a σ-algebra, and $\overline{\mu}(A \cup N) = \mu(A)$ is a well-defined complete measure.

**Proof** Let $N \subset Z$ with $Z$ null. **Complements**: $(A \cup N)^c = (A^c \cap Z^c) \cup (A^c \cap Z \cap N^c)$; the first part is in $\mathcal{F}$ and the second is a subset of $Z$. **Countable unions**: $\bigcup(A_n \cup N_n) = \bigcup A_n \cup \bigcup N_n$, and $\bigcup N_n \subset \bigcup Z_n$, which is null (Theorem 2.1 (3)). **Well defined**: if $A \cup N = A' \cup N'$, then $A \subset A' \cup Z'$, so $\mu(A) \le \mu(A') + \mu(Z') = \mu(A')$, and vice versa. Countable additivity comes from $\mu$, completeness from the definition. ∎

## Exercises

```quiz
Q: For counting measure on $\mathbb{N}$, what is $\mu(\{1, 2, \dots, 10\})$?
A: 10

Q: For $\mu = \delta_0 + 2\delta_1 + 3\delta_2$ on $\mathbb{R}$, what is $\mu([0.5, 3])$?
A: 5
E: The points inside are 1 and 2, with weights $2 + 3$.

Q: For $\mu = \sum_{n \ge 1} 2^{-n}\delta_n$, what is the measure of the even numbers?
A: 0.333 | 1/3
E: $2^{-2} + 2^{-4} + \cdots = \frac{1/4}{1 - 1/4} = \frac{1}{3}$.

Q: If $\mu(A) = 3$, $\mu(B) = 5$ and $\mu(A \cap B) = 1$, what is $\mu(A \cup B)$?
A: 7
E: $A \cup B = A \cup (B \setminus A)$ and $\mu(B \setminus A) = 5 - 1 = 4$.

Q: If $A_n \downarrow A$ and $\mu(A_n) = 1 + \frac{1}{n}$, what is $\mu(A)$?
A: 1
E: $\mu(A_1) = 2 < \infty$, so continuity from above applies.
```

```proof
Q: Let $\mu$ be a finite measure and $\{A_i\}_{i \in I}$ a family of pairwise disjoint sets ($I$ possibly uncountable). Show that at most countably many of them have $\mu(A_i) > 0$.
---
Put $I_k = \{i \in I \mid \mu(A_i) > \frac{1}{k}\}$. If $i_1, \dots, i_m \in I_k$ are distinct, finite additivity and monotonicity give

$$\frac{m}{k} < \sum_{j=1}^{m}\mu(A_{i_j}) = \mu\Big(\bigcup_{j}A_{i_j}\Big) \le \mu(X)$$

so $I_k$ has fewer than $k\,\mu(X)$ elements. $\{i \mid \mu(A_i) > 0\} = \bigcup_k I_k$ is a countable union of finite sets, hence at most countable.
```

```proof
Q: Show that if $\mu(X) < \infty$, then $\mu(\liminf A_n) \le \liminf\mu(A_n) \le \limsup\mu(A_n) \le \mu(\limsup A_n)$.
---
$B_n = \bigcap_{k \ge n}A_k \uparrow \liminf A_n$ and $B_n \subset A_n$, so by continuity from below

$$\mu(\liminf A_n) = \lim_{n}\mu(B_n) \le \liminf_{n}\mu(A_n)$$

$C_n = \bigcup_{k \ge n}A_k \downarrow \limsup A_n$ with $C_n \supset A_n$ and $\mu(C_1) \le \mu(X) < \infty$, so by continuity from above $\mu(\limsup A_n) = \lim\mu(C_n) \ge \limsup\mu(A_n)$.
```

```proof
Q: Show that $\mu(A \cup B) + \mu(A \cap B) = \mu(A) + \mu(B)$ for a measure $\mu$ and $A, B \in \mathcal{F}$.
---
Split $A \cup B$ into the disjoint sets $A \setminus B$, $A \cap B$, $B \setminus A$. Finite additivity gives

$$\mu(A \cup B) + \mu(A \cap B) = \mu(A \setminus B) + \mu(A \cap B) + \mu(B \setminus A) + \mu(A \cap B) = \mu(A) + \mu(B)$$

(using $\mu(A) = \mu(A \setminus B) + \mu(A \cap B)$ and the same for $B$). Only additions in $[0, \infty]$ are used, so it holds even when values are $\infty$.
```
