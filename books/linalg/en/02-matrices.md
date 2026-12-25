# 2. Matrices and their operations

## Matrices

A rectangular array of numbers is a **matrix**. The horizontal lines are **rows** and the vertical lines are **columns**.

$$A = \begin{pmatrix} a_{11} & \cdots & a_{1n} \\ \vdots & & \vdots \\ a_{m1} & \cdots & a_{mn} \end{pmatrix} = (a_{ij})$$

- With $m$ rows and $n$ columns it is an **$m \times n$ matrix**. The set of those with real entries is written $M_{m,n}(\mathbb{R})$, and the set of $n \times n$ matrices (**square matrices of order $n$**) $M_n(\mathbb{R})$
- $a_{ij}$ is the **$(i, j)$ entry**. A vector in $\mathbb{R}^n$ is an $n \times 1$ matrix
- If the $j$-th column of $A$ is $\boldsymbol{a}_j \in \mathbb{R}^m$, we write $A = (\boldsymbol{a}_1\ \boldsymbol{a}_2\ \cdots\ \boldsymbol{a}_n)$ (**column notation**)

Sum and scalar multiple are defined entrywise for matrices of the same shape: $(a_{ij}) + (b_{ij}) = (a_{ij} + b_{ij})$, $k(a_{ij}) = (ka_{ij})$.

### Example 2-1

For $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ and $B = \begin{pmatrix} 2 & 0 \\ 1 & 3 \end{pmatrix}$, find $A + B$ and $2A - B$.

**Solution** $A + B = \begin{pmatrix} 3 & 2 \\ 4 & 7 \end{pmatrix}$, $2A - B = \begin{pmatrix} 0 & 4 \\ 5 & 5 \end{pmatrix}$.

## Where the definition of the product comes from

Consider substituting one set of linear expressions into another. Written in components, $\boldsymbol{y} = B\boldsymbol{x}$ and $\boldsymbol{z} = A\boldsymbol{y}$ are

$$\begin{cases} y_1 = p x_1 + q x_2 \\ y_2 = r x_1 + s x_2 \end{cases} \qquad \begin{cases} z_1 = a y_1 + b y_2 \\ z_2 = c y_1 + d y_2 \end{cases}$$

Substituting $\boldsymbol{y}$ gives

$$z_1 = a(px_1 + qx_2) + b(rx_1 + sx_2) = (ap + br)\,x_1 + (aq + bs)\,x_2$$

and the same for $z_2$. If we define $AB$ as "the coefficients after substitution", then $\boldsymbol{z} = A(B\boldsymbol{x}) = (AB)\boldsymbol{x}$.

$$\begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} p & q \\ r & s \end{pmatrix} = \begin{pmatrix} ap + br & aq + bs \\ cp + dr & cq + ds \end{pmatrix}$$

**Definition** (product) If $A = (a_{ik})$ is $l \times m$ and $B = (b_{kj})$ is $m \times n$, then $AB$ is the $l \times n$ matrix with

$$(AB)_{ij} = \sum_{k=1}^{m} a_{ik}\,b_{kj} = (\text{row } i \text{ of } A) \cdot (\text{column } j \text{ of } B)$$

It is defined only when the number of columns of $A$ equals the number of rows of $B$: $(l \times \underline{m})(\underline{m} \times n) = (l \times n)$.

> **Proposition 2.1** (column view) If $A = (\boldsymbol{a}_1\ \cdots\ \boldsymbol{a}_n)$ and $\boldsymbol{x} = (x_1, \dots, x_n)$, then
> $$A\boldsymbol{x} = x_1\boldsymbol{a}_1 + x_2\boldsymbol{a}_2 + \cdots + x_n\boldsymbol{a}_n$$
> Also $AB = (A\boldsymbol{b}_1\ \cdots\ A\boldsymbol{b}_n)$, where $\boldsymbol{b}_j$ is column $j$ of $B$.

**Proof** The $i$-th component of $A\boldsymbol{x}$ is $\sum_j a_{ij}x_j$, the same as the $i$-th component $\sum_j x_j(\boldsymbol{a}_j)_i$ of the right-hand side. The $i$-th entry of column $j$ of $AB$ is $\sum_k a_{ik}b_{kj} = (A\boldsymbol{b}_j)_i$. ∎

The view "$A\boldsymbol{x}$ is a linear combination of the columns of $A$" is used throughout Chapter 4 (systems of equations), Chapter 6 (linear independence) and Chapter 7 (images). A system of linear equations can be written $A\boldsymbol{x} = \boldsymbol{b}$.

$$\begin{cases} 2x + y = 5 \\ x + 3y = 10 \end{cases} \iff \begin{pmatrix} 2 & 1 \\ 1 & 3 \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 5 \\ 10 \end{pmatrix}$$

### Example 2-2

For $A$ and $B$ of Example 2-1, find $AB$ and $BA$.

**Solution**

$$AB = \begin{pmatrix} 2 + 2 & 0 + 6 \\ 6 + 4 & 0 + 12 \end{pmatrix} = \begin{pmatrix} 4 & 6 \\ 10 & 12 \end{pmatrix}, \qquad BA = \begin{pmatrix} 2 + 0 & 4 + 0 \\ 1 + 9 & 2 + 12 \end{pmatrix} = \begin{pmatrix} 2 & 4 \\ 10 & 14 \end{pmatrix}$$

$AB \ne BA$. In general, matrix multiplication is **not commutative**.

### Example 2-3

For $C = \begin{pmatrix} 1 & 0 & 2 \\ -1 & 3 & 1 \end{pmatrix}$ and $D = \begin{pmatrix} 3 & 1 \\ 2 & 1 \\ 1 & 0 \end{pmatrix}$, find $CD$ and $DC$.

**Solution** $(2 \times 3)(3 \times 2) = 2 \times 2$ and $(3 \times 2)(2 \times 3) = 3 \times 3$.

$$CD = \begin{pmatrix} 5 & 1 \\ 4 & 2 \end{pmatrix}, \qquad DC = \begin{pmatrix} 2 & 3 & 7 \\ 1 & 3 & 5 \\ 1 & 0 & 2 \end{pmatrix}$$

## Laws of multiplication

> **Theorem 2.2** Whenever the shapes match
> (1) $(AB)C = A(BC)$ (associativity)　(2) $A(B + C) = AB + AC$, $(A + B)C = AC + BC$ (distributivity)　(3) $(kA)B = A(kB) = k(AB)$

**Proof** (1) Compare the $(i, j)$ entries, swapping the order of summation.

$$((AB)C)_{ij} = \sum_{l}\Big(\sum_{k} a_{ik}b_{kl}\Big)c_{lj} = \sum_{k}\sum_{l} a_{ik}b_{kl}c_{lj} = \sum_{k} a_{ik}\Big(\sum_{l} b_{kl}c_{lj}\Big) = (A(BC))_{ij}$$

(2) $\sum_k a_{ik}(b_{kj} + c_{kj}) = \sum_k a_{ik}b_{kj} + \sum_k a_{ik}c_{kj}$. (3) is similar. ∎

Associativity says "the result of two substitutions does not depend on the order in which they are carried out", which is natural given where the product came from. So $A^n = AA\cdots A$ is well defined regardless of the brackets.

## Special matrices

| Name | What it is |
| --- | --- |
| Identity matrix $E$ (also $I$) | $(i, j)$ entry $\delta_{ij}$ (1 if $i = j$, else 0; Kronecker delta). $AE = EA = A$ |
| Zero matrix $O$ | All entries 0. $A + O = A$, $AO = OA = O$ |
| Diagonal matrix $\mathrm{diag}(d_1, \dots, d_n)$ | Zero off the diagonal. Products multiply the diagonal entries |
| Upper triangular matrix | Zero below the diagonal |
| Transpose ${}^tA$ | $({}^tA)_{ij} = a_{ji}$. Rows and columns are swapped |
| Symmetric matrix | ${}^tA = A$ |

$AE = A$ follows from $\sum_k a_{ik}\delta_{kj} = a_{ij}$ (only the term $k = j$ survives).

### Zero divisors

$$\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}\begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix} = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}$$

$AB = O$ can happen with $A \ne O$ and $B \ne O$. For matrices, "$AB = O$ implies $A = O$ or $B = O$" is false (Chapter 3 shows this cannot happen when an inverse exists).

## Transpose and trace

> **Theorem 2.3** (1) ${}^t({}^tA) = A$, ${}^t(A + B) = {}^tA + {}^tB$　(2) ${}^t(AB) = {}^tB\,{}^tA$ (the order reverses)　(3) $\boldsymbol{a} \cdot \boldsymbol{b} = {}^t\boldsymbol{a}\,\boldsymbol{b}$, $(A\boldsymbol{x}) \cdot \boldsymbol{y} = \boldsymbol{x} \cdot ({}^tA\boldsymbol{y})$

**Proof** (2) Compare the $(i, j)$ entries.

$$({}^t(AB))_{ij} = (AB)_{ji} = \sum_k a_{jk}b_{ki} = \sum_k ({}^tB)_{ik}({}^tA)_{kj} = ({}^tB\,{}^tA)_{ij}$$

(3) ${}^t\boldsymbol{a}\,\boldsymbol{b}$ is the $1 \times 1$ matrix $\sum a_ib_i$. With (2), $(A\boldsymbol{x}) \cdot \boldsymbol{y} = {}^t(A\boldsymbol{x})\boldsymbol{y} = {}^t\boldsymbol{x}\,{}^tA\boldsymbol{y} = \boldsymbol{x} \cdot ({}^tA\boldsymbol{y})$. ∎

The second half of (3) is the identity used most in Chapter 9 (symmetric matrices) and Chapter 10 (least squares).

**Definition** The sum of the diagonal entries of a square matrix is its **trace**: $\mathrm{tr}\,A = a_{11} + \cdots + a_{nn}$.

> **Theorem 2.4** If $A$ is $m \times n$ and $B$ is $n \times m$, then $\mathrm{tr}(AB) = \mathrm{tr}(BA)$.

**Proof** $\mathrm{tr}(AB) = \sum_i\sum_k a_{ik}b_{ki} = \sum_k\sum_i b_{ki}a_{ik} = \mathrm{tr}(BA)$. ∎

Even when $AB \ne BA$, the traces agree. In Chapter 7 this gives "similar matrices have the same trace".

## Exercises

1. Compute $\begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}\begin{pmatrix} 1 & -1 \\ 2 & 4 \end{pmatrix}$.
2. For $A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$, find $A^n$ (prove it by induction).
3. (Proof) Show that $A\,{}^tA$ and ${}^tA\,A$ are symmetric for every matrix $A$.
4. (Proof) Show that there are no square matrices $A$, $B$ of order $n$ with $AB - BA = E$.
5. (Proof) Let $A$ be $m \times n$. Show that if $A\boldsymbol{x} = \boldsymbol{0}$ for every $\boldsymbol{x} \in \mathbb{R}^n$, then $A = O$.

## Answers to the exercises

1. $\begin{pmatrix} 4 & 2 \\ 6 & 12 \end{pmatrix}$
2. $A^n = \begin{pmatrix} 1 & 2n \\ 0 & 1 \end{pmatrix}$. It holds for $n = 1$, and if it holds for $n$, then $A^{n+1} = A^nA = \begin{pmatrix} 1 & 2n \\ 0 & 1 \end{pmatrix}\begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 1 & 2n + 2 \\ 0 & 1 \end{pmatrix}$
3. By Theorem 2.3, ${}^t(A\,{}^tA) = {}^t({}^tA)\,{}^tA = A\,{}^tA$. The same for ${}^tA\,A$
4. By Theorem 2.4, $\mathrm{tr}(AB - BA) = \mathrm{tr}(AB) - \mathrm{tr}(BA) = 0$, while $\mathrm{tr}\,E = n \ne 0$
5. Put $\boldsymbol{x} = \boldsymbol{e}_j$ (1 in component $j$ only). By Proposition 2.1, $A\boldsymbol{e}_j = \boldsymbol{a}_j = \boldsymbol{0}$. Every column is $\boldsymbol{0}$, so $A = O$
