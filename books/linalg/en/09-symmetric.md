# 9. Inner product spaces and diagonalizing symmetric matrices

## Inner product spaces

**Definition** A rule assigning a real number $(\boldsymbol{u}, \boldsymbol{v})$ to two elements of a real vector space $V$ is an **inner product** if it has the three properties of Proposition 1.1:

1. $(\boldsymbol{u}, \boldsymbol{v}) = (\boldsymbol{v}, \boldsymbol{u})$
2. $(a\boldsymbol{u} + b\boldsymbol{u}', \boldsymbol{v}) = a(\boldsymbol{u}, \boldsymbol{v}) + b(\boldsymbol{u}', \boldsymbol{v})$
3. $(\boldsymbol{v}, \boldsymbol{v}) \ge 0$, with equality only when $\boldsymbol{v} = \boldsymbol{0}$

A vector space with an inner product is an **inner product space**. $\lVert\boldsymbol{v}\rVert = \sqrt{(\boldsymbol{v}, \boldsymbol{v})}$ is the **norm**.

- The standard inner product $(\boldsymbol{a}, \boldsymbol{b}) = {}^t\boldsymbol{a}\,\boldsymbol{b}$ on $\mathbb{R}^n$
- $(f, g) = \int_a^b f(x)g(x)\,dx$ on the space of continuous functions on $[a, b]$

The proofs of Theorem 1.2 (Cauchy–Schwarz), Corollary 1.3 (triangle inequality) and Theorem 1.4 (projection) used only these three properties, so they hold in every inner product space. For functions, for example, $\left(\int fg\right)^2 \le \int f^2\int g^2$.

For complex vector spaces, property 1 is replaced by $(\boldsymbol{u}, \boldsymbol{v}) = \overline{(\boldsymbol{v}, \boldsymbol{u})}$ (the standard inner product on $\mathbb{C}^n$ is $\sum u_i\overline{v_i}$), so that $(\boldsymbol{v}, \boldsymbol{v}) = \sum\lvert v_i\rvert^2$ is a nonnegative real number.

## Orthonormal bases

A basis with $(\boldsymbol{u}_i, \boldsymbol{u}_j) = \delta_{ij}$ is an **orthonormal basis**.

> **Proposition 9.1** If $\boldsymbol{u}_1, \dots, \boldsymbol{u}_n$ is an orthonormal basis, then $\boldsymbol{x} = \sum_i(\boldsymbol{x}, \boldsymbol{u}_i)\,\boldsymbol{u}_i$ and $\lVert\boldsymbol{x}\rVert^2 = \sum_i(\boldsymbol{x}, \boldsymbol{u}_i)^2$.

**Proof** Taking the inner product of $\boldsymbol{x} = \sum_j c_j\boldsymbol{u}_j$ with $\boldsymbol{u}_i$ gives $(\boldsymbol{x}, \boldsymbol{u}_i) = \sum_j c_j(\boldsymbol{u}_j, \boldsymbol{u}_i) = c_i$. For the second part, $(\boldsymbol{x}, \boldsymbol{x}) = \sum_{i,j}c_ic_j\delta_{ij} = \sum c_i^2$. ∎

The coordinates come from inner products alone (no need to solve a system as in Example 6-4). Orthonormal vectors are linearly independent (take the inner product of $\sum c_j\boldsymbol{u}_j = \boldsymbol{0}$ with $\boldsymbol{u}_i$ to get $c_i = 0$).

## Gram–Schmidt orthogonalization

> **Theorem 9.2** From linearly independent $\boldsymbol{a}_1, \dots, \boldsymbol{a}_k$, the following procedure produces orthonormal $\boldsymbol{u}_1, \dots, \boldsymbol{u}_k$ with $\langle\boldsymbol{u}_1, \dots, \boldsymbol{u}_j\rangle = \langle\boldsymbol{a}_1, \dots, \boldsymbol{a}_j\rangle$ for each $j$.
> $$\boldsymbol{a}_j' = \boldsymbol{a}_j - \sum_{i<j}(\boldsymbol{a}_j, \boldsymbol{u}_i)\,\boldsymbol{u}_i, \qquad \boldsymbol{u}_j = \frac{\boldsymbol{a}_j'}{\lVert\boldsymbol{a}_j'\rVert}$$
> In particular, every finite-dimensional inner product space has an orthonormal basis.

**Proof** Induction on $j$. If $\boldsymbol{u}_1, \dots, \boldsymbol{u}_{j-1}$ are orthonormal, then for $l < j$

$$(\boldsymbol{a}_j', \boldsymbol{u}_l) = (\boldsymbol{a}_j, \boldsymbol{u}_l) - \sum_{i<j}(\boldsymbol{a}_j, \boldsymbol{u}_i)(\boldsymbol{u}_i, \boldsymbol{u}_l) = (\boldsymbol{a}_j, \boldsymbol{u}_l) - (\boldsymbol{a}_j, \boldsymbol{u}_l) = 0$$

If $\boldsymbol{a}_j' = \boldsymbol{0}$ then $\boldsymbol{a}_j \in \langle\boldsymbol{u}_1, \dots, \boldsymbol{u}_{j-1}\rangle = \langle\boldsymbol{a}_1, \dots, \boldsymbol{a}_{j-1}\rangle$, against independence, so we can divide. The spans agree because $\boldsymbol{a}_j$ and $\boldsymbol{u}_j$ are each a linear combination of the other together with the earlier vectors. ∎

Each step "subtracts the projection onto the directions already there" (Theorem 1.4).

### Example 9-1

Orthogonalize $\boldsymbol{a}_1 = (1, 1, 0)$, $\boldsymbol{a}_2 = (1, 0, 1)$, $\boldsymbol{a}_3 = (0, 1, 1)$.

**Solution** $\boldsymbol{u}_1 = \frac{1}{\sqrt{2}}(1, 1, 0)$. Since $(\boldsymbol{a}_2, \boldsymbol{u}_1) = \frac{1}{\sqrt{2}}$,

$$\boldsymbol{a}_2' = (1, 0, 1) - \tfrac{1}{2}(1, 1, 0) = \tfrac{1}{2}(1, -1, 2), \qquad \boldsymbol{u}_2 = \tfrac{1}{\sqrt{6}}(1, -1, 2)$$

Since $(\boldsymbol{a}_3, \boldsymbol{u}_1) = \frac{1}{\sqrt{2}}$ and $(\boldsymbol{a}_3, \boldsymbol{u}_2) = \frac{1}{\sqrt{6}}$,

$$\boldsymbol{a}_3' = (0, 1, 1) - \tfrac{1}{2}(1, 1, 0) - \tfrac{1}{6}(1, -1, 2) = \tfrac{2}{3}(-1, 1, 1), \qquad \boldsymbol{u}_3 = \tfrac{1}{\sqrt{3}}(-1, 1, 1)$$

## Orthogonal complements and orthogonal projection

For a subspace $W$, $W^\perp = \{\boldsymbol{x} \mid (\boldsymbol{x}, \boldsymbol{w}) = 0 \text{ for all } \boldsymbol{w} \in W\}$ is the **orthogonal complement**.

> **Theorem 9.3** Let $\boldsymbol{u}_1, \dots, \boldsymbol{u}_k$ be an orthonormal basis of $W$ and put $P_W\boldsymbol{x} = \sum_{i=1}^{k}(\boldsymbol{x}, \boldsymbol{u}_i)\,\boldsymbol{u}_i$.
> (1) $\boldsymbol{x} - P_W\boldsymbol{x} \in W^\perp$. Hence $\boldsymbol{x} = P_W\boldsymbol{x} + (\boldsymbol{x} - P_W\boldsymbol{x})$ splits $\boldsymbol{x}$ uniquely into parts in $W$ and $W^\perp$
> (2) $P_W\boldsymbol{x}$ is the point of $W$ closest to $\boldsymbol{x}$: $\lVert\boldsymbol{x} - \boldsymbol{w}\rVert \ge \lVert\boldsymbol{x} - P_W\boldsymbol{x}\rVert$ for all $\boldsymbol{w} \in W$
> (3) $\dim W + \dim W^\perp = \dim V$

**Proof** (1) $(\boldsymbol{x} - P_W\boldsymbol{x}, \boldsymbol{u}_j) = (\boldsymbol{x}, \boldsymbol{u}_j) - (\boldsymbol{x}, \boldsymbol{u}_j) = 0$, and elements of $W$ are linear combinations of the $\boldsymbol{u}_j$. The split is unique because an element $\boldsymbol{y}$ of $W \cap W^\perp$ has $(\boldsymbol{y}, \boldsymbol{y}) = 0$, so $\boldsymbol{y} = \boldsymbol{0}$.
(2) In $\boldsymbol{x} - \boldsymbol{w} = (\boldsymbol{x} - P_W\boldsymbol{x}) + (P_W\boldsymbol{x} - \boldsymbol{w})$ the first part is in $W^\perp$ and the second in $W$, so they are orthogonal and Pythagoras gives

$$\lVert\boldsymbol{x} - \boldsymbol{w}\rVert^2 = \lVert\boldsymbol{x} - P_W\boldsymbol{x}\rVert^2 + \lVert P_W\boldsymbol{x} - \boldsymbol{w}\rVert^2 \ge \lVert\boldsymbol{x} - P_W\boldsymbol{x}\rVert^2$$

(3) $P_W: V \to V$ is linear with image $W$ and kernel $W^\perp$ (by (1), $P_W\boldsymbol{x} = \boldsymbol{0} \iff \boldsymbol{x} \in W^\perp$). Apply rank–nullity. ∎

$P_W$ is the **orthogonal projection** onto $W$. Least squares in Chapter 10 is exactly (2).

## Orthogonal matrices

**Definition** A real square matrix $P$ with ${}^tPP = E$ is an **orthogonal matrix** (by Corollary 4.6, $P^{-1} = {}^tP$ and also $P\,{}^tP = E$).

> **Theorem 9.4** For a real square matrix $P$ the following are equivalent. (a) $P$ is orthogonal　(b) the columns of $P$ form an orthonormal basis　(c) $(P\boldsymbol{a}) \cdot (P\boldsymbol{b}) = \boldsymbol{a} \cdot \boldsymbol{b}$ for all $\boldsymbol{a}$, $\boldsymbol{b}$. Moreover, an orthogonal matrix has $\det P = \pm 1$.

**Proof** (a)⇔(b): the $(i, j)$ entry of ${}^tPP$ is the inner product $\boldsymbol{p}_i \cdot \boldsymbol{p}_j$ of columns $i$ and $j$; (a) says it is $\delta_{ij}$. (a)⇒(c): $(P\boldsymbol{a}) \cdot (P\boldsymbol{b}) = {}^t\boldsymbol{a}\,{}^tPP\boldsymbol{b} = {}^t\boldsymbol{a}\,\boldsymbol{b}$ (Theorem 2.3). (c)⇒(b): with $\boldsymbol{a} = \boldsymbol{e}_i$, $\boldsymbol{b} = \boldsymbol{e}_j$, $\boldsymbol{p}_i \cdot \boldsymbol{p}_j = \delta_{ij}$. Finally $\det({}^tP)\det P = (\det P)^2 = 1$. ∎

Since it preserves inner products, an orthogonal matrix **preserves lengths and angles**. $\det P = 1$ is a rotation; $-1$ includes a reflection. $R(\theta)$ of Chapter 3 is the typical example.

## Diagonalizing real symmetric matrices

> **Theorem 9.5** For a real symmetric matrix $A$ (${}^tA = A$)
> (1) all eigenvalues are real, and the eigenvectors can be taken real
> (2) eigenvectors for distinct eigenvalues are orthogonal
> (3) (**spectral theorem**) there is an orthogonal matrix $P$ with ${}^tPAP = P^{-1}AP$ diagonal

**Proof** (1) Let $A\boldsymbol{x} = \lambda\boldsymbol{x}$ with $\boldsymbol{x} \in \mathbb{C}^n$, $\boldsymbol{x} \ne \boldsymbol{0}$, and put $s = {}^t\overline{\boldsymbol{x}}A\boldsymbol{x} = \lambda\,{}^t\overline{\boldsymbol{x}}\boldsymbol{x} = \lambda\sum\lvert x_i\rvert^2$. Since $A$ is real and symmetric,

$$\overline{s} = {}^t\boldsymbol{x}A\overline{\boldsymbol{x}} = {}^t\big({}^t\boldsymbol{x}A\overline{\boldsymbol{x}}\big) = {}^t\overline{\boldsymbol{x}}\,{}^tA\,\boldsymbol{x} = s$$

(a $1 \times 1$ matrix equals its transpose). $s$ and $\sum\lvert x_i\rvert^2 > 0$ are real, so $\lambda$ is real. $A - \lambda E$ is then a real matrix, elimination stays within the reals, and a real solution $\boldsymbol{x} \ne \boldsymbol{0}$ exists.
(2) If $A\boldsymbol{p} = \lambda\boldsymbol{p}$ and $A\boldsymbol{q} = \mu\boldsymbol{q}$, Theorem 2.3 (3) and ${}^tA = A$ give

$$\lambda(\boldsymbol{p} \cdot \boldsymbol{q}) = (A\boldsymbol{p}) \cdot \boldsymbol{q} = \boldsymbol{p} \cdot (A\boldsymbol{q}) = \mu(\boldsymbol{p} \cdot \boldsymbol{q})$$

so $(\lambda - \mu)(\boldsymbol{p} \cdot \boldsymbol{q}) = 0$, and $\lambda \ne \mu$ gives $\boldsymbol{p} \cdot \boldsymbol{q} = 0$.
(3) Induction on $n$. Take a real eigenvalue $\lambda_1$ and a unit eigenvector $\boldsymbol{u}_1$ by (1), extend to an orthonormal basis $\boldsymbol{u}_1, \dots, \boldsymbol{u}_n$ by Theorems 6.6 and 9.2, and put $Q = (\boldsymbol{u}_1\ \cdots\ \boldsymbol{u}_n)$. Since $A\boldsymbol{u}_1 = \lambda_1\boldsymbol{u}_1$, the first column of ${}^tQAQ$ is $(\lambda_1, 0, \dots, 0)$. ${}^tQAQ$ is symmetric (${}^t({}^tQAQ) = {}^tQ\,{}^tA\,Q$), so its first row is the same, and

$${}^tQAQ = \begin{pmatrix} \lambda_1 & {}^t\boldsymbol{0} \\ \boldsymbol{0} & A' \end{pmatrix}$$

$A'$ is a real symmetric matrix of order $n - 1$, so by the induction hypothesis an orthogonal $Q'$ diagonalizes it. $P = Q\begin{pmatrix} 1 & {}^t\boldsymbol{0} \\ \boldsymbol{0} & Q' \end{pmatrix}$ is a product of orthogonal matrices, hence orthogonal, and ${}^tPAP$ is diagonal. ∎

Chapter 8 had matrices that cannot be diagonalized; symmetric matrices never have that problem.

> **Procedure** (1) find the eigenvalues　(2) find a basis of each eigenspace　(3) apply Gram–Schmidt within each eigenspace (different eigenspaces are automatically orthogonal by (2))　(4) put all of them as the columns of $P$

### Example 9-2

Diagonalize $A = \begin{pmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}$ by an orthogonal matrix.

**Solution** Adding the second and third rows to the first makes the first row $(\lambda - 4)(1, 1, 1)$. Factor it out and subtract the first row from the second and third:

$$\varphi_A(\lambda) = (\lambda - 4)\begin{vmatrix} 1 & 1 & 1 \\ -1 & \lambda - 2 & -1 \\ -1 & -1 & \lambda - 2 \end{vmatrix} = (\lambda - 4)\begin{vmatrix} 1 & 1 & 1 \\ 0 & \lambda - 1 & 0 \\ 0 & 0 & \lambda - 1 \end{vmatrix} = (\lambda - 4)(\lambda - 1)^2$$

(the second step **adds** the first row to the second and third).

- $\lambda = 4$: eliminating $A - 4E$ gives $x = y = z$. $\boldsymbol{u}_1 = \frac{1}{\sqrt{3}}(1, 1, 1)$
- $\lambda = 1$: every row of $A - E$ is $(1, 1, 1)$, so $x + y + z = 0$ (2-dimensional). Choose two orthogonal vectors in it, $(1, -1, 0)$ and $(1, 1, -2)$

$$P = \begin{pmatrix} \frac{1}{\sqrt{3}} & \frac{1}{\sqrt{2}} & \frac{1}{\sqrt{6}} \\ \frac{1}{\sqrt{3}} & -\frac{1}{\sqrt{2}} & \frac{1}{\sqrt{6}} \\ \frac{1}{\sqrt{3}} & 0 & -\frac{2}{\sqrt{6}} \end{pmatrix}, \qquad {}^tPAP = \mathrm{diag}(4, 1, 1)$$

## Quadratic forms

An expression like $ax^2 + 2bxy + cy^2 = {}^t\boldsymbol{x}A\boldsymbol{x}$ with $A = \begin{pmatrix} a & b \\ b & c \end{pmatrix}$ is a **quadratic form** (with $n$ variables too, splitting each cross coefficient in half gives a symmetric matrix).

> **Theorem 9.6** Let $A$ be real symmetric with eigenvalues $\lambda_1 \ge \cdots \ge \lambda_n$, and ${}^tPAP = \mathrm{diag}(\lambda_1, \dots, \lambda_n)$.
> (1) With $\boldsymbol{x} = P\boldsymbol{X}$, ${}^t\boldsymbol{x}A\boldsymbol{x} = \lambda_1X_1^2 + \cdots + \lambda_nX_n^2$ (**standard form**)
> (2) For $\lvert\boldsymbol{x}\rvert = 1$, $\lambda_n \le {}^t\boldsymbol{x}A\boldsymbol{x} \le \lambda_1$. The maximum $\lambda_1$ is attained at a unit eigenvector for $\lambda_1$
> (3) ${}^t\boldsymbol{x}A\boldsymbol{x} > 0$ for all $\boldsymbol{x} \ne \boldsymbol{0}$ (**positive definite**) $\iff$ all eigenvalues are positive

**Proof** (1) ${}^t\boldsymbol{x}A\boldsymbol{x} = {}^t\boldsymbol{X}\,({}^tPAP)\,\boldsymbol{X}$. (2) $P$ preserves length, so $\lvert\boldsymbol{X}\rvert = 1$, that is $\sum X_i^2 = 1$.

$$\lambda_n = \lambda_n\sum X_i^2 \le \sum\lambda_iX_i^2 \le \lambda_1\sum X_i^2 = \lambda_1$$

Equality on the right holds at $\boldsymbol{X} = \boldsymbol{e}_1$, that is $\boldsymbol{x} = P\boldsymbol{e}_1$ (the first column of $P$, an eigenvector for $\lambda_1$). (3) ⇐ follows from (1). For ⇒, taking $\boldsymbol{x}$ an eigenvector for $\lambda_i$ gives ${}^t\boldsymbol{x}A\boldsymbol{x} = \lambda_i\lvert\boldsymbol{x}\rvert^2 > 0$. ∎

(2) is at the heart of principal component analysis in Chapter 10.

### Example 9-3

What curve is $5x^2 - 4xy + 2y^2 = 6$?

**Solution** $A = \begin{pmatrix} 5 & -2 \\ -2 & 2 \end{pmatrix}$, $\varphi_A = \lambda^2 - 7\lambda + 6 = (\lambda - 1)(\lambda - 6)$.

- $\lambda = 1$: $4x - 2y = 0$ gives $\frac{1}{\sqrt{5}}(1, 2)$
- $\lambda = 6$: $-x - 2y = 0$ gives $\frac{1}{\sqrt{5}}(-2, 1)$

Taking these as the new $X$- and $Y$-axes gives $X^2 + 6Y^2 = 6$, that is $\frac{X^2}{6} + Y^2 = 1$: a tilted ellipse with semi-axis $\sqrt{6}$ along $(1, 2)$ and semi-axis 1 along $(-2, 1)$.

![5x² − 4xy + 2y² = 6 is an ellipse whose axes point along the eigenvectors](images/en/ellipse.svg)

## Exercises

1. Check that $\begin{pmatrix} \frac{3}{5} & -\frac{4}{5} \\ \frac{4}{5} & \frac{3}{5} \end{pmatrix}$ is an orthogonal matrix.
2. Diagonalize $A = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ by an orthogonal matrix.
3. What curve is $x^2 + 4xy + y^2 = 3$?
4. (Proof) Show that a real eigenvalue of an orthogonal matrix is $\pm 1$.
5. (Proof) Show that for any real matrix $A$, ${}^tAA$ is symmetric and all its eigenvalues are at least 0.
6. (Proof) Find the maximum and minimum of $3x^2 + 2xy + 3y^2$ on $\lvert\boldsymbol{x}\rvert = 1$.

## Answers to the exercises

1. The inner product of the columns is $-\frac{12}{25} + \frac{12}{25} = 0$ and each has length $\sqrt{\frac{9}{25} + \frac{16}{25}} = 1$. Orthonormal (Theorem 9.4). $\det = 1$, a rotation
2. Eigenvalues $3, -1$ with eigenvectors $(1, 1)$, $(1, -1)$. $P = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$, ${}^tPAP = \mathrm{diag}(3, -1)$
3. With the matrix of 2, $3X^2 - Y^2 = 3$, that is $X^2 - \frac{Y^2}{3} = 1$: a hyperbola with axis along $(1, 1)$ (not an ellipse, since one eigenvalue is negative)
4. If $P\boldsymbol{x} = \lambda\boldsymbol{x}$ ($\boldsymbol{x}$ real, $\ne \boldsymbol{0}$), Theorem 9.4 (c) gives $\lvert\boldsymbol{x}\rvert = \lvert P\boldsymbol{x}\rvert = \lvert\lambda\rvert\lvert\boldsymbol{x}\rvert$. So $\lvert\lambda\rvert = 1$
5. ${}^t({}^tAA) = {}^tAA$. If $\lambda$ is an eigenvalue with a real eigenvector $\boldsymbol{x}$ (Theorem 9.5 (1)), then $\lambda\lvert\boldsymbol{x}\rvert^2 = {}^t\boldsymbol{x}\,{}^tAA\boldsymbol{x} = \lvert A\boldsymbol{x}\rvert^2 \ge 0$
6. $A = \begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$, $\varphi_A = (\lambda - 3)^2 - 1 = (\lambda - 2)(\lambda - 4)$. By Theorem 9.6 (2), the maximum is 4 (at $\boldsymbol{x} = \pm\frac{1}{\sqrt{2}}(1, 1)$) and the minimum is 2 (at $\pm\frac{1}{\sqrt{2}}(1, -1)$)
