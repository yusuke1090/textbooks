# 7. Linear maps

## Linear maps

**Definition** A map $f$ from a vector space $V$ over $K$ to $W$ with

$$f(\boldsymbol{u} + \boldsymbol{v}) = f(\boldsymbol{u}) + f(\boldsymbol{v}), \qquad f(k\boldsymbol{v}) = k\,f(\boldsymbol{v})$$

is a **linear map** (a **linear transformation** if $V = W$). Since $f(\boldsymbol{0}) = f(0\boldsymbol{0}) = 0f(\boldsymbol{0}) = \boldsymbol{0}$ (Proposition 6.1), a linear map always sends $\boldsymbol{0}$ to $\boldsymbol{0}$.

Examples: $\boldsymbol{x} \mapsto A\boldsymbol{x}$ (distributivity, Theorem 2.2), differentiation of polynomials $D: P_n \to P_{n-1}$, transposition $M_{m,n} \to M_{n,m}$.

## Representation matrices

> **Theorem 7.1** Fix a basis $\boldsymbol{v}_1, \dots, \boldsymbol{v}_n$ of $V$ and a basis $\boldsymbol{w}_1, \dots, \boldsymbol{w}_m$ of $W$. For a linear map $f: V \to W$, define $A = (a_{ij})$ by
> $$f(\boldsymbol{v}_j) = \sum_{i=1}^{m} a_{ij}\boldsymbol{w}_i \qquad (j = 1, \dots, n)$$
> Then, if $\boldsymbol{x}$ has coordinates $\boldsymbol{c}$, $f(\boldsymbol{x})$ has coordinates $A\boldsymbol{c}$.

**Proof** If $\boldsymbol{x} = \sum_j c_j\boldsymbol{v}_j$, linearity gives

$$f(\boldsymbol{x}) = \sum_j c_j f(\boldsymbol{v}_j) = \sum_j c_j\sum_i a_{ij}\boldsymbol{w}_i = \sum_i\Big(\sum_j a_{ij}c_j\Big)\boldsymbol{w}_i = \sum_i (A\boldsymbol{c})_i\,\boldsymbol{w}_i \qquad \blacksquare$$

$A$ is the **representation matrix** of $f$ with respect to these bases. **Column $j$ is the coordinate vector of $f(\boldsymbol{v}_j)$** (the general form of Theorem 3.5). A linear map from $K^n$ to $K^m$ can be written $f(\boldsymbol{x}) = A\boldsymbol{x}$ with $A = (f(\boldsymbol{e}_1)\ \cdots\ f(\boldsymbol{e}_n))$ in the standard bases.

If $f$ has representation matrix $A$ and $g$ has $B$, then $g \circ f$ has $BA$ (the coordinates become $A\boldsymbol{c}$ and then $B(A\boldsymbol{c}) = (BA)\boldsymbol{c}$).

### Example 7-1

Find the representation matrix of $f(x, y, z) = (x + 2y,\ y - z)$ in the standard bases.

**Solution** Put $f(\boldsymbol{e}_1) = (1, 0)$, $f(\boldsymbol{e}_2) = (2, 1)$, $f(\boldsymbol{e}_3) = (0, -1)$ as columns: $A = \begin{pmatrix} 1 & 2 & 0 \\ 0 & 1 & -1 \end{pmatrix}$.

### Example 7-2

Find the representation matrix of differentiation $D: P_2 \to P_2$ in the basis $1, x, x^2$.

**Solution** Put the coordinates $(0, 0, 0)$, $(1, 0, 0)$, $(0, 2, 0)$ of $D(1) = 0$, $D(x) = 1$, $D(x^2) = 2x$ as columns:

$$\begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 2 \\ 0 & 0 & 0 \end{pmatrix}$$

Applied to $3 + 4x + 5x^2$ (coordinates $(3, 4, 5)$) it gives $(4, 10, 0)$, that is $4 + 10x$, which agrees with the derivative.

## Kernel and image

**Definition** $\mathrm{Ker}\,f = \{\boldsymbol{x} \in V \mid f(\boldsymbol{x}) = \boldsymbol{0}\}$ (the **kernel**), $\mathrm{Im}\,f = \{f(\boldsymbol{x}) \mid \boldsymbol{x} \in V\}$ (the **image**).

> **Proposition 7.2** (1) $\mathrm{Ker}\,f$ is a subspace of $V$ and $\mathrm{Im}\,f$ is a subspace of $W$　(2) $f$ is injective $\iff$ $\mathrm{Ker}\,f = \{\boldsymbol{0}\}$

**Proof** (1) If $f(\boldsymbol{u}) = f(\boldsymbol{v}) = \boldsymbol{0}$ then $f(\boldsymbol{u} + \boldsymbol{v}) = \boldsymbol{0}$ and $f(k\boldsymbol{u}) = \boldsymbol{0}$. For the image, $f(\boldsymbol{u}) + f(\boldsymbol{v}) = f(\boldsymbol{u} + \boldsymbol{v})$ and $kf(\boldsymbol{u}) = f(k\boldsymbol{u})$.
(2) ⇐: if $f(\boldsymbol{u}) = f(\boldsymbol{v})$ then $f(\boldsymbol{u} - \boldsymbol{v}) = \boldsymbol{0}$, so $\boldsymbol{u} - \boldsymbol{v} \in \mathrm{Ker}\,f = \{\boldsymbol{0}\}$. ⇒: if $f(\boldsymbol{x}) = \boldsymbol{0} = f(\boldsymbol{0})$, injectivity gives $\boldsymbol{x} = \boldsymbol{0}$. ∎

For $f(\boldsymbol{x}) = A\boldsymbol{x}$, $\mathrm{Ker}\,A$ is the solution set of $A\boldsymbol{x} = \boldsymbol{0}$ and $\mathrm{Im}\,A$ is **the subspace spanned by the columns** (Proposition 2.1).

> **Theorem 7.3** $\dim(\mathrm{Im}\,A) = \mathrm{rank}\,A$. In particular, the rank does not depend on how the row operations are done.

**Proof** Bring $A$ to reduced row echelon form $R = PA$ ($P$ invertible). Since $A\boldsymbol{x} = \boldsymbol{0} \iff R\boldsymbol{x} = \boldsymbol{0}$, **the linear relations among the columns of $A$ ($\sum x_j\boldsymbol{a}_j = \boldsymbol{0}$) are the same as those among the columns of $R$**. The pivot columns of $R$ are part of the standard basis and are independent, and the other columns are linear combinations of them. The same holds for the columns of $A$, so the pivot columns of $A$ form a basis of $\mathrm{Im}\,A$. Their number is the rank. $\dim(\mathrm{Im}\,A)$ depends on $A$ alone, so the rank does not depend on the operations. ∎

## The rank–nullity theorem

> **Theorem 7.4** (rank–nullity) If $V$ is finite-dimensional, $\dim(\mathrm{Ker}\,f) + \dim(\mathrm{Im}\,f) = \dim V$.

**Proof** Extend a basis $\boldsymbol{u}_1, \dots, \boldsymbol{u}_k$ of $\mathrm{Ker}\,f$ to a basis $\boldsymbol{u}_1, \dots, \boldsymbol{u}_k, \boldsymbol{v}_1, \dots, \boldsymbol{v}_r$ of $V$ (Theorem 6.6). It suffices to show that $f(\boldsymbol{v}_1), \dots, f(\boldsymbol{v}_r)$ is a basis of $\mathrm{Im}\,f$, because then $k + r = \dim V$.
Spanning: if $\boldsymbol{x} = \sum a_i\boldsymbol{u}_i + \sum b_j\boldsymbol{v}_j$, then since $f(\boldsymbol{u}_i) = \boldsymbol{0}$, $f(\boldsymbol{x}) = \sum b_jf(\boldsymbol{v}_j)$.
Independence: if $\sum b_jf(\boldsymbol{v}_j) = \boldsymbol{0}$ then $f(\sum b_j\boldsymbol{v}_j) = \boldsymbol{0}$, so $\sum b_j\boldsymbol{v}_j \in \mathrm{Ker}\,f$, that is $\sum b_j\boldsymbol{v}_j = \sum a_i\boldsymbol{u}_i$. Independence of the basis of $V$ gives $b_j = 0$. ∎

For a matrix $A$ with $n$ columns, $\dim(\mathrm{Ker}\,A) = n - \mathrm{rank}\,A$. This is the "$n - r$ free variables" of Theorem 4.3.

> **Corollary 7.5** If $\dim V = \dim W = n$, then for $f: V \to W$: injective $\iff$ surjective $\iff$ bijective.

**Proof** Injective $\iff \dim\mathrm{Ker} = 0 \iff \dim\mathrm{Im} = n \iff \mathrm{Im} = W$ (Theorem 6.6 (3)) $\iff$ surjective. ∎

A bijective linear map is an **isomorphism**; if one exists we write $V \cong W$ (**isomorphic**). Once a basis is fixed, taking coordinates $V \to K^n$ is an isomorphism (Proposition 6.3). So **finite-dimensional vector spaces of the same dimension have the same structure**, and computations can be done with matrices on $K^n$.

> **Corollary 7.6** $\mathrm{rank}\,{}^tA = \mathrm{rank}\,A$ (the subspace spanned by the rows and the one spanned by the columns have the same dimension).

**Proof** A row operation only takes linear combinations of rows, multiplying by an invertible $P$, so the subspace spanned by the rows does not change ($P^{-1}$ undoes it). The nonzero rows of an echelon form are independent, as the positions of the pivots show. So the subspace spanned by the rows has dimension $\mathrm{rank}\,A$. On the other hand it is the subspace spanned by the columns of ${}^tA$, whose dimension is $\mathrm{rank}\,{}^tA$ by Theorem 7.3. ∎

### Example 7-3

Find bases and dimensions of Ker and Im of $A = \begin{pmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 1 & 1 & 1 \end{pmatrix}$.

**Solution** The reduced row echelon form is

$$\begin{pmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 1 & 1 & 1 \end{pmatrix} \to \begin{pmatrix} 1 & 2 & 3 \\ 0 & 1 & 2 \\ 0 & 0 & 0 \end{pmatrix} \to \begin{pmatrix} 1 & 0 & -1 \\ 0 & 1 & 2 \\ 0 & 0 & 0 \end{pmatrix}$$

- Ker: $x - z = 0$, $y + 2z = 0$. With $z = t$, $(t, -2t, t)$. Basis $(1, -2, 1)$, dimension 1
- Im: the pivots are in columns 1 and 2. By Theorem 7.3, columns 1 and 2 of $A$, $(1, 2, 1)$ and $(2, 4, 1)$, form a basis; dimension 2

$1 + 2 = 3$, as rank–nullity says. The relation column 3 $= -1 \cdot$ column 1 $+ 2 \cdot$ column 2 in $R$ also holds in $A$: $(3, 6, 1) = -(1, 2, 1) + 2(2, 4, 1)$.

## Change of basis

The matrix $P$ whose columns are a new basis $\boldsymbol{p}_1, \dots, \boldsymbol{p}_n$ of $K^n$ (invertible by Theorem 4.5) is the **change-of-basis matrix**.

> **Theorem 7.7** A linear transformation $f$ with representation matrix $A$ in the standard basis is represented by $B = P^{-1}AP$ in the new basis.

**Proof** The vector with new coordinates $\boldsymbol{c}$ is $\boldsymbol{x} = P\boldsymbol{c}$ (Proposition 2.1). The new coordinates $\boldsymbol{c}'$ of $f(\boldsymbol{x}) = AP\boldsymbol{c}$ solve $P\boldsymbol{c}' = AP\boldsymbol{c}$, so

$$\boldsymbol{c}' = P^{-1}AP\,\boldsymbol{c} \qquad \blacksquare$$

If $B = P^{-1}AP$ for some invertible $P$, then $A$ and $B$ are **similar**. They are the same linear transformation seen in different bases, so quantities that do not depend on the basis agree.

$$\det(P^{-1}AP) = \det P^{-1}\det A\det P = \det A, \qquad \mathrm{tr}(P^{-1}AP) = \mathrm{tr}(APP^{-1}) = \mathrm{tr}\,A$$

(Theorem 5.4 (6)(7), Theorem 2.4). The rank also agrees ($\mathrm{Im}(P^{-1}AP) = P^{-1}\,\mathrm{Im}(A)$, and the isomorphism $P^{-1}$ preserves dimension).

### Example 7-4

For $A = \begin{pmatrix} 4 & 1 \\ 2 & 3 \end{pmatrix}$, $\boldsymbol{p}_1 = (1, 1)$, $\boldsymbol{p}_2 = (1, -2)$, find $P^{-1}AP$.

**Solution** $P = \begin{pmatrix} 1 & 1 \\ 1 & -2 \end{pmatrix}$, $P^{-1} = \frac{1}{3}\begin{pmatrix} 2 & 1 \\ 1 & -1 \end{pmatrix}$.

$$AP = \begin{pmatrix} 5 & 2 \\ 5 & -4 \end{pmatrix} = \big(5\boldsymbol{p}_1\ \ 2\boldsymbol{p}_2\big), \qquad P^{-1}AP = \begin{pmatrix} 5 & 0 \\ 0 & 2 \end{pmatrix}$$

Since $A\boldsymbol{p}_1 = 5\boldsymbol{p}_1$ and $A\boldsymbol{p}_2 = 2\boldsymbol{p}_2$, in this basis it becomes the diagonal matrix "5 times along $\boldsymbol{p}_1$, 2 times along $\boldsymbol{p}_2$". How to find such a basis is Chapter 8. $\det = 10$ and $\mathrm{tr} = 7$ are the same as for $A$.

## Exercises

1. Is $f(x, y) = (x + 1, y)$ a linear map?
2. Find Ker and Im of $f(x, y) = (x + y,\ 2x + 2y)$.
3. A $5 \times 7$ matrix $A$ has rank 4. What is the dimension of the solution space of $A\boldsymbol{x} = \boldsymbol{0}$?
4. (Proof) Show that $\mathrm{rank}(AB) \le \min(\mathrm{rank}\,A, \mathrm{rank}\,B)$.
5. (Proof) Show that for a linear map $f: V \to W$, injective implies $\dim V \le \dim W$, and surjective implies $\dim V \ge \dim W$.
6. (Proof) Show that if $f: V \to V$ satisfies $f \circ f = f$, then $V = \mathrm{Ker}\,f + \mathrm{Im}\,f$ and $\mathrm{Ker}\,f \cap \mathrm{Im}\,f = \{\boldsymbol{0}\}$.

## Answers to the exercises

1. $f(0, 0) = (1, 0) \ne \boldsymbol{0}$, so it is not linear
2. Representation matrix $\begin{pmatrix} 1 & 1 \\ 2 & 2 \end{pmatrix}$, rank 1. Ker $= \{t(1, -1)\}$, Im $= \{s(1, 2)\}$, both of dimension 1
3. By rank–nullity, $7 - 4 = 3$
4. $\mathrm{Im}(AB) = \{A(B\boldsymbol{x})\} \subset \mathrm{Im}\,A$, so $\mathrm{rank}(AB) \le \mathrm{rank}\,A$. Also $\mathrm{Im}(AB)$ is the image of $\mathrm{Im}\,B$ under $A$; it is spanned by the images of a basis of $\mathrm{Im}\,B$, so its dimension is at most $\dim\mathrm{Im}\,B$
5. By rank–nullity, $\dim V = \dim\mathrm{Ker}\,f + \dim\mathrm{Im}\,f$. If injective, $\dim V = \dim\mathrm{Im}\,f \le \dim W$. If surjective, $\dim V \ge \dim\mathrm{Im}\,f = \dim W$
6. $\boldsymbol{x} = (\boldsymbol{x} - f(\boldsymbol{x})) + f(\boldsymbol{x})$, and $f(\boldsymbol{x} - f(\boldsymbol{x})) = f(\boldsymbol{x}) - f(f(\boldsymbol{x})) = \boldsymbol{0}$, so the first part is in Ker and the second in Im. If $\boldsymbol{y} \in \mathrm{Ker} \cap \mathrm{Im}$, then $\boldsymbol{y} = f(\boldsymbol{z})$ and $\boldsymbol{0} = f(\boldsymbol{y}) = f(f(\boldsymbol{z})) = f(\boldsymbol{z}) = \boldsymbol{y}$
