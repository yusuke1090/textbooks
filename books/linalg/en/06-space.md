# 6. Vector spaces

We extract only the rules of computation used for $\mathbb{R}^n$ in Chapter 1 and widen what counts as a "vector". Matrices, polynomials, functions and solutions of equations can then be handled by the same theorems.

## Fields and vector spaces

As scalars we use the real numbers $\mathbb{R}$ or the complex numbers $\mathbb{C}$ (a set of numbers closed under the four arithmetic operations is a **field**, written $K$; the rationals $\mathbb{Q}$ also work).

**Definition** A set $V$ with a sum $\boldsymbol{u} + \boldsymbol{v} \in V$ and a scalar multiple $k\boldsymbol{v} \in V$ ($k \in K$) satisfying the following eight rules is a **vector space** (linear space) over $K$.

1. $(\boldsymbol{u} + \boldsymbol{v}) + \boldsymbol{w} = \boldsymbol{u} + (\boldsymbol{v} + \boldsymbol{w})$
2. $\boldsymbol{u} + \boldsymbol{v} = \boldsymbol{v} + \boldsymbol{u}$
3. There is $\boldsymbol{0} \in V$ with $\boldsymbol{v} + \boldsymbol{0} = \boldsymbol{v}$ for all $\boldsymbol{v}$
4. Each $\boldsymbol{v}$ has $-\boldsymbol{v}$ with $\boldsymbol{v} + (-\boldsymbol{v}) = \boldsymbol{0}$
5. $k(\boldsymbol{u} + \boldsymbol{v}) = k\boldsymbol{u} + k\boldsymbol{v}$
6. $(k + l)\boldsymbol{v} = k\boldsymbol{v} + l\boldsymbol{v}$
7. $(kl)\boldsymbol{v} = k(l\boldsymbol{v})$
8. $1\boldsymbol{v} = \boldsymbol{v}$

> **Proposition 6.1** (1) $0\boldsymbol{v} = \boldsymbol{0}$　(2) $k\boldsymbol{0} = \boldsymbol{0}$　(3) $(-1)\boldsymbol{v} = -\boldsymbol{v}$

**Proof** (1) By 6, $0\boldsymbol{v} = (0 + 0)\boldsymbol{v} = 0\boldsymbol{v} + 0\boldsymbol{v}$. Adding $-0\boldsymbol{v}$ to both sides (1, 3, 4) gives $\boldsymbol{0} = 0\boldsymbol{v}$. (2) is the same using 5. (3) $\boldsymbol{v} + (-1)\boldsymbol{v} = 1\boldsymbol{v} + (-1)\boldsymbol{v} = (1 - 1)\boldsymbol{v} = 0\boldsymbol{v} = \boldsymbol{0}$, so $(-1)\boldsymbol{v}$ is something that gives $\boldsymbol{0}$ when added to $\boldsymbol{v}$. There is only one such thing (if $\boldsymbol{w}$ and $\boldsymbol{w}'$ both are, then $\boldsymbol{w} = \boldsymbol{w} + (\boldsymbol{v} + \boldsymbol{w}') = (\boldsymbol{w} + \boldsymbol{v}) + \boldsymbol{w}' = \boldsymbol{w}'$). ∎

| Vector space | Sum and scalar multiple |
| --- | --- |
| $K^n$ | Componentwise |
| $M_{m,n}(K)$ (all $m \times n$ matrices) | Entrywise |
| $P_n$ (polynomials of degree at most $n$) | Sum and constant multiple of polynomials |
| All functions on an interval | $(f + g)(x) = f(x) + g(x)$, $(kf)(x) = kf(x)$ |
| Solutions of $A\boldsymbol{x} = \boldsymbol{0}$ | As in $K^n$ |

## Subspaces

**Definition** A subset $W$ of $V$ is a **subspace** if (1) $\boldsymbol{0} \in W$　(2) $\boldsymbol{u}, \boldsymbol{v} \in W \Rightarrow \boldsymbol{u} + \boldsymbol{v} \in W$　(3) $\boldsymbol{v} \in W \Rightarrow k\boldsymbol{v} \in W$. Then $W$ is a vector space in its own right (the eight rules already hold in $V$).

### Example 6-1

Are (1) $W_1 = \{(x, y, z) \mid x + y + z = 0\}$　(2) $W_2 = \{(x, y, z) \mid x + y + z = 1\}$ subspaces of $\mathbb{R}^3$?

**Solution** (1) $\boldsymbol{0} \in W_1$. If two vectors have component sum 0, their sum has component sum $0 + 0 = 0$, and $k$ times one has $k \cdot 0 = 0$. A subspace. (2) $\boldsymbol{0} \notin W_2$, so it is not a subspace.

**Definition** The set of all **linear combinations** $c_1\boldsymbol{v}_1 + \cdots + c_k\boldsymbol{v}_k$ is the **subspace spanned** by $\boldsymbol{v}_1, \dots, \boldsymbol{v}_k$, written $\langle \boldsymbol{v}_1, \dots, \boldsymbol{v}_k\rangle$. Sums and scalar multiples of linear combinations are again linear combinations, so it is a subspace, and it is the smallest subspace containing $\boldsymbol{v}_1, \dots, \boldsymbol{v}_k$.

For subspaces $W_1$ and $W_2$, $W_1 \cap W_2$ and $W_1 + W_2 = \{\boldsymbol{w}_1 + \boldsymbol{w}_2 \mid \boldsymbol{w}_i \in W_i\}$ are also subspaces (check the three conditions directly).

## Linear independence

**Definition** If $c_1\boldsymbol{v}_1 + \cdots + c_k\boldsymbol{v}_k = \boldsymbol{0}$ only when $c_1 = \cdots = c_k = 0$, then $\boldsymbol{v}_1, \dots, \boldsymbol{v}_k$ are **linearly independent**; otherwise they are **linearly dependent**.

> **Lemma 6.2** (1) Linearly dependent $\iff$ one of them is a linear combination of the others.
> (2) If $\boldsymbol{v}_1, \dots, \boldsymbol{v}_k$ are linearly independent and $\boldsymbol{v} \notin \langle \boldsymbol{v}_1, \dots, \boldsymbol{v}_k\rangle$, then $\boldsymbol{v}_1, \dots, \boldsymbol{v}_k, \boldsymbol{v}$ are linearly independent.

**Proof** (1) If $\sum c_i\boldsymbol{v}_i = \boldsymbol{0}$ with $c_j \ne 0$, then $\boldsymbol{v}_j = -\sum_{i \ne j}\frac{c_i}{c_j}\boldsymbol{v}_i$. Conversely, if $\boldsymbol{v}_j = \sum_{i \ne j} d_i\boldsymbol{v}_i$ then $\sum_{i \ne j} d_i\boldsymbol{v}_i - \boldsymbol{v}_j = \boldsymbol{0}$, and the coefficient of $\boldsymbol{v}_j$ is $-1 \ne 0$.
(2) Suppose $\sum c_i\boldsymbol{v}_i + c\boldsymbol{v} = \boldsymbol{0}$. If $c \ne 0$ then $\boldsymbol{v} = -\sum\frac{c_i}{c}\boldsymbol{v}_i$, against the assumption, so $c = 0$. Then $\sum c_i\boldsymbol{v}_i = \boldsymbol{0}$, and independence gives $c_i = 0$. ∎

For vectors in $K^n$, putting them as columns of $A = (\boldsymbol{v}_1\ \cdots\ \boldsymbol{v}_k)$ gives $\sum c_i\boldsymbol{v}_i = A\boldsymbol{c}$ (Proposition 2.1), so **independent $\iff$ $A\boldsymbol{c} = \boldsymbol{0}$ has only the solution $\boldsymbol{0}$ $\iff$ $\mathrm{rank}\,A = k$** (Corollary 4.4). If $k = n$, this is $\iff \det A \ne 0$ (Theorems 4.5 and 5.4).

### Example 6-2

Are (1) $(1, 2, 1)$, $(2, 1, 0)$, $(1, -1, -1)$　(2) $(1, 1, 0)$, $(0, 1, 1)$, $(1, 0, 1)$ linearly independent?

**Solution** (1) $\begin{vmatrix} 1 & 2 & 1 \\ 2 & 1 & -1 \\ 1 & 0 & -1 \end{vmatrix} = -1 - 2 + 0 - 1 + 4 - 0 = 0$, so they are dependent (indeed $\boldsymbol{v}_3 = \boldsymbol{v}_2 - \boldsymbol{v}_1$). (2) $\begin{vmatrix} 1 & 0 & 1 \\ 1 & 1 & 0 \\ 0 & 1 & 1 \end{vmatrix} = 2 \ne 0$, so they are independent.

## Bases and dimension

**Definition** Vectors $\boldsymbol{v}_1, \dots, \boldsymbol{v}_n$ of $V$ that are linearly independent and span $V$ ($V = \langle \boldsymbol{v}_1, \dots, \boldsymbol{v}_n\rangle$) form a **basis**.

> **Proposition 6.3** Given a basis, every $\boldsymbol{x} \in V$ can be written in exactly one way as $\boldsymbol{x} = c_1\boldsymbol{v}_1 + \cdots + c_n\boldsymbol{v}_n$.

**Proof** That it can be written is spanning. If $\sum c_i\boldsymbol{v}_i = \sum d_i\boldsymbol{v}_i$ then $\sum(c_i - d_i)\boldsymbol{v}_i = \boldsymbol{0}$, and independence gives $c_i = d_i$. ∎

$(c_1, \dots, c_n) \in K^n$ are the **coordinates** of $\boldsymbol{x}$ with respect to that basis.

> **Theorem 6.4** (basic theorem) If $V$ is spanned by $m$ vectors, any $m + 1$ or more vectors of $V$ are linearly dependent.

**Proof** Let $V = \langle \boldsymbol{v}_1, \dots, \boldsymbol{v}_m\rangle$ and $\boldsymbol{w}_1, \dots, \boldsymbol{w}_{m+1} \in V$, and write $\boldsymbol{w}_j = \sum_{i=1}^{m} a_{ij}\boldsymbol{v}_i$. $A = (a_{ij})$ is $m \times (m + 1)$, with fewer equations ($m$) than unknowns ($m + 1$), so by Corollary 4.4 (2) $A\boldsymbol{c} = \boldsymbol{0}$ has a solution $\boldsymbol{c} \ne \boldsymbol{0}$. Then

$$\sum_{j} c_j\boldsymbol{w}_j = \sum_{j} c_j\sum_{i} a_{ij}\boldsymbol{v}_i = \sum_{i}\Big(\sum_{j} a_{ij}c_j\Big)\boldsymbol{v}_i = \sum_i (A\boldsymbol{c})_i\,\boldsymbol{v}_i = \boldsymbol{0} \qquad \blacksquare$$

> **Corollary 6.5** The number of vectors in a basis does not depend on the choice of basis.

**Proof** Given a basis of $n$ vectors and one of $n'$ vectors, the first spans and the second is independent, so $n' \le n$ by Theorem 6.4. The same the other way gives $n = n'$. ∎

This number is the **dimension** of $V$, written $\dim V$ (0 if $V = \{\boldsymbol{0}\}$). A $V$ spanned by finitely many vectors is **finite-dimensional**.

- The **standard basis** $\boldsymbol{e}_1, \dots, \boldsymbol{e}_n$ of $K^n$. $\dim K^n = n$
- The basis $1, x, x^2$ of $P_2$. $\dim P_2 = 3$
- The basis $E_{ij}$ (Chapter 4) of $M_{m,n}(K)$. $\dim = mn$

> **Theorem 6.6** If $\dim V = n$, then
> (1) $n$ linearly independent vectors form a basis　(2) linearly independent vectors can be extended to a basis (**basis extension**)　(3) a subspace $W$ has $\dim W \le n$, with equality only if $W = V$

**Proof** (2) If independent $\boldsymbol{v}_1, \dots, \boldsymbol{v}_k$ do not span $V$, adding a $\boldsymbol{v}$ outside $\langle\cdots\rangle$ keeps them independent (Lemma 6.2 (2)). By Theorem 6.4 at most $n$ vectors can be independent, so after at most $n - k$ steps they span, and form a basis. (1) is the case of (2) where nothing needs to be added (since $n + 1$ vectors are dependent). (3) Independent vectors of $W$ number at most $n$, so doing (2) inside $W$ gives a basis of $W$ with at most $n$ vectors. If it has $n$, by (1) it is also a basis of $V$ and $W = V$. ∎

### Example 6-3

Find a basis and the dimension of $W = \{(x, y, z) \mid x + y + z = 0\}$.

**Solution** Put $y = s$, $z = t$; then $x = -s - t$ and $(x, y, z) = s(-1, 1, 0) + t(-1, 0, 1)$. These two span $W$, and neither is a real multiple of the other, so they are independent. Basis $\{(-1, 1, 0), (-1, 0, 1)\}$, $\dim W = 2$.

## The dimension formula

> **Theorem 6.7** For subspaces $W_1$, $W_2$ of a finite-dimensional $V$
> $$\dim(W_1 + W_2) = \dim W_1 + \dim W_2 - \dim(W_1 \cap W_2)$$

**Proof** Take a basis $\boldsymbol{u}_1, \dots, \boldsymbol{u}_r$ of $W_1 \cap W_2$ and extend it by Theorem 6.6 (2) to a basis $\boldsymbol{u}_1, \dots, \boldsymbol{u}_r, \boldsymbol{x}_1, \dots, \boldsymbol{x}_s$ of $W_1$ and a basis $\boldsymbol{u}_1, \dots, \boldsymbol{u}_r, \boldsymbol{y}_1, \dots, \boldsymbol{y}_t$ of $W_2$. It suffices to show that all $r + s + t$ of them form a basis of $W_1 + W_2$, since $r + s + t = (r + s) + (r + t) - r$. They clearly span. For independence, suppose

$$\sum a_i\boldsymbol{u}_i + \sum b_j\boldsymbol{x}_j + \sum c_k\boldsymbol{y}_k = \boldsymbol{0}$$

Then $\sum c_k\boldsymbol{y}_k = -\sum a_i\boldsymbol{u}_i - \sum b_j\boldsymbol{x}_j$ lies in $W_2$ (left) and in $W_1$ (right), hence in $W_1 \cap W_2$, so $\sum c_k\boldsymbol{y}_k = \sum d_i\boldsymbol{u}_i$. Independence of the basis of $W_2$ gives $c_k = 0$ (and $d_i = 0$). Then the remaining equation and independence of the basis of $W_1$ give $a_i = b_j = 0$. ∎

Example: for two different planes through the origin in $\mathbb{R}^3$, $2 + 2 - \dim(W_1 \cap W_2) = \dim(W_1 + W_2) \le 3$ gives $\dim(W_1 \cap W_2) \ge 1$. They always meet in a line.

## Coordinates with respect to a basis

### Example 6-4

Write $\boldsymbol{x} = (3, 2, 1)$ as a linear combination of the basis $\boldsymbol{b}_1 = (1, 1, 0)$, $\boldsymbol{b}_2 = (0, 1, 1)$, $\boldsymbol{b}_3 = (1, 0, 1)$.

**Solution** $c_1 + c_3 = 3$, $c_1 + c_2 = 2$, $c_2 + c_3 = 1$. Adding gives $c_1 + c_2 + c_3 = 3$, so $c_2 = 0$, $c_3 = 1$, $c_1 = 2$. $\boldsymbol{x} = 2\boldsymbol{b}_1 + \boldsymbol{b}_3$.

The same vector has different coordinates in a different basis. Choosing "which basis to look from" is the idea behind Chapter 7 (change of basis) and Chapter 8 (diagonalization).

## Exercises

1. Is $W = \{(x, y) \mid y = x^2\}$ a subspace of $\mathbb{R}^2$?
2. Find $k$ for which $(1, 2)$ and $(3, k)$ are linearly dependent.
3. Find the dimension of the subspace spanned by $(1, 0, 1)$, $(2, 1, 0)$, $(0, 1, -2)$.
4. Are $1 + x$, $x + x^2$, $1 + x^2$ in $P_2$ linearly independent?
5. (Proof) For subspaces $W_1$, $W_2$, show that $W_1 \cup W_2$ is a subspace $\iff$ $W_1 \subset W_2$ or $W_2 \subset W_1$.
6. (Proof) Show that if $W_1$, $W_2$ are 2-dimensional subspaces of $\mathbb{R}^4$ with $W_1 \cap W_2 = \{\boldsymbol{0}\}$, then $W_1 + W_2 = \mathbb{R}^4$.

## Answers to the exercises

1. $(1, 1) \in W$, but $2(1, 1) = (2, 2)$ is not, since $2 \ne 2^2$. Not a subspace
2. $\begin{vmatrix} 1 & 3 \\ 2 & k \end{vmatrix} = k - 6 = 0$ gives $k = 6$
3. The determinant is 0, and $(0, 1, -2) = (2, 1, 0) - 2(1, 0, 1)$. The other two are independent, so the dimension is 2
4. Their coordinates (coefficients of $1$, $x$, $x^2$) are $(1, 1, 0)$, $(0, 1, 1)$, $(1, 0, 1)$, with determinant $2 \ne 0$ as in Example 6-2 (2). Independent
5. ⇐ is clear (the union is the larger one). ⇒: suppose neither holds and take $\boldsymbol{u} \in W_1 \setminus W_2$, $\boldsymbol{v} \in W_2 \setminus W_1$. $\boldsymbol{u} + \boldsymbol{v} \in W_1 \cup W_2$; if, say, $\boldsymbol{u} + \boldsymbol{v} \in W_1$, then $\boldsymbol{v} = (\boldsymbol{u} + \boldsymbol{v}) - \boldsymbol{u} \in W_1$, a contradiction. The same for $W_2$
6. By Theorem 6.7, $\dim(W_1 + W_2) = 2 + 2 - 0 = 4$. By Theorem 6.6 (3), $W_1 + W_2 = \mathbb{R}^4$
