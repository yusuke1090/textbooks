# 2. 行列とその計算

## 行列

数を長方形に並べたものを**行列**といいます。横の並びが**行**、縦の並びが**列**です。

$$A = \begin{pmatrix} a_{11} & \cdots & a_{1n} \\ \vdots & & \vdots \\ a_{m1} & \cdots & a_{mn} \end{pmatrix} = (a_{ij})$$

- 行が $m$ 個・列が $n$ 個なら **$m \times n$ 行列**。成分が実数のもの全体を $M_{m,n}(\mathbb{R})$、$n \times n$（**$n$ 次の正方行列**）の全体を $M_n(\mathbb{R})$ と書きます
- $a_{ij}$ を **$(i, j)$ 成分**といいます。$\mathbb{R}^n$ の数ベクトルは $n \times 1$ 行列です
- $A$ の第 $j$ 列を $\boldsymbol{a}_j \in \mathbb{R}^m$ とすると、$A = (\boldsymbol{a}_1\ \boldsymbol{a}_2\ \cdots\ \boldsymbol{a}_n)$ と書けます（**列ベクトル表示**）

和とスカラー倍は、同じ形の行列どうしで成分ごとに決めます: $(a_{ij}) + (b_{ij}) = (a_{ij} + b_{ij})$、$k(a_{ij}) = (ka_{ij})$。

### 例題 2-1

$A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$、$B = \begin{pmatrix} 2 & 0 \\ 1 & 3 \end{pmatrix}$ のとき、$A + B$ と $2A - B$ を求めよ。

**解答** $A + B = \begin{pmatrix} 3 & 2 \\ 4 & 7 \end{pmatrix}$、$2A - B = \begin{pmatrix} 0 & 4 \\ 5 & 5 \end{pmatrix}$。

## 積の定義はどこから来るか

1次式の代入を考えます。$\boldsymbol{y} = B\boldsymbol{x}$、$\boldsymbol{z} = A\boldsymbol{y}$ を成分で書くと

$$\begin{cases} y_1 = p x_1 + q x_2 \\ y_2 = r x_1 + s x_2 \end{cases} \qquad \begin{cases} z_1 = a y_1 + b y_2 \\ z_2 = c y_1 + d y_2 \end{cases}$$

$\boldsymbol{y}$ を代入すると

$$z_1 = a(px_1 + qx_2) + b(rx_1 + sx_2) = (ap + br)\,x_1 + (aq + bs)\,x_2$$

$z_2$ も同じです。「代入した結果の係数」を $AB$ と決めれば、$\boldsymbol{z} = A(B\boldsymbol{x}) = (AB)\boldsymbol{x}$ になります。

$$\begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} p & q \\ r & s \end{pmatrix} = \begin{pmatrix} ap + br & aq + bs \\ cp + dr & cq + ds \end{pmatrix}$$

**定義**（積）$A = (a_{ik})$ が $l \times m$、$B = (b_{kj})$ が $m \times n$ のとき、$AB$ は $l \times n$ 行列で

$$(AB)_{ij} = \sum_{k=1}^{m} a_{ik}\,b_{kj} = (A \text{ の第 } i \text{ 行}) \cdot (B \text{ の第 } j \text{ 列})$$

$A$ の列の数と $B$ の行の数が同じときだけ決まります: $(l \times \underline{m})(\underline{m} \times n) = (l \times n)$。

> **命題 2.1**（列の見方）$A = (\boldsymbol{a}_1\ \cdots\ \boldsymbol{a}_n)$、$\boldsymbol{x} = (x_1, \dots, x_n)$ なら
> $$A\boldsymbol{x} = x_1\boldsymbol{a}_1 + x_2\boldsymbol{a}_2 + \cdots + x_n\boldsymbol{a}_n$$
> また $AB = (A\boldsymbol{b}_1\ \cdots\ A\boldsymbol{b}_n)$（$\boldsymbol{b}_j$ は $B$ の第 $j$ 列）。

**証明** $A\boldsymbol{x}$ の第 $i$ 成分は $\sum_j a_{ij}x_j$ で、これは右辺の第 $i$ 成分 $\sum_j x_j(\boldsymbol{a}_j)_i$ と同じ。$AB$ の第 $j$ 列の第 $i$ 成分は $\sum_k a_{ik}b_{kj} = (A\boldsymbol{b}_j)_i$。∎

「$A\boldsymbol{x}$ は $A$ の列の1次結合」という見方は、4章（連立方程式）、6章（1次独立）、7章（像）でずっと使います。連立方程式は $A\boldsymbol{x} = \boldsymbol{b}$ と書けます。

$$\begin{cases} 2x + y = 5 \\ x + 3y = 10 \end{cases} \iff \begin{pmatrix} 2 & 1 \\ 1 & 3 \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 5 \\ 10 \end{pmatrix}$$

### 例題 2-2

例題 2-1 の $A$、$B$ について、$AB$ と $BA$ を求めよ。

**解答**

$$AB = \begin{pmatrix} 2 + 2 & 0 + 6 \\ 6 + 4 & 0 + 12 \end{pmatrix} = \begin{pmatrix} 4 & 6 \\ 10 & 12 \end{pmatrix}, \qquad BA = \begin{pmatrix} 2 + 0 & 4 + 0 \\ 1 + 9 & 2 + 12 \end{pmatrix} = \begin{pmatrix} 2 & 4 \\ 10 & 14 \end{pmatrix}$$

$AB \ne BA$。行列の積は一般に**交換できません**。

### 例題 2-3

$C = \begin{pmatrix} 1 & 0 & 2 \\ -1 & 3 & 1 \end{pmatrix}$、$D = \begin{pmatrix} 3 & 1 \\ 2 & 1 \\ 1 & 0 \end{pmatrix}$ のとき、$CD$ と $DC$ を求めよ。

**解答** $(2 \times 3)(3 \times 2) = 2 \times 2$、$(3 \times 2)(2 \times 3) = 3 \times 3$ です。

$$CD = \begin{pmatrix} 5 & 1 \\ 4 & 2 \end{pmatrix}, \qquad DC = \begin{pmatrix} 2 & 3 & 7 \\ 1 & 3 & 5 \\ 1 & 0 & 2 \end{pmatrix}$$

## 積の法則

> **定理 2.2** 形が合うとき
> (1) $(AB)C = A(BC)$（結合法則）　(2) $A(B + C) = AB + AC$、$(A + B)C = AC + BC$（分配法則）　(3) $(kA)B = A(kB) = k(AB)$

**証明** (1) 両辺の $(i, j)$ 成分を、和の順番を入れかえて比べます。

$$((AB)C)_{ij} = \sum_{l}\Big(\sum_{k} a_{ik}b_{kl}\Big)c_{lj} = \sum_{k}\sum_{l} a_{ik}b_{kl}c_{lj} = \sum_{k} a_{ik}\Big(\sum_{l} b_{kl}c_{lj}\Big) = (A(BC))_{ij}$$

(2) $\sum_k a_{ik}(b_{kj} + c_{kj}) = \sum_k a_{ik}b_{kj} + \sum_k a_{ik}c_{kj}$。(3) も同じ。∎

結合法則は「代入を2回する順番によらない」ということで、積の定義の出どころ（代入）から見れば当然です。だから $A^n = AA\cdots A$ も、かっこの付け方によらず決まります。

## 特別な行列

| 名前 | 中身 |
| --- | --- |
| 単位行列 $E$（$I$ とも書く） | $(i, j)$ 成分が $\delta_{ij}$（$i = j$ なら 1、ほかは 0。クロネッカーのデルタ）。$AE = EA = A$ |
| 零行列 $O$ | すべて 0。$A + O = A$、$AO = OA = O$ |
| 対角行列 $\mathrm{diag}(d_1, \dots, d_n)$ | 対角成分以外が 0。積は対角成分どうしの積 |
| 上三角行列 | 対角より下が 0 |
| 転置行列 ${}^tA$ | $({}^tA)_{ij} = a_{ji}$。行と列を入れかえる |
| 対称行列 | ${}^tA = A$ |

$AE = A$ は $\sum_k a_{ik}\delta_{kj} = a_{ij}$（$k = j$ の項だけが残る）から出ます。

### 零因子

$$\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}\begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix} = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}$$

$A \ne O$、$B \ne O$ でも $AB = O$ になることがあります。行列では「$AB = O$ なら $A = O$ か $B = O$」は成り立ちません（3章で、逆行列があればこれは起きないことを見ます）。

## 転置とトレース

> **定理 2.3** (1) ${}^t({}^tA) = A$、${}^t(A + B) = {}^tA + {}^tB$　(2) ${}^t(AB) = {}^tB\,{}^tA$（順番が逆）　(3) $\boldsymbol{a} \cdot \boldsymbol{b} = {}^t\boldsymbol{a}\,\boldsymbol{b}$、$(A\boldsymbol{x}) \cdot \boldsymbol{y} = \boldsymbol{x} \cdot ({}^tA\boldsymbol{y})$

**証明** (2) $(i, j)$ 成分を比べます。

$$({}^t(AB))_{ij} = (AB)_{ji} = \sum_k a_{jk}b_{ki} = \sum_k ({}^tB)_{ik}({}^tA)_{kj} = ({}^tB\,{}^tA)_{ij}$$

(3) ${}^t\boldsymbol{a}\,\boldsymbol{b}$ は $1 \times 1$ 行列 $\sum a_ib_i$。これと (2) から $(A\boldsymbol{x}) \cdot \boldsymbol{y} = {}^t(A\boldsymbol{x})\boldsymbol{y} = {}^t\boldsymbol{x}\,{}^tA\boldsymbol{y} = \boldsymbol{x} \cdot ({}^tA\boldsymbol{y})$。∎

(3) の後半は、9章（対称行列）と10章（最小二乗法）でいちばんよく使う式です。

**定義** 正方行列の対角成分の和を**トレース**といいます: $\mathrm{tr}\,A = a_{11} + \cdots + a_{nn}$。

> **定理 2.4** $A$ が $m \times n$、$B$ が $n \times m$ なら $\mathrm{tr}(AB) = \mathrm{tr}(BA)$。

**証明** $\mathrm{tr}(AB) = \sum_i\sum_k a_{ik}b_{ki} = \sum_k\sum_i b_{ki}a_{ik} = \mathrm{tr}(BA)$。∎

$AB \ne BA$ でも、トレースは同じです。7章では、これから「相似な行列のトレースは同じ」が出ます。

## 練習問題

1. $\begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}\begin{pmatrix} 1 & -1 \\ 2 & 4 \end{pmatrix}$ を計算せよ。
2. $A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ のとき、$A^n$ を求めよ（数学的帰納法で示す）。
3. （証明）どんな行列 $A$ でも、$A\,{}^tA$ と ${}^tA\,A$ は対称行列であることを示せ。
4. （証明）$AB - BA = E$ となる $n$ 次の正方行列 $A$、$B$ はないことを示せ。
5. （証明）$A$ が $m \times n$ のとき、すべての $\boldsymbol{x} \in \mathbb{R}^n$ で $A\boldsymbol{x} = \boldsymbol{0}$ なら $A = O$ であることを示せ。

## 練習問題の答え

1. $\begin{pmatrix} 4 & 2 \\ 6 & 12 \end{pmatrix}$
2. $A^n = \begin{pmatrix} 1 & 2n \\ 0 & 1 \end{pmatrix}$。$n = 1$ で正しく、$n$ で正しければ $A^{n+1} = A^nA = \begin{pmatrix} 1 & 2n \\ 0 & 1 \end{pmatrix}\begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 1 & 2n + 2 \\ 0 & 1 \end{pmatrix}$
3. 定理 2.3 から ${}^t(A\,{}^tA) = {}^t({}^tA)\,{}^tA = A\,{}^tA$。${}^tA\,A$ も同じ
4. 定理 2.4 から $\mathrm{tr}(AB - BA) = \mathrm{tr}(AB) - \mathrm{tr}(BA) = 0$。一方 $\mathrm{tr}\,E = n \ne 0$
5. $\boldsymbol{x} = \boldsymbol{e}_j$（第 $j$ 成分だけ 1）とおくと、命題 2.1 から $A\boldsymbol{e}_j = \boldsymbol{a}_j = \boldsymbol{0}$。すべての列が $\boldsymbol{0}$ なので $A = O$
