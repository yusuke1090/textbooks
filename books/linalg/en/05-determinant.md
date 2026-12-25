# 5. Determinants

## Where $ad - bc$ comes from

Eliminate $y$ from $\begin{cases} ax + by = p \\ cx + dy = q \end{cases}$. Multiply the first equation by $d$, the second by $b$, and subtract:

$$(ad - bc)\,x = pd - bq$$

$x$ is determined uniquely when $ad - bc \ne 0$. Doing the same with three equations in three unknowns produces the six-term expression of Sarrus' rule. To build this number for order $n$, we start from the following three properties.

## Building the formula from the properties

Regard a square matrix of order $n$ as its row vectors $\boldsymbol{a}_1, \dots, \boldsymbol{a}_n$ stacked from the top, and write $D(A) = D(\boldsymbol{a}_1, \dots, \boldsymbol{a}_n)$. We ask $D$ to satisfy:

- **(D1) linear in each row**: $D(\dots, \boldsymbol{a} + \boldsymbol{a}', \dots) = D(\dots, \boldsymbol{a}, \dots) + D(\dots, \boldsymbol{a}', \dots)$, $D(\dots, c\boldsymbol{a}, \dots) = c\,D(\dots, \boldsymbol{a}, \dots)$
- **(D2) alternating**: if two rows are equal, $D = 0$
- **(D3)** $D(E) = 1$

The 2×2 expression $ad - bc$ satisfies all three.

> **Lemma 5.1** If $D$ satisfies (D1) and (D2), swapping two rows changes its sign.

**Proof** Put $\boldsymbol{a} + \boldsymbol{b}$ in both rows $i$ and $j$; by (D2) the result is 0. Expanding by (D1),

$$0 = D(\boldsymbol{a} + \boldsymbol{b}, \boldsymbol{a} + \boldsymbol{b}) = \underbrace{D(\boldsymbol{a}, \boldsymbol{a})}_{0} + D(\boldsymbol{a}, \boldsymbol{b}) + D(\boldsymbol{b}, \boldsymbol{a}) + \underbrace{D(\boldsymbol{b}, \boldsymbol{b})}_{0}$$

(the other rows are not written). Hence $D(\boldsymbol{b}, \boldsymbol{a}) = -D(\boldsymbol{a}, \boldsymbol{b})$. ∎

### Permutations and their signs

A bijection from $\{1, \dots, n\}$ to itself is a **permutation**, and the set of all of them is $S_n$ ($n!$ elements). Listing $\sigma \in S_n$ as $(\sigma(1), \dots, \sigma(n))$, the number of pairs $i < j$ with $\sigma(i) > \sigma(j)$ is the **inversion number** $\mathrm{inv}(\sigma)$, and $\mathrm{sgn}(\sigma) = (-1)^{\mathrm{inv}(\sigma)}$ is the **sign**.

> **Lemma 5.2** Swapping two entries of the list changes the parity of the inversion number.

**Proof** Swapping two neighbours changes only the order of that one pair, so the inversion number goes up or down by exactly 1. Swapping positions $i < j$ can be done by $(j - i) + (j - i - 1) = 2(j - i) - 1$ swaps of neighbours (an odd number). ∎

### Deriving the formula

Write row $i$ in the standard basis as $\boldsymbol{a}_i = \sum_{j} a_{ij}\boldsymbol{e}_j$ and expand every row by (D1).

$$D(A) = \sum_{j_1, \dots, j_n} a_{1j_1}a_{2j_2}\cdots a_{nj_n}\,D(\boldsymbol{e}_{j_1}, \dots, \boldsymbol{e}_{j_n})$$

By (D2), a term in which two of $j_1, \dots, j_n$ coincide is 0. Only the terms where $(j_1, \dots, j_n) = (\sigma(1), \dots, \sigma(n))$ is a permutation survive. Reordering the rows of $D(\boldsymbol{e}_{\sigma(1)}, \dots, \boldsymbol{e}_{\sigma(n)})$ into $E$, each swap changes the sign (Lemma 5.1) and also the parity of the inversion number (Lemma 5.2). When we reach inversion number 0 (that is, $E$), we have $D(E)$, so $D(\boldsymbol{e}_{\sigma(1)}, \dots, \boldsymbol{e}_{\sigma(n)}) = \mathrm{sgn}(\sigma)\,D(E)$.

> **Theorem 5.3** A function $D$ satisfying (D1) and (D2) has the form $D(A) = D(E)\det A$, where
> $$\det A = \sum_{\sigma \in S_n} \mathrm{sgn}(\sigma)\, a_{1\sigma(1)}a_{2\sigma(2)}\cdots a_{n\sigma(n)}$$
> Conversely, this $\det$ satisfies (D1), (D2) and (D3). So $\det$ is the only function satisfying (D1)–(D3).

**Proof** The first half is the computation above. Second half: (D1) holds because every term contains exactly one entry of row $i$ as a factor. (D3) holds because only the term $\sigma = \mathrm{id}$ survives, with value 1. (D2): if rows $k$ and $l$ are equal, pair $\sigma$ with the permutation $\sigma'$ obtained by swapping its $k$-th and $l$-th entries. The two products are equal and, by Lemma 5.2, the signs are opposite. Everything cancels to 0. ∎

$\det A$ is the **determinant** of $A$, also written $\lvert A\rvert$. For $n = 2$, $S_2 = \{(1,2), (2,1)\}$ and $\det A = a_{11}a_{22} - a_{12}a_{21}$. For $n = 3$, of the six permutations, $(1,2,3)$, $(2,3,1)$, $(3,1,2)$ have even inversion number and get $+$, while $(3,2,1)$, $(2,1,3)$, $(1,3,2)$ are odd and get $-$. This is **Sarrus' rule**.

$$\begin{vmatrix} a_{11} & a_{12} & a_{13} \\ a_{21} & a_{22} & a_{23} \\ a_{31} & a_{32} & a_{33} \end{vmatrix} = a_{11}a_{22}a_{33} + a_{12}a_{23}a_{31} + a_{13}a_{21}a_{32} - a_{13}a_{22}a_{31} - a_{12}a_{21}a_{33} - a_{11}a_{23}a_{32}$$

### Example 5-1

Find $\begin{vmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 10 \end{vmatrix}$.

**Solution** $50 + 84 + 96 - 105 - 80 - 48 = -3$.

## Properties of the determinant

> **Theorem 5.4** (1) Swapping two rows multiplies it by $-1$　(2) Multiplying a row by $c$ multiplies it by $c$　(3) Adding $c$ times one row to another leaves it unchanged　(4) For an upper triangular matrix it is the product of the diagonal entries　(5) $\det({}^tA) = \det A$　(6) $\det(AB) = \det A\,\det B$　(7) $A$ is invertible $\iff$ $\det A \ne 0$, and then $\det(A^{-1}) = 1/\det A$

**Proof** (1) Lemma 5.1. (2) (D1). (3) By (D1) and (D2),

$$D(\dots, \boldsymbol{a}_i + c\boldsymbol{a}_j, \dots, \boldsymbol{a}_j, \dots) = D(\dots, \boldsymbol{a}_i, \dots, \boldsymbol{a}_j, \dots) + c\,\underbrace{D(\dots, \boldsymbol{a}_j, \dots, \boldsymbol{a}_j, \dots)}_{0}$$

(4) In an upper triangular matrix $a_{ij} = 0$ for $j < i$, so the nonzero terms have $\sigma(i) \ge i$ for all $i$. $\sigma(n) \ge n$ forces $\sigma(n) = n$, then $\sigma(n-1) = n - 1$, and so on; only $\sigma = \mathrm{id}$ remains.
(5) Reordering the term $a_{1\sigma(1)}\cdots a_{n\sigma(n)}$ by column index gives $a_{\sigma^{-1}(1)1}\cdots a_{\sigma^{-1}(n)n}$. The inverted pairs of $\sigma$ and $\sigma^{-1}$ correspond one to one, so the signs agree. As $\sigma$ runs over $S_n$ so does $\sigma^{-1}$, so the sum is the same as $\det({}^tA)$.
(6) Fix $B$ and put $D(A) = \det(AB)$. Row $i$ of $AB$ is (row $i$ of $A$) $\times B$, so $D$ is linear in each row of $A$, and if two rows of $A$ are equal, two rows of $AB$ are equal and $D = 0$. By Theorem 5.3, $D(A) = D(E)\det A = \det B\,\det A$.
(7) If $A$ is invertible, (6) gives $\det A\,\det(A^{-1}) = \det E = 1$. If not, the operations of Theorem 4.2 give an echelon form with $\mathrm{rank}\,A < n$, whose last row is 0. By (1)–(3) the determinant changes only by nonzero factors, and a determinant with a zero row is 0 by (D1). ∎

By (5), **every property stated for rows also holds for columns**. The standard way to compute is to create zeros with (3) first.

### Geometric meaning

For order 2 it is the (signed) area of the parallelogram spanned by the two columns, and for order 3 the volume of the parallelepiped spanned by the three columns (Theorem 3.6). (D1)–(D3) can be read as "scaling one edge by $c$ scales the volume by $c$", "if two edges coincide the volume is 0", and "the unit cube has volume 1".

## Cofactor expansion

Let $D_{ij}$ be the determinant of order $n - 1$ obtained by deleting row $i$ and column $j$ of $A$. Then $\tilde{a}_{ij} = (-1)^{i+j}D_{ij}$ is the **$(i, j)$ cofactor**.

> **Theorem 5.5** (cofactor expansion) For every $i$, $\det A = \sum_{j=1}^{n} a_{ij}\tilde{a}_{ij}$ (expansion along row $i$). The same holds for columns: $\det A = \sum_{i=1}^{n} a_{ij}\tilde{a}_{ij}$.

**Proof** Write row $i$ as $\sum_j a_{ij}\boldsymbol{e}_j$ and split by (D1): $\det A = \sum_j a_{ij}\det A^{(j)}$, where $A^{(j)}$ is $A$ with row $i$ replaced by $\boldsymbol{e}_j$. Move row $i$ of $A^{(j)}$ to the top by $i - 1$ swaps of neighbours and column $j$ to the far left by $j - 1$ swaps. The sign is $(-1)^{(i-1)+(j-1)} = (-1)^{i+j}$, and

$$\det A^{(j)} = (-1)^{i+j}\begin{vmatrix} 1 & 0 \\ * & M_{ij} \end{vmatrix} = (-1)^{i+j}\det M_{ij} = \tilde{a}_{ij}$$

($M_{ij}$ is the matrix with row $i$ and column $j$ deleted. For the determinant on the left, only the terms with $\sigma(1) = 1$ survive in the permutation formula, so it equals $\det M_{ij}$.) Columns follow from Theorem 5.4 (5). ∎

The signs $(-1)^{i+j}$ form a checkerboard with $+$ in the top left. For order 3, expansion along the first row is just the six terms of Sarrus grouped by $a_{11}$, $a_{12}$, $a_{13}$.

$$\det A = a_{11}(a_{22}a_{33} - a_{23}a_{32}) - a_{12}(a_{21}a_{33} - a_{23}a_{31}) + a_{13}(a_{21}a_{32} - a_{22}a_{31})$$

### Example 5-2

Find $\begin{vmatrix} 1 & 2 & 0 & 1 \\ 2 & 5 & 1 & 2 \\ 0 & 1 & 3 & 1 \\ 1 & 2 & 1 & 3 \end{vmatrix}$.

**Solution** Make the first column zero below the top with ② − 2 × ① and ④ − ① (Theorem 5.4 (3)), and expand along the first column.

$$= \begin{vmatrix} 1 & 2 & 0 & 1 \\ 0 & 1 & 1 & 0 \\ 0 & 1 & 3 & 1 \\ 0 & 0 & 1 & 2 \end{vmatrix} = 1 \cdot \begin{vmatrix} 1 & 1 & 0 \\ 1 & 3 & 1 \\ 0 & 1 & 2 \end{vmatrix} = 6 + 0 + 0 - 0 - 2 - 1 = 3$$

### Example 5-3 (Vandermonde determinant)

Show that $\begin{vmatrix} 1 & 1 & 1 \\ a & b & c \\ a^2 & b^2 & c^2 \end{vmatrix} = (b - a)(c - a)(c - b)$.

**Solution** Subtract the first column from the second and third, and expand along the first row.

$$\begin{vmatrix} 1 & 0 & 0 \\ a & b - a & c - a \\ a^2 & b^2 - a^2 & c^2 - a^2 \end{vmatrix} = \begin{vmatrix} b - a & c - a \\ (b - a)(b + a) & (c - a)(c + a) \end{vmatrix} = (b - a)(c - a)\begin{vmatrix} 1 & 1 \\ b + a & c + a \end{vmatrix}$$

The last step factors out of each column by (D1). $\begin{vmatrix} 1 & 1 \\ b + a & c + a \end{vmatrix} = c - b$.

## The adjugate and the inverse

The matrix whose $(i, j)$ entry is $\tilde{a}_{ji}$ (**note the transpose**) is the **adjugate** $\tilde{A}$.

> **Theorem 5.6** $A\tilde{A} = \tilde{A}A = (\det A)E$. Hence, if $\det A \ne 0$, $A^{-1} = \dfrac{1}{\det A}\tilde{A}$.

**Proof** $(A\tilde{A})_{ik} = \sum_j a_{ij}\tilde{a}_{kj}$. This is the cofactor expansion along row $k$ of "$A$ with row $k$ replaced by row $i$" (the cofactors of row $k$ do not use the entries of row $k$). For $i = k$ it is $\det A$; for $i \ne k$ two rows are equal, so it is 0. For $\tilde{A}A$ do the same with columns. ∎

For order 2, $\tilde{A} = \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$, which is Theorem 3.2.

### Example 5-4

Find the inverse of $A = \begin{pmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}$ using the adjugate.

**Solution** $\det A = 8 + 1 + 1 - 2 - 2 - 2 = 4$. $\tilde{a}_{11} = \begin{vmatrix} 2 & 1 \\ 1 & 2 \end{vmatrix} = 3$, $\tilde{a}_{12} = -\begin{vmatrix} 1 & 1 \\ 1 & 2 \end{vmatrix} = -1$, $\tilde{a}_{13} = \begin{vmatrix} 1 & 2 \\ 1 & 1 \end{vmatrix} = -1$. Since $A$ is symmetric, the rest follow the same pattern:

$$A^{-1} = \frac{1}{4}\begin{pmatrix} 3 & -1 & -1 \\ -1 & 3 & -1 \\ -1 & -1 & 3 \end{pmatrix}$$

## Cramer's rule

> **Theorem 5.7** If $\det A \ne 0$, the solution of $A\boldsymbol{x} = \boldsymbol{b}$ is $x_j = \dfrac{\det A_j}{\det A}$, where $A_j$ is $A$ with column $j$ replaced by $\boldsymbol{b}$.

**Proof** By Theorem 5.6, $\boldsymbol{x} = A^{-1}\boldsymbol{b} = \frac{1}{\det A}\tilde{A}\boldsymbol{b}$, so

$$x_j = \frac{1}{\det A}\sum_i \tilde{a}_{ij}\,b_i$$

$\sum_i b_i\tilde{a}_{ij}$ is the cofactor expansion of $A_j$ along column $j$ (the cofactors of column $j$ do not use column $j$, so they are the same for $A$ and $A_j$), so it equals $\det A_j$. ∎

### Example 5-5

Solve $\begin{cases} 2x + y = 5 \\ x + 3y = 10 \end{cases}$ by Cramer's rule.

**Solution** $\det A = 5$. $x = \frac{1}{5}\begin{vmatrix} 5 & 1 \\ 10 & 3 \end{vmatrix} = 1$, $y = \frac{1}{5}\begin{vmatrix} 2 & 5 \\ 1 & 10 \end{vmatrix} = 3$. The relation $(ad - bc)x = pd - bq$ of the first section was the 2×2 case of Cramer's rule.

## Exercises

1. Find $\begin{vmatrix} 2 & 0 & 1 \\ 1 & 3 & 2 \\ 1 & 1 & 1 \end{vmatrix}$.
2. Find $\begin{vmatrix} 1 & 2 & 3 & 4 \\ 0 & 2 & 3 & 4 \\ 0 & 0 & 3 & 4 \\ 0 & 0 & 0 & 4 \end{vmatrix}$.
3. For a 3×3 matrix with $\det A = 3$, find $\det(2A)$ and $\det(A^{-1})$.
4. Find the sign of the permutation $\sigma = (3, 1, 4, 2)$ ($\sigma(1) = 3, \dots$).
5. (Proof) Show that if $n$ is odd, a matrix with ${}^tA = -A$ (skew-symmetric) has determinant 0.
6. (Proof) Show that $\det(P^{-1}AP) = \det A$ when $P$ is invertible.

## Answers to the exercises

1. $6 + 0 + 1 - 3 - 0 - 4 = 0$
2. It is upper triangular, so the product of the diagonal $1 \cdot 2 \cdot 3 \cdot 4 = 24$
3. Each of the three rows is doubled, so by (D1) $2^3 \cdot 3 = 24$. $\det(A^{-1}) = \frac{1}{3}$
4. The inverted pairs are $(3,1)$, $(3,2)$, $(4,2)$, three in all. $\mathrm{sgn} = (-1)^3 = -1$
5. By Theorem 5.4 (5) and (2), $\det A = \det({}^tA) = \det(-A) = (-1)^n\det A = -\det A$. So $\det A = 0$
6. By Theorem 5.4 (6) and (7), $\det(P^{-1}AP) = \det(P^{-1})\det A\det P = \frac{1}{\det P}\det A\det P = \det A$
