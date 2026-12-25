# 1. Probability spaces

Probability theory is built on measure theory. A probability is "a measure with total mass 1", a random variable is "a measurable function", and an expectation is "an integral". This book cites results of the measure theory textbook as "Measure Theory, Theorem 6.2".

## Kolmogorov's axioms

**Definition** A measure space $(\Omega, \mathcal{F}, P)$ with $P(\Omega) = 1$ is a **probability space**. Points $\omega \in \Omega$ are **sample points**, sets $A \in \mathcal{F}$ are **events**, and $P(A)$ is the **probability** of $A$.

The properties of measures (Measure Theory, Theorem 2.1) apply directly.

- $P(A^c) = 1 - P(A)$, and $A \subset B \implies P(A) \le P(B)$
- $P(A \cup B) = P(A) + P(B) - P(A \cap B)$
- $P(\bigcup A_n) \le \sum P(A_n)$ (subadditivity)
- if $A_n \uparrow A$ then $P(A_n) \uparrow P(A)$, and if $A_n \downarrow A$ then $P(A_n) \downarrow P(A)$ ($P$ is finite, so it is continuous from above too)

"Almost everywhere (a.e.)" is called **almost surely (a.s.)** in probability.

### Example 1-1

On a finite set $\Omega$, $P(A) = \frac{\lvert A\rvert}{\lvert\Omega\rvert}$ is the classical probability of "equally likely" outcomes.

### Example 1-2

Let $\Omega = [0, 1]$, $\mathcal{F} = \mathcal{B}([0, 1])$ and $P = \lambda$ (Lebesgue measure). Let $\xi_n(\omega) \in \{0, 1\}$ be the $n$-th digit of the binary expansion $\omega = \sum_{n \ge 1}\xi_n(\omega)2^{-n}$ (taking the terminating expansion). Then

$$P(\xi_1 = a_1, \dots, \xi_n = a_n) = 2^{-n}$$

(the set on the left is an interval of length $2^{-n}$). So choosing a point of $[0, 1]$ uniformly is the same as **tossing a fair coin infinitely often**. Handling infinitely many trials in one probability space is a major reason for using measure theory.

## Inclusion–exclusion

> **Theorem 1.1** (inclusion–exclusion) For events $A_1, \dots, A_n$
> $$P\Big(\bigcup_{i=1}^{n}A_i\Big) = \sum_{k=1}^{n}(-1)^{k-1}\sum_{i_1 < \cdots < i_k}P(A_{i_1} \cap \cdots \cap A_{i_k})$$

**Proof** Expanding the identity of indicators $1 - 1_{\bigcup A_i} = \prod_{i=1}^{n}(1 - 1_{A_i})$ gives

$$1_{\bigcup A_i} = \sum_{k=1}^{n}(-1)^{k-1}\sum_{i_1 < \cdots < i_k}1_{A_{i_1} \cap \cdots \cap A_{i_k}}$$

Integrate both sides with respect to $P$ (linearity of the integral). ∎

### Example 1-3

$n$ people check their hats, which are returned at random (all $n!$ permutations equally likely). We find the probability that nobody gets their own hat. With $A_i = \{\text{person } i \text{ gets their own hat}\}$, for $k$ chosen people $P(A_{i_1} \cap \cdots \cap A_{i_k}) = \frac{(n - k)!}{n!}$, and there are $\binom{n}{k}$ choices, so

$$\binom{n}{k}\frac{(n - k)!}{n!} = \frac{1}{k!}, \qquad P\Big(\bigcap A_i^c\Big) = 1 - \sum_{k=1}^{n}\frac{(-1)^{k-1}}{k!} = \sum_{k=0}^{n}\frac{(-1)^k}{k!} \to \frac{1}{e}$$

Even for large $n$ the probability hardly changes: about $0.368$.

## Conditional probability and Bayes' theorem

**Definition** For $P(B) > 0$, $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$. The map $A \mapsto P(A \mid B)$ is again a probability measure.

For a partition $B_1, B_2, \dots$ of $\Omega$ (disjoint, union $\Omega$, $P(B_i) > 0$), countable additivity gives the **law of total probability**

$$P(A) = \sum_i P(A \mid B_i)P(B_i)$$

> **Theorem 1.2** (Bayes' theorem) For such a partition and $P(A) > 0$
> $$P(B_j \mid A) = \frac{P(A \mid B_j)P(B_j)}{\sum_i P(A \mid B_i)P(B_i)}$$

**Proof** The numerator is $P(A \cap B_j)$, and the denominator is $P(A)$ by the law of total probability. ∎

### Example 1-4

A disease has prevalence 1%. A test is positive for 99% of those with the disease and for 5% of those without it. The probability that a person who tests positive has the disease is

$$\frac{0.99 \times 0.01}{0.99 \times 0.01 + 0.05 \times 0.99} = \frac{0.0099}{0.0594} \approx 0.167$$

Even with an accurate test, if the original (prior) probability is small, most people who test positive do not have the disease.

## Exercises

```quiz
Q: In Example 1-4, what is the probability that a person who tests positive has the disease (to 3 decimal places)?
A: 0.167 | 1/6

Q: In Example 1-3 with $n = 4$, what is the probability that nobody gets their own hat?
A: 0.375 | 3/8
E: $1 - 1 + \frac{1}{2} - \frac{1}{6} + \frac{1}{24} = \frac{9}{24}$.

Q: In Example 1-2, what is $P(\xi_1 = 1, \xi_2 = 0)$?
A: 0.25 | 1/4
E: This is $\omega \in [\frac{1}{2}, \frac{3}{4})$.

Q: If $P(A) = 0.5$, $P(B) = 0.4$ and $P(A \cap B) = 0.2$, what is $P(A \cup B)$?
A: 0.7

Q: A die is rolled 4 times. What is the probability of at least one six (to 3 decimal places)?
A: 0.518
E: $1 - (\frac{5}{6})^4$.
```

```proof
Q: (Bonferroni's inequality) Show $P(\bigcup_{i=1}^n A_i) \ge \sum_i P(A_i) - \sum_{i<j}P(A_i \cap A_j)$.
---
If $\omega$ lies in exactly $m$ of the $A_i$, then $\sum_i 1_{A_i} - \sum_{i<j}1_{A_i}1_{A_j}$ equals $m - \binom{m}{2}$ there. For $m = 0$ this is $0$; for $m \ge 1$

$$1 - \Big(m - \frac{m(m-1)}{2}\Big) = \frac{(m - 1)(m - 2)}{2} \ge 0$$

so in every case $1_{\bigcup A_i} \ge \sum_i 1_{A_i} - \sum_{i<j}1_{A_i \cap A_j}$. Integrate both sides.
```

```proof
Q: Show that if $P(A_n) = 1$ for all $n$, then $P(\bigcap_n A_n) = 1$.
---
By subadditivity $P\big((\bigcap A_n)^c\big) = P(\bigcup A_n^c) \le \sum P(A_n^c) = 0$.
```

```proof
Q: In Example 1-2, show that the set of $\omega$ whose binary expansion has only finitely many $1$s has probability $0$.
---
Such $\omega$ have the form $\frac{m}{2^n}$ ($m$, $n$ integers), so there are only countably many. A point has measure $0$, so by countable additivity the probability is $0$ (Measure Theory, Proposition 4.3).
```
