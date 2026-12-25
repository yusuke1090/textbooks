# 10. Links to statistics and machine learning

Regression in the statistics book, and principal component analysis and the singular value decomposition in the machine learning book, are built from the theorems of Chapters 1–9. This chapter derives them.

## Least squares

To fit a line $y = \beta_0 + \beta_1x$ to data $(x_k, y_k)$ ($k = 1, \dots, n$), put

$$X = \begin{pmatrix} 1 & x_1 \\ \vdots & \vdots \\ 1 & x_n \end{pmatrix}, \qquad \boldsymbol{y} = \begin{pmatrix} y_1 \\ \vdots \\ y_n \end{pmatrix}, \qquad \boldsymbol{\beta} = \begin{pmatrix} \beta_0 \\ \beta_1 \end{pmatrix}$$

We would like to solve $X\boldsymbol{\beta} = \boldsymbol{y}$, but for $n > 2$ there is usually no solution (Theorem 4.3). So we minimize the **residual sum of squares** $\lvert\boldsymbol{y} - X\boldsymbol{\beta}\rvert^2$. With more explanatory variables, $X$ simply becomes $n \times p$.

> **Lemma 10.1** For a real matrix $X$, $\mathrm{Ker}\,{}^tXX = \mathrm{Ker}\,X$. In particular, if the columns of $X$ are linearly independent, ${}^tXX$ is invertible.

**Proof** If $X\boldsymbol{v} = \boldsymbol{0}$ then ${}^tXX\boldsymbol{v} = \boldsymbol{0}$. Conversely, if ${}^tXX\boldsymbol{v} = \boldsymbol{0}$, then

$$0 = {}^t\boldsymbol{v}\,{}^tXX\boldsymbol{v} = {}^t(X\boldsymbol{v})(X\boldsymbol{v}) = \lvert X\boldsymbol{v}\rvert^2$$

so $X\boldsymbol{v} = \boldsymbol{0}$. If the columns are independent, $\mathrm{Ker}\,X = \{\boldsymbol{0}\}$, so ${}^tXX$ is invertible (Theorem 4.5). ∎

> **Theorem 10.2** Let $X$ be $n \times p$ with linearly independent columns. There is exactly one $\boldsymbol{\beta}$ minimizing $\lvert\boldsymbol{y} - X\boldsymbol{\beta}\rvert^2$, namely the solution of the **normal equations** ${}^tXX\boldsymbol{\beta} = {}^tX\boldsymbol{y}$:
> $$\hat{\boldsymbol{\beta}} = ({}^tXX)^{-1}\,{}^tX\boldsymbol{y}$$

**Proof** Put $\boldsymbol{r} = \boldsymbol{y} - X\hat{\boldsymbol{\beta}}$. Then ${}^tX\boldsymbol{r} = {}^tX\boldsymbol{y} - {}^tXX\hat{\boldsymbol{\beta}} = \boldsymbol{0}$, which says $\boldsymbol{r}$ is orthogonal to every column of $X$, that is $\boldsymbol{r} \in (\mathrm{Im}\,X)^\perp$. For any $\boldsymbol{\beta}$,

$$\boldsymbol{y} - X\boldsymbol{\beta} = \boldsymbol{r} + X(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})$$

and the second term lies in $\mathrm{Im}\,X$, so by Pythagoras

$$\lvert\boldsymbol{y} - X\boldsymbol{\beta}\rvert^2 = \lvert\boldsymbol{r}\rvert^2 + \lvert X(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})\rvert^2 \ge \lvert\boldsymbol{r}\rvert^2$$

Equality holds only when $X(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta}) = \boldsymbol{0}$, which by independence of the columns means $\boldsymbol{\beta} = \hat{\boldsymbol{\beta}}$. ∎

$X\hat{\boldsymbol{\beta}}$ is the orthogonal projection of $\boldsymbol{y}$ onto $\mathrm{Im}\,X$; this is exactly Theorem 9.3 (2). The projection matrix is $H = X({}^tXX)^{-1}\,{}^tX$.

### Example 10-1

Fit a line to the data $(1, 2)$, $(2, 3)$, $(3, 5)$, $(4, 6)$.

**Solution**

$${}^tXX = \begin{pmatrix} 4 & 10 \\ 10 & 30 \end{pmatrix}, \qquad {}^tX\boldsymbol{y} = \begin{pmatrix} 16 \\ 47 \end{pmatrix}, \qquad \hat{\boldsymbol{\beta}} = \frac{1}{20}\begin{pmatrix} 30 & -10 \\ -10 & 4 \end{pmatrix}\begin{pmatrix} 16 \\ 47 \end{pmatrix} = \begin{pmatrix} 0.5 \\ 1.4 \end{pmatrix}$$

The line is $y = 0.5 + 1.4x$. The fitted values are $1.9, 3.3, 4.7, 6.1$, and the residuals are

$$\boldsymbol{r} = (0.1, -0.3, 0.3, -0.1), \qquad {}^tX\boldsymbol{r} = \begin{pmatrix} 0.1 - 0.3 + 0.3 - 0.1 \\ 0.1 - 0.6 + 0.9 - 0.4 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}$$

so they are indeed orthogonal to the columns of $X$.

![Least squares. The line with the smallest sum of squared residuals (red dotted lines)](images/en/least-squares.svg)

### Multicollinearity

Standardize two explanatory variables $x$, $z$ to mean 0 and variance 1, and let $\rho$ be their correlation coefficient. Then (without the intercept)

$${}^tXX = n\begin{pmatrix} 1 & \rho \\ \rho & 1 \end{pmatrix}, \qquad ({}^tXX)^{-1} = \frac{1}{n(1 - \rho^2)}\begin{pmatrix} 1 & -\rho \\ -\rho & 1 \end{pmatrix}$$

From $V[\hat{\boldsymbol{\beta}}] = \sigma^2({}^tXX)^{-1}$ in Chapter 8 of the statistics book, $V[\hat{\beta}_x] = \frac{\sigma^2}{n} \cdot \frac{1}{1 - \rho^2}$. This factor $\frac{1}{1 - \rho^2}$ is the **VIF**. As $\lvert\rho\rvert \to 1$, the smaller eigenvalue $1 \pm \rho$ of $\frac{1}{n}{}^tXX$ approaches 0, ${}^tXX$ comes close to being singular, and $\hat{\boldsymbol{\beta}}$ becomes unstable.

## Principal component analysis

Take data $\boldsymbol{y}_1, \dots, \boldsymbol{y}_n \in \mathbb{R}^p$ on $p$ variables, subtract the mean ($\sum_k\boldsymbol{y}_k = \boldsymbol{0}$), and let $Y$ be the $n \times p$ matrix with these as rows.

$$C = \frac{1}{n}\,{}^tYY, \qquad C_{ij} = \frac{1}{n}\sum_k y_{ki}\,y_{kj}$$

is the **variance–covariance matrix** (dividing by $n - 1$ instead only rescales the eigenvalues). $C$ is symmetric with eigenvalues at least 0 (Exercise 5 of Chapter 9). Let its eigenvalues be $\lambda_1 \ge \cdots \ge \lambda_p \ge 0$ with orthonormal eigenvectors $\boldsymbol{u}_1, \dots, \boldsymbol{u}_p$.

> **Theorem 10.3** The variance of the projections $\boldsymbol{w} \cdot \boldsymbol{y}_k$ onto a unit vector $\boldsymbol{w}$ is ${}^t\boldsymbol{w}C\boldsymbol{w}$.
> (1) It is maximized by $\boldsymbol{w} = \boldsymbol{u}_1$, with maximum $\lambda_1$
> (2) Among $\boldsymbol{w} \perp \boldsymbol{u}_1, \dots, \boldsymbol{u}_{j-1}$, the maximum is at $\boldsymbol{w} = \boldsymbol{u}_j$, with maximum $\lambda_j$
> (3) The total variance is $\frac{1}{n}\sum_k\lvert\boldsymbol{y}_k\rvert^2 = \mathrm{tr}\,C = \lambda_1 + \cdots + \lambda_p$

**Proof** The mean is 0, so the projections have mean 0 and variance

$$\frac{1}{n}\sum_k(\boldsymbol{w} \cdot \boldsymbol{y}_k)^2 = \frac{1}{n}\sum_k{}^t\boldsymbol{w}\,\boldsymbol{y}_k\,{}^t\boldsymbol{y}_k\,\boldsymbol{w} = {}^t\boldsymbol{w}\Big(\frac{1}{n}\sum_k\boldsymbol{y}_k\,{}^t\boldsymbol{y}_k\Big)\boldsymbol{w} = {}^t\boldsymbol{w}C\boldsymbol{w}$$

($\sum_k\boldsymbol{y}_k\,{}^t\boldsymbol{y}_k = {}^tYY$). (1) is Theorem 9.6 (2). (2) Writing $\boldsymbol{w} = \sum_i c_i\boldsymbol{u}_i$, the condition is $c_1 = \cdots = c_{j-1} = 0$, and $\sum c_i^2 = 1$, so

$${}^t\boldsymbol{w}C\boldsymbol{w} = \sum_{i \ge j}\lambda_ic_i^2 \le \lambda_j\sum_{i \ge j}c_i^2 = \lambda_j$$

(3) The first equality is just the sum of the diagonal entries of $C$, and the second is Theorem 8.2. ∎

$\boldsymbol{u}_j$ is the axis of the **$j$-th principal component**, and $\lambda_j / \mathrm{tr}\,C$ is its **proportion of variance explained**. By Pythagoras,

$$\sum_k\lvert\boldsymbol{y}_k - (\boldsymbol{w} \cdot \boldsymbol{y}_k)\boldsymbol{w}\rvert^2 = \sum_k\lvert\boldsymbol{y}_k\rvert^2 - \sum_k(\boldsymbol{w} \cdot \boldsymbol{y}_k)^2$$

so the line that maximizes the variance is also the line that minimizes the sum of squared distances from the points.

### Example 10-2

Find the principal components of the mean-centred data $(-4, -2)$, $(-2, 0)$, $(2, 2)$, $(4, 0)$.

**Solution**

$$C = \frac{1}{4}\begin{pmatrix} 16 + 4 + 4 + 16 & 8 + 0 + 4 + 0 \\ 8 + 0 + 4 + 0 & 4 + 0 + 4 + 0 \end{pmatrix} = \begin{pmatrix} 10 & 3 \\ 3 & 2 \end{pmatrix}$$

$\varphi_C = \lambda^2 - 12\lambda + 11 = (\lambda - 11)(\lambda - 1)$.

- $\lambda_1 = 11$: $-x + 3y = 0$ gives $\boldsymbol{u}_1 = \frac{1}{\sqrt{10}}(3, 1)$
- $\lambda_2 = 1$: $\boldsymbol{u}_2 = \frac{1}{\sqrt{10}}(1, -3)$

The proportion explained is $\frac{11}{12} \approx 0.92$. The first principal component scores $\boldsymbol{u}_1 \cdot \boldsymbol{y}_k$ are $\frac{1}{\sqrt{10}}(-14, -6, 8, 12)$, with variance $\frac{196 + 36 + 64 + 144}{4 \cdot 10} = 11 = \lambda_1$. One number per point captures 92% of the spread of the 2-dimensional data.

## The singular value decomposition

> **Theorem 10.4** Let $A$ be a real $m \times n$ matrix with $\mathrm{rank}\,A = r$. There are orthogonal matrices $U$ (order $m$), $V$ (order $n$) and $\sigma_1 \ge \cdots \ge \sigma_r > 0$ with
> $$A = U\Sigma\,{}^tV = \sum_{i=1}^{r}\sigma_i\,\boldsymbol{u}_i\,{}^t\boldsymbol{v}_i$$
> where $\Sigma$ is the $m \times n$ matrix with $(i, i)$ entry $\sigma_i$ ($i \le r$) and all other entries 0. The $\sigma_i$ are the **singular values**.

**Proof** ${}^tAA$ is a symmetric matrix of order $n$ with eigenvalues at least 0 (Exercise 5 of Chapter 9). Take orthonormal eigenvectors $\boldsymbol{v}_1, \dots, \boldsymbol{v}_n$ in decreasing order of eigenvalue. By Lemma 10.1, $\mathrm{rank}\,{}^tAA = \mathrm{rank}\,A = r$, so exactly $r$ eigenvalues are positive; write them $\sigma_1^2 \ge \cdots \ge \sigma_r^2 > 0$.

For $i > r$, $\lvert A\boldsymbol{v}_i\rvert^2 = {}^t\boldsymbol{v}_i\,{}^tAA\boldsymbol{v}_i = 0$, so $A\boldsymbol{v}_i = \boldsymbol{0}$. For $i \le r$ put $\boldsymbol{u}_i = \frac{1}{\sigma_i}A\boldsymbol{v}_i$. Then

$$\boldsymbol{u}_i \cdot \boldsymbol{u}_j = \frac{{}^t\boldsymbol{v}_i\,{}^tAA\boldsymbol{v}_j}{\sigma_i\sigma_j} = \frac{\sigma_j^2\,\delta_{ij}}{\sigma_i\sigma_j} = \delta_{ij}$$

so they are orthonormal. Extend them to an orthonormal basis $\boldsymbol{u}_1, \dots, \boldsymbol{u}_m$ of $\mathbb{R}^m$ (Theorem 9.2) and form $U$ and $V$ from the columns. Then $AV = (\sigma_1\boldsymbol{u}_1\ \cdots\ \sigma_r\boldsymbol{u}_r\ \boldsymbol{0}\ \cdots\ \boldsymbol{0}) = U\Sigma$. Multiply by ${}^tV$ on the right. ∎

It says "send the direction $\boldsymbol{v}_i$ to the direction $\boldsymbol{u}_i$, stretched by $\sigma_i$". Unlike diagonalization, it works for non-square matrices and for matrices that cannot be diagonalized. Keeping only the terms with large $\sigma_i$ approximates $A$ with few numbers (image compression, recommendation, noise removal). For mean-centred data $Y$, the $V$ of its singular value decomposition gives the principal axes, with $\lambda_i = \sigma_i^2 / n$.

### Example 10-3

Find the singular value decomposition of $A = \begin{pmatrix} 3 & 0 \\ 4 & 5 \end{pmatrix}$.

**Solution** ${}^tAA = \begin{pmatrix} 25 & 20 \\ 20 & 25 \end{pmatrix}$ has eigenvalues $45$, $5$ with eigenvectors $\boldsymbol{v}_1 = \frac{1}{\sqrt{2}}(1, 1)$, $\boldsymbol{v}_2 = \frac{1}{\sqrt{2}}(1, -1)$. $\sigma_1 = 3\sqrt{5}$, $\sigma_2 = \sqrt{5}$.

$$\boldsymbol{u}_1 = \frac{A\boldsymbol{v}_1}{\sigma_1} = \frac{(3, 9)}{\sqrt{2} \cdot 3\sqrt{5}} = \frac{1}{\sqrt{10}}(1, 3), \qquad \boldsymbol{u}_2 = \frac{A\boldsymbol{v}_2}{\sigma_2} = \frac{(3, -1)}{\sqrt{2} \cdot \sqrt{5}} = \frac{1}{\sqrt{10}}(3, -1)$$

$$A = \frac{1}{\sqrt{10}}\begin{pmatrix} 1 & 3 \\ 3 & -1 \end{pmatrix}\begin{pmatrix} 3\sqrt{5} & 0 \\ 0 & \sqrt{5} \end{pmatrix}\frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$$

## Exercises

1. Fit a line $y = \beta_0 + \beta_1x$ to the data $(0, 1)$, $(1, 1)$, $(2, 3)$, and check that the residuals are orthogonal to the columns of $X$.
2. (Proof) Show that $H = X({}^tXX)^{-1}\,{}^tX$ satisfies ${}^tH = H$, $H^2 = H$ and $\mathrm{tr}\,H = p$.
3. (Proof) Show that when a line with intercept is fitted, the residuals sum to 0 and the line passes through $(\bar{x}, \bar{y})$.
4. For the mean-centred data $(-4, -4)$, $(0, 2)$, $(2, 0)$, $(2, 2)$, find the variance–covariance matrix, the first principal axis and its proportion of variance explained.
5. (Proof) Show that $\max_{\lvert\boldsymbol{x}\rvert = 1}\lvert A\boldsymbol{x}\rvert = \sigma_1$.
6. Find the singular value decomposition of $A = \begin{pmatrix} 2 & 2 \\ 1 & 1 \end{pmatrix}$.

## Answers to the exercises

1. ${}^tXX = \begin{pmatrix} 3 & 3 \\ 3 & 5 \end{pmatrix}$, ${}^tX\boldsymbol{y} = (5, 7)$, $\hat{\boldsymbol{\beta}} = \frac{1}{6}\begin{pmatrix} 5 & -3 \\ -3 & 3 \end{pmatrix}\begin{pmatrix} 5 \\ 7 \end{pmatrix} = (\frac{2}{3}, 1)$. $y = \frac{2}{3} + x$. The residuals $\frac{1}{3}(1, -2, 1)$ sum to $0$, and their inner product with $x$ is $\frac{1}{3}(0 - 2 + 2) = 0$
2. $({}^tXX)^{-1}$ is symmetric (the inverse of a symmetric matrix), so ${}^tH = H$. $H^2 = X({}^tXX)^{-1}({}^tXX)({}^tXX)^{-1}\,{}^tX = H$. $\mathrm{tr}\,H = \mathrm{tr}\big(({}^tXX)^{-1}\,{}^tXX\big) = \mathrm{tr}\,E_p = p$ (Theorem 2.4). $n - p$ is the residual degrees of freedom of the statistics book
3. The first column of $X$ is $(1, \dots, 1)$, so the first component of ${}^tX\boldsymbol{r} = \boldsymbol{0}$ is $\sum r_k = 0$. Dividing $\sum(y_k - \hat{\beta}_0 - \hat{\beta}_1x_k) = 0$ by $n$ gives $\bar{y} = \hat{\beta}_0 + \hat{\beta}_1\bar{x}$
4. $C = \begin{pmatrix} 6 & 5 \\ 5 & 6 \end{pmatrix}$ with eigenvalues $11$, $1$. Axis $\frac{1}{\sqrt{2}}(1, 1)$, proportion $\frac{11}{12}$
5. $\lvert A\boldsymbol{x}\rvert^2 = {}^t\boldsymbol{x}\,{}^tAA\boldsymbol{x}$. The largest eigenvalue of ${}^tAA$ is $\sigma_1^2$, so by Theorem 9.6 (2) the maximum is $\sigma_1^2$ (at $\boldsymbol{x} = \boldsymbol{v}_1$)
6. ${}^tAA = \begin{pmatrix} 5 & 5 \\ 5 & 5 \end{pmatrix}$ with eigenvalues $10$, $0$. $\sigma_1 = \sqrt{10}$, $\boldsymbol{v}_1 = \frac{1}{\sqrt{2}}(1, 1)$, $\boldsymbol{u}_1 = \frac{A\boldsymbol{v}_1}{\sqrt{10}} = \frac{1}{\sqrt{5}}(2, 1)$. $A = \sqrt{10}\,\boldsymbol{u}_1\,{}^t\boldsymbol{v}_1$ (rank 1). Complete $U$ with $\boldsymbol{u}_2 = \frac{1}{\sqrt{5}}(1, -2)$ and $V$ with $\boldsymbol{v}_2 = \frac{1}{\sqrt{2}}(1, -1)$

## Where to go next

- **Jordan normal form**: the normal form of non-diagonalizable matrices of general order $n$ (generalizing Theorem 8.8)
- **The matrix exponential** $e^{At} = \sum\frac{(At)^k}{k!}$: solutions of systems of linear differential equations $\boldsymbol{x}' = A\boldsymbol{x}$
- **Infinite-dimensional inner product spaces**: the function space $L^2$ (the measure theory book). Fourier series are the infinite-dimensional version of expansion in an orthonormal basis (Proposition 9.1)
