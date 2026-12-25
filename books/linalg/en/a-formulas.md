# Appendix A. Summary of theorems and formulas

## Vectors and matrices (Chapters 1–3)

| Item | Formula / property |
| --- | --- |
| Cauchy–Schwarz (Theorem 1.2) | $\lvert\boldsymbol{a} \cdot \boldsymbol{b}\rvert \le \lvert\boldsymbol{a}\rvert\lvert\boldsymbol{b}\rvert$ |
| Triangle inequality (Corollary 1.3) | $\lvert\boldsymbol{a} + \boldsymbol{b}\rvert \le \lvert\boldsymbol{a}\rvert + \lvert\boldsymbol{b}\rvert$ |
| Projection (Theorem 1.4) | $\dfrac{\boldsymbol{a} \cdot \boldsymbol{b}}{\lvert\boldsymbol{a}\rvert^2}\boldsymbol{a}$ |
| Cross product (Theorem 1.5) | $\lvert\boldsymbol{a} \times \boldsymbol{b}\rvert^2 = \lvert\boldsymbol{a}\rvert^2\lvert\boldsymbol{b}\rvert^2 - (\boldsymbol{a} \cdot \boldsymbol{b})^2$ |
| Product | $(AB)_{ij} = \sum_k a_{ik}b_{kj}$; in general $AB \ne BA$ |
| Transpose (Theorem 2.3) | ${}^t(AB) = {}^tB\,{}^tA$, $(A\boldsymbol{x}) \cdot \boldsymbol{y} = \boldsymbol{x} \cdot ({}^tA\boldsymbol{y})$ |
| Trace (Theorem 2.4) | $\mathrm{tr}(AB) = \mathrm{tr}(BA)$ |
| 2×2 inverse (Theorem 3.2) | $\dfrac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$ |
| Inverse of a product (Proposition 3.3) | $(AB)^{-1} = B^{-1}A^{-1}$ |
| Rotation (Example 3-6) | $R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$, $R(\beta)R(\alpha) = R(\alpha + \beta)$ |
| Area (Theorem 3.6) | The parallelogram has area $\lvert ad - bc\rvert$ |

## Systems of equations and determinants (Chapters 4 and 5)

| Item | Formula / property |
| --- | --- |
| Existence of solutions (Theorem 4.3) | Solvable $\iff \mathrm{rank}\,A = \mathrm{rank}(A \mid \boldsymbol{b})$; $n - \mathrm{rank}\,A$ free variables |
| Corollary 4.4 | A homogeneous system with fewer equations than unknowns has a nonzero solution |
| Inverse (Theorem 4.5) | $(A \mid E) \to (E \mid A^{-1})$ |
| Permutation formula (Theorem 5.3) | $\det A = \sum_\sigma\mathrm{sgn}(\sigma)\,a_{1\sigma(1)}\cdots a_{n\sigma(n)}$ |
| Properties (Theorem 5.4) | Swapping rows changes the sign; $\det{}^tA = \det A$; $\det(AB) = \det A\det B$ |
| Cofactor expansion (Theorem 5.5) | $\det A = \sum_j a_{ij}\tilde{a}_{ij}$, $\tilde{a}_{ij} = (-1)^{i+j}D_{ij}$ |
| Inverse (Theorem 5.6) | $A^{-1} = \dfrac{1}{\det A}\tilde{A}$ |
| Cramer (Theorem 5.7) | $x_j = \dfrac{\det A_j}{\det A}$ |

## Vector spaces and linear maps (Chapters 6 and 7)

| Item | Formula / property |
| --- | --- |
| Dimension (Corollary 6.5) | Every basis has the same number of vectors, $\dim V$ |
| Dimension formula (Theorem 6.7) | $\dim(W_1 + W_2) = \dim W_1 + \dim W_2 - \dim(W_1 \cap W_2)$ |
| Representation matrix (Theorem 7.1) | Columns are the coordinates of the images of the basis |
| Rank–nullity (Theorem 7.4) | $\dim\mathrm{Ker}\,f + \dim\mathrm{Im}\,f = \dim V$ |
| Rank (Corollary 7.6) | Row rank = column rank |
| Change of basis (Theorem 7.7) | $B = P^{-1}AP$ |

## Eigenvalues and inner product spaces (Chapters 8–10)

| Item | Formula / property |
| --- | --- |
| Characteristic polynomial (Theorem 8.2) | $\varphi_A(\lambda) = \det(\lambda E - A)$; sum of eigenvalues $= \mathrm{tr}\,A$, product $= \det A$ |
| Diagonalization (Theorems 8.3, 8.6) | A basis of eigenvectors exists $\iff$ geometric = algebraic multiplicity for every eigenvalue |
| Cayley–Hamilton (Theorem 8.7) | $\varphi_A(A) = O$ |
| Orthonormal basis (Proposition 9.1) | $\boldsymbol{x} = \sum_i(\boldsymbol{x}, \boldsymbol{u}_i)\,\boldsymbol{u}_i$ |
| Projection (Theorem 9.3) | $P_W\boldsymbol{x}$ is the point of $W$ closest to $\boldsymbol{x}$ |
| Orthogonal matrix (Theorem 9.4) | ${}^tPP = E$; preserves inner products; $\det P = \pm 1$ |
| Spectral theorem (Theorem 9.5) | A real symmetric matrix can be diagonalized by an orthogonal matrix |
| Quadratic form (Theorem 9.6) | For $\lvert\boldsymbol{x}\rvert = 1$, $\lambda_n \le {}^t\boldsymbol{x}A\boldsymbol{x} \le \lambda_1$ |
| Normal equations (Theorem 10.2) | ${}^tXX\hat{\boldsymbol{\beta}} = {}^tX\boldsymbol{y}$ |
| Principal components (Theorem 10.3) | The variance ${}^t\boldsymbol{w}C\boldsymbol{w}$ has maximum $\lambda_1$; total variance $\mathrm{tr}\,C$ |
| Singular value decomposition (Theorem 10.4) | $A = U\Sigma\,{}^tV$; $\sigma_i^2$ are the eigenvalues of ${}^tAA$ |

## Equivalent statements for a square matrix $A$ of order $n$

- $A$ is invertible
- $\det A \ne 0$
- $\mathrm{rank}\,A = n$
- The columns (rows) of $A$ are linearly independent
- $\mathrm{Ker}\,A = \{\boldsymbol{0}\}$
- $A\boldsymbol{x} = \boldsymbol{b}$ has exactly one solution for every $\boldsymbol{b}$
- 0 is not an eigenvalue of $A$
