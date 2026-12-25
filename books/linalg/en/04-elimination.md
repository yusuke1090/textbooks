# 4. Systems of linear equations and elimination

## Elementary row operations and elementary matrices

The following three operations, used when solving $A\boldsymbol{x} = \boldsymbol{b}$, are the **elementary row operations**. They act on the rows of the **augmented matrix** $(A \mid \boldsymbol{b})$, which lists the coefficients and the right-hand side.

1. Multiply row $i$ by $c$ ($c \ne 0$)
2. Swap rows $i$ and $j$
3. Add $c$ times row $j$ to row $i$ ($i \ne j$)

Each one is the same as **multiplying on the left** by the matrix obtained by doing that operation to the identity $E$ (an **elementary matrix**). With $E_{ij}$ the matrix whose $(i, j)$ entry is 1 and all others 0,

| Operation | Elementary matrix | Inverse |
| --- | --- | --- |
| 1. Multiply row $i$ by $c$ | $P_i(c)$: the $(i, i)$ entry of $E$ replaced by $c$ | $P_i(1/c)$ |
| 2. Swap rows $i$ and $j$ | $P_{ij}$: rows $i$ and $j$ of $E$ swapped | $P_{ij}$ |
| 3. Add $c$ times row $j$ to row $i$ | $P_{ij}(c) = E + cE_{ij}$ | $P_{ij}(-c)$ |

**Why multiplying on the left acts on rows** Read Proposition 2.1 by rows: row $i$ of $PA$ is $\sum_k p_{ik}\,(\text{row } k \text{ of } A)$. If $P = E + cE_{ij}$, only $p_{ii} = 1$ and $p_{ij} = c$ remain in row $i$, so

$$(\text{row } i \text{ of } PA) = (\text{row } i \text{ of } A) + c\,(\text{row } j \text{ of } A)$$

and the other rows do not change. The inverse column follows because the reverse operation (adding $-c$ times, and so on) undoes it. For example, with three rows, "② − 2 × ①" is

$$P_{21}(-2) = \begin{pmatrix} 1 & 0 & 0 \\ -2 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}$$

> **Proposition 4.1** Elementary row operations do not change the solutions of a system.

**Proof** An operation is multiplication on the left by an invertible matrix $P$. If $A\boldsymbol{x} = \boldsymbol{b}$ then $PA\boldsymbol{x} = P\boldsymbol{b}$; conversely, if $PA\boldsymbol{x} = P\boldsymbol{b}$, multiplying by $P^{-1}$ gives $A\boldsymbol{x} = \boldsymbol{b}$. ∎

## Echelon form and rank

**Definition** A matrix is in **echelon form** if the zero rows are at the bottom and the leftmost nonzero entry of each nonzero row (its **pivot**) lies further right in each lower row. If moreover every pivot is 1 and every other entry in a pivot column is 0, it is in **reduced row echelon form**.

> **Theorem 4.2** Every matrix can be brought to reduced row echelon form by finitely many elementary row operations.

**Proof** (procedure) Look at the leftmost column containing a nonzero entry. Swap a row with a nonzero entry in that column to the top (operation 2), divide by that entry to make it 1 (operation 1), and make the other entries of the column 0 by subtracting multiples of this row (operation 3). Repeating with the remaining rows gives an echelon form. Finally, working from the bottom pivot upwards, make the entries above each pivot 0. ∎

**Definition** The number of nonzero rows (pivots) in an echelon form is the **rank** of $A$, written $\mathrm{rank}\,A$. That it does not depend on how the operations were done is confirmed in Chapter 7 by showing $\mathrm{rank}\,A = \dim(\mathrm{Im}\,A)$.

### Example 4-1

Solve $\begin{cases} x + y + z = 6 \\ 2x + 3y + z = 11 \\ x - y + 2z = 5 \end{cases}$ by elimination.

**Solution**

$$\left(\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 2 & 3 & 1 & 11 \\ 1 & -1 & 2 & 5 \end{array}\right) \xrightarrow[\text{③} - \text{①}]{\text{②} - 2 \times \text{①}} \left(\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 0 & 1 & -1 & -1 \\ 0 & -2 & 1 & -1 \end{array}\right) \xrightarrow{\text{③} + 2 \times \text{②}} \left(\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 0 & 1 & -1 & -1 \\ 0 & 0 & -1 & -3 \end{array}\right)$$

From the bottom, $z = 3$, $y = -1 + z = 2$, $x = 6 - y - z = 1$. Continuing to reduced row echelon form, the answer appears in the right-hand column.

$$\left(\begin{array}{ccc|c} 1 & 0 & 0 & 1 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 3 \end{array}\right)$$

## When there is a solution

> **Theorem 4.3** For $A\boldsymbol{x} = \boldsymbol{b}$ in $n$ unknowns, let $r = \mathrm{rank}\,A$.
> (1) There is a solution $\iff$ $\mathrm{rank}\,A = \mathrm{rank}(A \mid \boldsymbol{b})$
> (2) If there is a solution, the solutions are described by $n - r$ free variables (parameters); if $r = n$ the solution is unique

**Proof** By Proposition 4.1 we may replace $(A \mid \boldsymbol{b})$ by its reduced row echelon form $(A' \mid \boldsymbol{b}')$.
(1) $\mathrm{rank}(A \mid \boldsymbol{b}) > \mathrm{rank}\,A$ exactly when there is a row $(0\ \cdots\ 0 \mid c)$ with $c \ne 0$. This row says $0 = c$, so there is no solution. Otherwise there are $r$ nonzero rows, each expressing one pivot variable in terms of the variables of the non-pivot columns.
(2) Choosing the non-pivot variables ($n - r$ of them) freely determines the pivot variables ($r$ of them) uniquely. ∎

### Example 4-2

Solve $\begin{cases} x + 2y - z = 3 \\ 2x + 4y + z = 9 \\ x + 2y + 2z = 6 \end{cases}$.

**Solution**

$$\left(\begin{array}{ccc|c} 1 & 2 & -1 & 3 \\ 2 & 4 & 1 & 9 \\ 1 & 2 & 2 & 6 \end{array}\right) \to \left(\begin{array}{ccc|c} 1 & 2 & -1 & 3 \\ 0 & 0 & 3 & 3 \\ 0 & 0 & 3 & 3 \end{array}\right) \to \left(\begin{array}{ccc|c} 1 & 2 & 0 & 4 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0 \end{array}\right)$$

$r = 2$, and the non-pivot column is $y$. Putting $y = t$ gives $z = 1$, $x = 4 - 2t$.

$$\begin{pmatrix} x \\ y \\ z \end{pmatrix} = \begin{pmatrix} 4 \\ 0 \\ 1 \end{pmatrix} + t\begin{pmatrix} -2 \\ 1 \\ 0 \end{pmatrix} \qquad (t \in \mathbb{R})$$

### Example 4-3

What happens if the third right-hand side of Example 4-2 is changed to 7?

**Solution** The last row becomes $(0\ 0\ 0 \mid 1)$, so $\mathrm{rank}\,A = 2 < 3 = \mathrm{rank}(A \mid \boldsymbol{b})$. No solution.

## Homogeneous systems

$A\boldsymbol{x} = \boldsymbol{0}$, with right-hand side $\boldsymbol{0}$, is a **homogeneous system**. $\boldsymbol{x} = \boldsymbol{0}$ is always a solution (the **trivial solution**), and sums and scalar multiples of solutions are again solutions ($A(\boldsymbol{x} + \boldsymbol{y}) = \boldsymbol{0}$, $A(k\boldsymbol{x}) = \boldsymbol{0}$).

> **Corollary 4.4** (1) $A\boldsymbol{x} = \boldsymbol{0}$ has a nontrivial solution $\iff$ $\mathrm{rank}\,A < n$
> (2) If the number of equations $m$ is less than the number of unknowns $n$, there is a nontrivial solution

**Proof** (1) This is Theorem 4.3 (2) with at least one free variable. (2) Each row has at most one pivot, so $\mathrm{rank}\,A \le m < n$. ∎

(2) is the key to proving in Chapter 6 that "the dimension does not depend on the choice of basis".

## Invertible matrices and computing inverses

> **Theorem 4.5** For a square matrix $A$ of order $n$, the following are equivalent.
> (a) $A$ is invertible　(b) $\mathrm{rank}\,A = n$　(c) $A\boldsymbol{x} = \boldsymbol{0}$ has only the solution $\boldsymbol{0}$　(d) $A$ is a product of elementary matrices
> Moreover, reducing $(A \mid E)$ to reduced row echelon form gives $(E \mid A^{-1})$.

**Proof** (b)⇔(c) is Corollary 4.4.
(b)⇒(d): If $\mathrm{rank}\,A = n$, the reduced row echelon form of the square matrix is $E$. If the elementary matrices used are $P_1, \dots, P_k$, then $P_k \cdots P_1 A = E$. Elementary matrices are invertible, so $A = P_1^{-1} \cdots P_k^{-1}$, and each $P_i^{-1}$ is again elementary.
(d)⇒(a): A product of invertible matrices is invertible (Proposition 3.3).
(a)⇒(c): If $A\boldsymbol{x} = \boldsymbol{0}$ then $\boldsymbol{x} = A^{-1}\boldsymbol{0} = \boldsymbol{0}$.
Finally, with $P = P_k \cdots P_1$ we have $PA = E$, so $P = A^{-1}$. Doing the same operations to $E$ gives $PE = A^{-1}$.

$$P\,(A \mid E) = (PA \mid PE) = (E \mid A^{-1}) \qquad \blacksquare$$

> **Corollary 4.6** For square matrices, $XA = E$ implies $AX = E$ (it is enough to check one side).

**Proof** If $A\boldsymbol{x} = \boldsymbol{0}$ then $\boldsymbol{x} = XA\boldsymbol{x} = \boldsymbol{0}$, so (c) holds and $A$ is invertible. Then $X = XAA^{-1} = A^{-1}$. ∎

### Example 4-4

Find the inverse of $A = \begin{pmatrix} 1 & 2 & 1 \\ 2 & 5 & 2 \\ 1 & 2 & 2 \end{pmatrix}$.

**Solution**

$$\left(\begin{array}{ccc|ccc} 1 & 2 & 1 & 1 & 0 & 0 \\ 2 & 5 & 2 & 0 & 1 & 0 \\ 1 & 2 & 2 & 0 & 0 & 1 \end{array}\right) \xrightarrow[\text{③} - \text{①}]{\text{②} - 2 \times \text{①}} \left(\begin{array}{ccc|ccc} 1 & 2 & 1 & 1 & 0 & 0 \\ 0 & 1 & 0 & -2 & 1 & 0 \\ 0 & 0 & 1 & -1 & 0 & 1 \end{array}\right) \xrightarrow{\text{①} - 2 \times \text{②} - \text{③}} \left(\begin{array}{ccc|ccc} 1 & 0 & 0 & 6 & -2 & -1 \\ 0 & 1 & 0 & -2 & 1 & 0 \\ 0 & 0 & 1 & -1 & 0 & 1 \end{array}\right)$$

$$A^{-1} = \begin{pmatrix} 6 & -2 & -1 \\ -2 & 1 & 0 \\ -1 & 0 & 1 \end{pmatrix}$$

By Corollary 4.6 it is enough to check $A^{-1}A = E$: for example, the first row with the first column of $A$ gives $6 - 4 - 1 = 1$.

## Exercises

1. Solve by elimination: $\begin{cases} x + 2y = 5 \\ 3x - y = 1 \end{cases}$
2. Find the rank of $\begin{pmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 1 & 1 & 1 \end{pmatrix}$.
3. Find the values of $a$ for which $\begin{cases} x + y = 1 \\ 2x + 2y = a \end{cases}$ has a solution, and the solutions.
4. (Proof) Show that $P_{ij}(c)P_{ij}(-c) = E$ ($i \ne j$).
5. (Proof) Show that an upper triangular matrix with no zero on the diagonal is invertible.
6. (Proof) Let $A$ be $m \times n$ and $B$ be $n \times m$ with $m > n$. Show that $AB$ is not invertible.

## Answers to the exercises

1. $\left(\begin{array}{cc|c} 1 & 2 & 5 \\ 3 & -1 & 1 \end{array}\right) \to \left(\begin{array}{cc|c} 1 & 2 & 5 \\ 0 & -7 & -14 \end{array}\right)$, so $y = 2$, $x = 1$
2. ② − 2 × ① is a zero row and ③ − ① is $(0, -1, -2)$. The rank is 2
3. ② − 2 × ① gives $(0\ 0 \mid a - 2)$. There is a solution only when $a = 2$, namely $x = 1 - t$, $y = t$
4. $E_{ij}E_{ij} = O$ (since $i \ne j$, row $j$ of $E_{ij}$ is zero). So $(E + cE_{ij})(E - cE_{ij}) = E - c^2E_{ij}E_{ij} = E$
5. The diagonal entries $d_i \ne 0$ are already pivots, so the matrix is in echelon form. It has $n$ nonzero rows, so $\mathrm{rank} = n$, and it is invertible by Theorem 4.5
6. $B\boldsymbol{x} = \boldsymbol{0}$ has $n$ equations in $m$ unknowns ($n < m$), so by Corollary 4.4 it has a solution $\boldsymbol{x} \ne \boldsymbol{0}$. Then $AB\boldsymbol{x} = \boldsymbol{0}$, and $AB$ is not invertible by Theorem 4.5 (c)
