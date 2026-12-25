# 8. Eigenvalues and eigenvectors

## Eigenvalues and eigenvectors

**Definition** For a square matrix $A$ of order $n$, a $\lambda \in K$ with

$$A\boldsymbol{x} = \lambda\boldsymbol{x}, \qquad \boldsymbol{x} \ne \boldsymbol{0}$$

is an **eigenvalue**, and $\boldsymbol{x}$ is an **eigenvector** for $\lambda$. $W(\lambda) = \mathrm{Ker}(A - \lambda E)$ is the **eigenspace** of $\lambda$ ($\boldsymbol{0}$ together with all eigenvectors; a subspace by Proposition 7.2).

![Eigenvectors of A = (4 1; 2 3). (1, 1) becomes 5 times and (1, −2) 2 times longer, without changing direction](images/en/eigen.svg)

Along an eigenvector, $A$ is just multiplication by $\lambda$. $A$ looked diagonal in Example 7-4 because the basis vectors $\boldsymbol{p}_1$, $\boldsymbol{p}_2$ were eigenvectors.

## The characteristic polynomial

> **Theorem 8.1** $\lambda$ is an eigenvalue of $A$ $\iff$ $\det(\lambda E - A) = 0$.

**Proof** $A\boldsymbol{x} = \lambda\boldsymbol{x} \iff (\lambda E - A)\boldsymbol{x} = \boldsymbol{0}$. This has a solution $\boldsymbol{x} \ne \boldsymbol{0}$ $\iff$ $\lambda E - A$ is not invertible (Theorem 4.5) $\iff$ $\det(\lambda E - A) = 0$ (Theorem 5.4 (7)). ∎

$\varphi_A(\lambda) = \det(\lambda E - A)$ is the **characteristic polynomial**, and $\varphi_A(\lambda) = 0$ the **characteristic equation**. In the permutation formula (Theorem 5.3) each term has degree at most $n$ in $\lambda$, so $\varphi_A$ is a polynomial of degree $n$.

> **Theorem 8.2** (1) $\varphi_A(\lambda) = \lambda^n - (\mathrm{tr}\,A)\lambda^{n-1} + \cdots + (-1)^n\det A$
> (2) If $\varphi_A(\lambda) = (\lambda - \lambda_1)\cdots(\lambda - \lambda_n)$ over $\mathbb{C}$, then $\lambda_1 + \cdots + \lambda_n = \mathrm{tr}\,A$ and $\lambda_1\cdots\lambda_n = \det A$
> (3) Similar matrices have the same characteristic polynomial (and hence the same eigenvalues)

**Proof** (1) In the permutation formula, a term with $\sigma \ne \mathrm{id}$ misses at least two diagonal entries $\lambda - a_{ii}$ (no permutation moves exactly one index), so it has degree at most $n - 2$ in $\lambda$. The $\lambda^n$ and $\lambda^{n-1}$ terms come only from $(\lambda - a_{11})\cdots(\lambda - a_{nn})$ for $\sigma = \mathrm{id}$, with coefficients $1$ and $-\sum a_{ii}$. The constant term is $\varphi_A(0) = \det(-A) = (-1)^n\det A$.
(2) Compare the coefficient $-\sum\lambda_i$ of $\lambda^{n-1}$ and the constant term $(-1)^n\prod\lambda_i$ of the expanded $(\lambda - \lambda_1)\cdots(\lambda - \lambda_n)$ with (1).
(3) $\det(\lambda E - P^{-1}AP) = \det(P^{-1}(\lambda E - A)P) = \det(\lambda E - A)$ (as in Exercise 5-6). ∎

For order 2, $\varphi_A(\lambda) = \lambda^2 - (\mathrm{tr}\,A)\lambda + \det A$, the shape of the Cayley–Hamilton identity of Chapter 3.

### Example 8-1

Find the eigenvalues and eigenvectors of $A = \begin{pmatrix} 4 & 1 \\ 2 & 3 \end{pmatrix}$.

**Solution** $\varphi_A(\lambda) = \lambda^2 - 7\lambda + 10 = (\lambda - 2)(\lambda - 5)$.

- $\lambda = 5$: $(A - 5E)\boldsymbol{x} = \begin{pmatrix} -1 & 1 \\ 2 & -2 \end{pmatrix}\boldsymbol{x} = \boldsymbol{0}$ gives $-x + y = 0$. Eigenvectors $t(1, 1)$ ($t \ne 0$)
- $\lambda = 2$: $\begin{pmatrix} 2 & 1 \\ 2 & 1 \end{pmatrix}\boldsymbol{x} = \boldsymbol{0}$ gives $2x + y = 0$. Eigenvectors $t(1, -2)$

For an eigenvalue, the two rows of $A - \lambda E$ are always proportional ($\det = 0$). The sum $5 + 2 = 7 = \mathrm{tr}\,A$ and the product $10 = \det A$ (Theorem 8.2).

### Example 8-2

Find the eigenvalues and eigenvectors of $A = \begin{pmatrix} 1 & 2 & 0 \\ 0 & 3 & 0 \\ 2 & -4 & 2 \end{pmatrix}$.

**Solution** Expanding along the third column,

$$\varphi_A(\lambda) = \begin{vmatrix} \lambda - 1 & -2 & 0 \\ 0 & \lambda - 3 & 0 \\ -2 & 4 & \lambda - 2 \end{vmatrix} = (\lambda - 2)\begin{vmatrix} \lambda - 1 & -2 \\ 0 & \lambda - 3 \end{vmatrix} = (\lambda - 1)(\lambda - 2)(\lambda - 3)$$

- $\lambda = 1$: $y = 0$, $2x + z = 0$, so $t(1, 0, -2)$
- $\lambda = 2$: $x = y = 0$, so $t(0, 0, 1)$
- $\lambda = 3$: $x = y$, $z = -2y$, so $t(1, 1, -2)$

Check: $A(1, 1, -2) = (3, 3, -6)$.

## Diagonalization

> **Theorem 8.3** $A$ is diagonalizable (there is an invertible $P$ with $P^{-1}AP$ diagonal) $\iff$ $A$ has $n$ linearly independent eigenvectors. Then the columns of $P$ are eigenvectors and the diagonal entries are the eigenvalues.

**Proof** With $P = (\boldsymbol{p}_1\ \cdots\ \boldsymbol{p}_n)$ and $D = \mathrm{diag}(\lambda_1, \dots, \lambda_n)$, Proposition 2.1 gives

$$AP = (A\boldsymbol{p}_1\ \cdots\ A\boldsymbol{p}_n), \qquad PD = (\lambda_1\boldsymbol{p}_1\ \cdots\ \lambda_n\boldsymbol{p}_n)$$

So $AP = PD \iff A\boldsymbol{p}_j = \lambda_j\boldsymbol{p}_j$ for all $j$. $P$ is invertible $\iff$ its columns are independent (Theorem 4.5). Since $AP = PD$ is the same as $P^{-1}AP = D$, this completes the equivalence. ∎

> **Theorem 8.4** Eigenvectors $\boldsymbol{p}_1, \dots, \boldsymbol{p}_k$ for distinct eigenvalues $\lambda_1, \dots, \lambda_k$ are linearly independent.

**Proof** Induction on $k$. $k = 1$ holds since $\boldsymbol{p}_1 \ne \boldsymbol{0}$. Assume it for $k - 1$ and let $\sum_{i=1}^{k} c_i\boldsymbol{p}_i = \boldsymbol{0}$. Multiplying by $A - \lambda_kE$, since $(A - \lambda_kE)\boldsymbol{p}_i = (\lambda_i - \lambda_k)\boldsymbol{p}_i$,

$$\sum_{i=1}^{k-1} c_i(\lambda_i - \lambda_k)\,\boldsymbol{p}_i = \boldsymbol{0}$$

By the induction hypothesis $c_i(\lambda_i - \lambda_k) = 0$, and $\lambda_i \ne \lambda_k$, so $c_i = 0$ ($i < k$). The remaining $c_k\boldsymbol{p}_k = \boldsymbol{0}$ gives $c_k = 0$. ∎

> **Corollary 8.5** If the eigenvalues of $A$ (order $n$) are all distinct, $A$ is diagonalizable.

Now consider repeated eigenvalues. If $\varphi_A(\lambda) = \prod(\lambda - \lambda_i)^{m_i}$ (the $\lambda_i$ distinct), $m_i$ is the **algebraic multiplicity** and $g_i = \dim W(\lambda_i)$ the **geometric multiplicity**.

> **Theorem 8.6** (1) $1 \le g_i \le m_i$　(2) $A$ is diagonalizable $\iff$ $g_i = m_i$ for all $i$

**Proof** (1) Extend a basis $\boldsymbol{p}_1, \dots, \boldsymbol{p}_g$ of $W(\lambda_i)$ to a basis of $K^n$ and form $P$. In the first $g$ columns $A\boldsymbol{p}_j = \lambda_i\boldsymbol{p}_j$, so

$$P^{-1}AP = \begin{pmatrix} \lambda_iE_g & * \\ O & C \end{pmatrix}, \qquad \varphi_A(\lambda) = (\lambda - \lambda_i)^{g}\,\varphi_C(\lambda)$$

(by Theorem 8.2 (3), and because a determinant of this shape can be expanded along the first columns in turn). Hence $g \le m_i$.
(2) Put all the bases of the $W(\lambda_i)$ together; by the argument of Theorem 8.4 they are independent (if $\sum_i \boldsymbol{w}_i = \boldsymbol{0}$ with $\boldsymbol{w}_i \in W(\lambda_i)$, the nonzero $\boldsymbol{w}_i$ would be eigenvectors for distinct eigenvalues, so all are $\boldsymbol{0}$). Their number is $\sum g_i \le \sum m_i = n$, with $n$ $\iff$ $g_i = m_i$ for all $i$. Theorem 8.3 finishes the proof. ∎

### A non-diagonalizable example

$A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$: $\varphi_A = (\lambda - 1)^2$, so $m = 2$. $A - E = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ has rank 1, so $g = 2 - 1 = 1 < 2$. It cannot be diagonalized.

### Example 8-3

Diagonalize $A = \begin{pmatrix} 4 & 1 \\ 2 & 3 \end{pmatrix}$ and find $A^n$.

**Solution** By Example 8-1, $P = \begin{pmatrix} 1 & 1 \\ 1 & -2 \end{pmatrix}$ and $P^{-1}AP = D = \mathrm{diag}(5, 2)$. Since $A = PDP^{-1}$,

$$A^n = (PDP^{-1})(PDP^{-1})\cdots(PDP^{-1}) = PD^nP^{-1}$$

(the $P^{-1}P = E$ in between cancel).

$$A^n = \begin{pmatrix} 1 & 1 \\ 1 & -2 \end{pmatrix}\begin{pmatrix} 5^n & 0 \\ 0 & 2^n \end{pmatrix}\frac{1}{3}\begin{pmatrix} 2 & 1 \\ 1 & -1 \end{pmatrix} = \frac{1}{3}\begin{pmatrix} 2 \cdot 5^n + 2^n & 5^n - 2^n \\ 2 \cdot 5^n - 2^{n+1} & 5^n + 2^{n+1} \end{pmatrix}$$

For $n = 1$ this gives back $A$. The simultaneous recurrence $a_{n+1} = 4a_n + b_n$, $b_{n+1} = 2a_n + 3b_n$ has $(a_n, b_n) = A^{n-1}(a_1, b_1)$, so this formula gives the general term.

## The Cayley–Hamilton theorem

> **Theorem 8.7** $\varphi_A(A) = O$.

**Proof** The entries of the adjugate $\tilde{B}(\lambda)$ of $B(\lambda) = \lambda E - A$ are determinants of order $n - 1$, so they have degree at most $n - 1$ in $\lambda$. Write $\tilde{B}(\lambda) = \lambda^{n-1}B_{n-1} + \cdots + \lambda B_1 + B_0$ with matrix coefficients, and $\varphi_A(\lambda) = \lambda^n + c_{n-1}\lambda^{n-1} + \cdots + c_0$. By Theorem 5.6

$$(\lambda E - A)\big(\lambda^{n-1}B_{n-1} + \cdots + B_0\big) = \varphi_A(\lambda)E$$

Comparing the coefficients of each power of $\lambda$,

$$B_{n-1} = E, \quad B_{k-1} - AB_k = c_kE \ (1 \le k \le n - 1), \quad -AB_0 = c_0E$$

Multiply the equation for $\lambda^k$ by $A^k$ on the left and add them all. The left-hand side $A^nB_{n-1} + \sum_k(A^kB_{k-1} - A^{k+1}B_k) - AB_0$ telescopes to $O$, and the right-hand side is $A^n + c_{n-1}A^{n-1} + \cdots + c_0E = \varphi_A(A)$. ∎

(It is wrong to "substitute" the matrix $A$ for $\lambda$ and write $\det(AE - A) = 0$. The correct procedure is to compare coefficients first and then put in $A$.)

## A first look at the Jordan normal form

A matrix that cannot be diagonalized can still be brought close to diagonal form. We look at order 2.

> **Theorem 8.8** If a 2×2 matrix $A$ is not diagonalizable, then $\varphi_A(\lambda) = (\lambda - \alpha)^2$, and $P^{-1}AP = \begin{pmatrix} \alpha & 1 \\ 0 & \alpha \end{pmatrix}$ for some invertible $P$.

**Proof** With two distinct eigenvalues it would be diagonalizable by Corollary 8.5, so there is a double root $\alpha$. Put $N = A - \alpha E$; by Theorem 8.7, $N^2 = \varphi_A(A) = O$. Since $A$ is not diagonalizable, $N \ne O$ (if $N = O$ then $A = \alpha E$). Take $\boldsymbol{v}$ with $N\boldsymbol{v} \ne \boldsymbol{0}$ and put $\boldsymbol{w} = N\boldsymbol{v}$. Since $N\boldsymbol{w} = N^2\boldsymbol{v} = \boldsymbol{0}$,

$$A\boldsymbol{w} = \alpha\boldsymbol{w}, \qquad A\boldsymbol{v} = \alpha\boldsymbol{v} + \boldsymbol{w}$$

$\boldsymbol{w}$ and $\boldsymbol{v}$ are independent (multiplying $a\boldsymbol{w} + b\boldsymbol{v} = \boldsymbol{0}$ by $N$ gives $b\boldsymbol{w} = \boldsymbol{0}$, so $b = 0$ and then $a = 0$). With $P = (\boldsymbol{w}\ \boldsymbol{v})$, column $j$ of the representation matrix is the coordinate vector of the image (Theorem 7.1), which gives the form above. ∎

In general, every square matrix is similar over $\mathbb{C}$ to a **Jordan normal form**, a block diagonal matrix of blocks $J(\alpha, k) = \alpha E_k + N_k$ ($N_k$ has 1 just above the diagonal and 0 elsewhere). The proof uses the decomposition into generalized eigenspaces $\mathrm{Ker}(A - \alpha E)^{m}$. $J^n$ can be computed by the binomial theorem. For order 2, $N^2 = O$, so

$$\begin{pmatrix} \alpha & 1 \\ 0 & \alpha \end{pmatrix}^n = (\alpha E + N)^n = \alpha^nE + n\alpha^{n-1}N = \begin{pmatrix} \alpha^n & n\alpha^{n-1} \\ 0 & \alpha^n \end{pmatrix}$$

## Exercises

1. Find the eigenvalues and eigenvectors of $\begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$.
2. Diagonalize $\begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$.
3. A 3×3 matrix $A$ has eigenvalues $1, 2, 4$. Find $\det A$ and $\mathrm{tr}\,A$.
4. (Proof) Show that $A$ is invertible $\iff$ 0 is not an eigenvalue of $A$.
5. (Proof) Show that if $\lambda$ is an eigenvalue of $A$, then $\lambda^k$ is an eigenvalue of $A^k$, and if $A$ is invertible, $1/\lambda$ is an eigenvalue of $A^{-1}$.
6. Find $A^n$ for $A = \begin{pmatrix} 3 & 1 \\ -1 & 1 \end{pmatrix}$.

## Answers to the exercises

1. $\varphi = (\lambda - 1)^2 - 4 = (\lambda - 3)(\lambda + 1)$. $\lambda = 3$: $t(1, 1)$; $\lambda = -1$: $t(1, -1)$
2. The eigenvalues are the diagonal entries $2, 3$ (the determinant of a triangular matrix is the product of the diagonal). $\lambda = 2$: $(1, 0)$; $\lambda = 3$: $(1, 1)$. $P = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, $P^{-1}AP = \mathrm{diag}(2, 3)$
3. By Theorem 8.2, $\det A = 8$ and $\mathrm{tr}\,A = 7$
4. 0 is an eigenvalue $\iff \det(0E - A) = (-1)^n\det A = 0 \iff$ not invertible (Theorem 5.4 (7))
5. If $A\boldsymbol{x} = \lambda\boldsymbol{x}$, then $A^k\boldsymbol{x} = A^{k-1}(\lambda\boldsymbol{x}) = \cdots = \lambda^k\boldsymbol{x}$. If $A$ is invertible, $\lambda \ne 0$ by 4, and $\boldsymbol{x} = A^{-1}A\boldsymbol{x} = \lambda A^{-1}\boldsymbol{x}$ gives $A^{-1}\boldsymbol{x} = \frac{1}{\lambda}\boldsymbol{x}$
6. $\varphi = \lambda^2 - 4\lambda + 4 = (\lambda - 2)^2$. $N = A - 2E = \begin{pmatrix} 1 & 1 \\ -1 & -1 \end{pmatrix}$ has $N^2 = O$. $2E$ and $N$ commute, so the binomial theorem gives $A^n = 2^nE + n2^{n-1}N = 2^{n-1}\begin{pmatrix} 2 + n & n \\ -n & 2 - n \end{pmatrix}$
