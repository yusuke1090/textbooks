# 3. Outer measures and Carathéodory's extension theorem

The length of an interval is defined only for intervals. The tool that extends it to a measure on all of $\mathcal{B}(\mathbb{R})$ is Carathéodory's theorem in this chapter. The plan is "**measure from above by covers (outer measure) → keep only the sets on which this works well (measurable sets)**".

## Outer measures

**Definition** $\mu^*: 2^X \to [0, \infty]$ is an **outer measure** if:

1. $\mu^*(\emptyset) = 0$
2. $A \subset B \implies \mu^*(A) \le \mu^*(B)$
3. $\mu^*\left(\bigcup_n A_n\right) \le \sum_n \mu^*(A_n)$

It is defined on every subset, but need not be additive.

**Definition** (Carathéodory) $A \subset X$ is **$\mu^*$-measurable** if

$$\mu^*(E) = \mu^*(E \cap A) + \mu^*(E \cap A^c) \qquad (\text{for all } E \subset X)$$

That is, "cutting any set $E$ by $A$ splits its size cleanly". By 3, $\le$ always holds, so only $\ge$ needs checking, and it is obvious when $\mu^*(E) = \infty$.

> **Theorem 3.1** (Carathéodory) The family $\mathcal{M}$ of $\mu^*$-measurable sets is a σ-algebra, and $\mu^*$ restricted to $\mathcal{M}$ is a complete measure.

**Proof** **Complements**: the definition is symmetric in $A$ and $A^c$.

**Finite unions**: let $A, B \in \mathcal{M}$. Cut $E$ by $A$, then cut $E \cap A^c$ by $B$:

$$\mu^*(E) = \mu^*(E \cap A) + \mu^*(E \cap A^c \cap B) + \mu^*(E \cap A^c \cap B^c)$$

Since $E \cap (A \cup B) = (E \cap A) \cup (E \cap A^c \cap B)$, subadditivity makes the first two terms at least $\mu^*(E \cap (A \cup B))$. The last term is $\mu^*(E \cap (A \cup B)^c)$. So $A \cup B \in \mathcal{M}$, and $\mathcal{M}$ is an algebra.

**Finite additivity**: if $A_1, \dots, A_n \in \mathcal{M}$ are disjoint, then with $B_n = A_1 \cup \cdots \cup A_n$

$$\mu^*(E \cap B_n) = \sum_{k=1}^{n}\mu^*(E \cap A_k)$$

by induction on $n$: cutting $E \cap B_n$ by $A_n$ gives $\mu^*(E \cap B_n) = \mu^*(E \cap A_n) + \mu^*(E \cap B_{n-1})$.

**Countable unions**: for disjoint $A_k \in \mathcal{M}$ and $A = \bigcup A_k$, since $B_n \in \mathcal{M}$ and $B_n^c \supset A^c$,

$$\mu^*(E) = \mu^*(E \cap B_n) + \mu^*(E \cap B_n^c) \ge \sum_{k=1}^{n}\mu^*(E \cap A_k) + \mu^*(E \cap A^c)$$

Letting $n \to \infty$ and using subadditivity,

$$\mu^*(E) \ge \sum_{k=1}^{\infty}\mu^*(E \cap A_k) + \mu^*(E \cap A^c) \ge \mu^*(E \cap A) + \mu^*(E \cap A^c)$$

so $A \in \mathcal{M}$. A sequence that is not disjoint can be made disjoint as in the proof of Theorem 2.1 (3) ($\mathcal{M}$ is an algebra, so it contains differences). Putting $E = A$, the inequalities become equalities and $\mu^*(A) = \sum\mu^*(A_k)$. This is countable additivity.

**Completeness**: if $\mu^*(N) = 0$, then for every $E$, $\mu^*(E \cap N) + \mu^*(E \cap N^c) \le 0 + \mu^*(E)$, so $N \in \mathcal{M}$. Subsets of null sets also have outer measure 0. ∎

## Building an outer measure from a premeasure

**Definition** $\mu_0: \mathcal{A}_0 \to [0, \infty]$ on an algebra $\mathcal{A}_0$ is a **premeasure** if $\mu_0(\emptyset) = 0$ and "whenever disjoint $A_n \in \mathcal{A}_0$ have union in $\mathcal{A}_0$, $\mu_0\left(\bigcup A_n\right) = \sum\mu_0(A_n)$". With it we define, for every $E \subset X$,

$$\mu^*(E) = \inf\Big\{\sum_{n}\mu_0(A_n) \ \Big|\ A_n \in \mathcal{A}_0,\ E \subset \bigcup_n A_n\Big\}$$

(**measuring from above by covers**).

> **Theorem 3.2** (Carathéodory's extension theorem) If $\mu_0$ is a premeasure on an algebra $\mathcal{A}_0$, then
> (1) $\mu^*$ is an outer measure　(2) $\mathcal{A}_0 \subset \mathcal{M}$　(3) $\mu^* = \mu_0$ on $\mathcal{A}_0$
> Hence $\mu^*$ is a measure on $\sigma(\mathcal{A}_0)$ extending $\mu_0$. If $\mu_0$ is σ-finite, the extension is unique.

**Proof** (1) 1 and 2 follow from the definition. For 3 we may assume $\sum\mu^*(A_n) < \infty$. Given $\varepsilon > 0$, cover each $A_n$ by $A_{n,k} \in \mathcal{A}_0$ with $\sum_k\mu_0(A_{n,k}) \le \mu^*(A_n) + \varepsilon 2^{-n}$. Together they cover $\bigcup A_n$, so

$$\mu^*\Big(\bigcup_n A_n\Big) \le \sum_{n,k}\mu_0(A_{n,k}) \le \sum_n\mu^*(A_n) + \varepsilon$$

(3) $A \in \mathcal{A}_0$ covers itself, so $\mu^*(A) \le \mu_0(A)$. Conversely, if $A \subset \bigcup A_n$ ($A_n \in \mathcal{A}_0$), the sets

$$B_n = A \cap A_n \setminus (A_1 \cup \cdots \cup A_{n-1}) \in \mathcal{A}_0$$

are disjoint with union $A \in \mathcal{A}_0$. The premeasure property and monotonicity (from finite additivity) give $\mu_0(A) = \sum\mu_0(B_n) \le \sum\mu_0(A_n)$. Taking the infimum, $\mu_0(A) \le \mu^*(A)$.

(2) Let $A \in \mathcal{A}_0$, $E \subset X$, $\varepsilon > 0$, and take a cover $E \subset \bigcup A_n$ with $\sum\mu_0(A_n) \le \mu^*(E) + \varepsilon$. The sets $A_n \cap A$ and $A_n \cap A^c \in \mathcal{A}_0$ cover $E \cap A$ and $E \cap A^c$, so

$$\mu^*(E \cap A) + \mu^*(E \cap A^c) \le \sum_n\big(\mu_0(A_n \cap A) + \mu_0(A_n \cap A^c)\big) = \sum_n\mu_0(A_n) \le \mu^*(E) + \varepsilon$$

Finally, $\mathcal{M}$ is a σ-algebra by Theorem 3.1, so $\sigma(\mathcal{A}_0) \subset \mathcal{M}$. Uniqueness is Theorem 2.3, since an algebra is a π-system. ∎

The resulting measure is complete on $\mathcal{M}$. If $\mu_0$ is σ-finite, $\mathcal{M}$ is the completion (Theorem 2.5) of $\sigma(\mathcal{A}_0)$ (the second exercise below is the key step).

## Countable additivity of the premeasure cannot be dropped

The family $\mathcal{A}_0$ of finite and cofinite subsets of $\mathbb{N}$ is an algebra. $\mu_0(A) = 0$ ($A$ finite), $1$ ($A^c$ finite) is finitely additive, but $\mathbb{N} = \bigcup\{n\}$ gives $1 \ne \sum 0$, so it is not a premeasure and cannot be extended to a measure. When we extend the length of intervals in Chapter 4, **proving countable additivity is the real work**.

## Exercises

```quiz
Q: On $X = \{1, 2, 3\}$ let $\mu^*(\emptyset) = 0$ and $\mu^*(E) = 1$ for nonempty $E$. How many sets are $\mu^*$-measurable?
A: 2
E: For $A = \{1\}$ and $E = X$, $\mu^*(X \cap A) + \mu^*(X \cap A^c) = 2 \ne 1$. Only $\emptyset$ and $X$ are measurable.

Q: Is a set $A$ with $\mu^*(A) = 0$ always $\mu^*$-measurable (yes/no)?
A: yes
E: This is the last part (completeness) of the proof of Theorem 3.1.

Q: On $X = \mathbb{N}$ let $\mu^*(E) = 0$ if $E$ is finite and $1$ if infinite. Is this an outer measure (yes/no)?
A: no
E: $\mathbb{N} = \bigcup\{n\}$ gives $1 > \sum 0 = 0$, so countable subadditivity fails.

Q: For a premeasure $\mu_0$ on $\mathcal{A}_0$ with $A \in \mathcal{A}_0$ and $\mu_0(A) = 4$, what is $\mu^*(A)$?
A: 4
E: Theorem 3.2 (3).
```

```proof
Q: For an outer measure $\mu^*$, show that if $\mu^*(N) = 0$ then $\mu^*(E \cup N) = \mu^*(E)$ for all $E$.
---
Monotonicity gives $\mu^*(E) \le \mu^*(E \cup N)$. Subadditivity gives $\mu^*(E \cup N) \le \mu^*(E) + \mu^*(N) = \mu^*(E)$.
```

```proof
Q: For the $\mu^*$ of Theorem 3.2, show that every $E \subset X$ has some $B \in \sigma(\mathcal{A}_0)$ with $E \subset B$ and $\mu^*(B) = \mu^*(E)$.
---
If $\mu^*(E) = \infty$, take $B = X$. Otherwise, for each $k$ take a cover $E \subset \bigcup_n A_n^{(k)}$ with $\sum_n\mu_0(A_n^{(k)}) \le \mu^*(E) + \frac{1}{k}$, and put

$$B_k = \bigcup_n A_n^{(k)} \in \sigma(\mathcal{A}_0), \qquad B = \bigcap_k B_k$$

Then $E \subset B$, and by subadditivity $\mu^*(B) \le \mu^*(B_k) \le \mu^*(E) + \frac{1}{k}$. Letting $k \to \infty$, $\mu^*(B) \le \mu^*(E)$; monotonicity gives the reverse.
```

```proof
Q: For the family $\mathcal{A}_0$ of finite and cofinite subsets of $\mathbb{N}$ and $\mu_0(A) = 0$ (finite), $1$ (cofinite), show that $\mu_0$ is finitely additive but not a premeasure.
---
Finite additivity: of two disjoint $A, B \in \mathcal{A}_0$, at most one is cofinite (if both were, $A \cap B$ would be cofinite and nonempty). If both are finite, so is the union, and $0 = 0 + 0$. If exactly one is cofinite, so is the union, and $1 = 1 + 0$. Not a premeasure: the sets $\{n\}$ are disjoint with union $\mathbb{N} \in \mathcal{A}_0$, but $\mu_0(\mathbb{N}) = 1 \ne 0 = \sum_n\mu_0(\{n\})$.
```
