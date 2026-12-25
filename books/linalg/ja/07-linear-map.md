# 7. 線形写像

## 線形写像

**定義** $K$ 上のベクトル空間 $V$ から $W$ への写像 $f$ が

$$f(\boldsymbol{u} + \boldsymbol{v}) = f(\boldsymbol{u}) + f(\boldsymbol{v}), \qquad f(k\boldsymbol{v}) = k\,f(\boldsymbol{v})$$

を満たすとき、**線形写像**といいます（$V = W$ なら**線形変換**）。$f(\boldsymbol{0}) = f(0\boldsymbol{0}) = 0f(\boldsymbol{0}) = \boldsymbol{0}$（命題 6.1）なので、線形写像は必ず $\boldsymbol{0}$ を $\boldsymbol{0}$ に写します。

例: $\boldsymbol{x} \mapsto A\boldsymbol{x}$（定理 2.2 の分配法則）、多項式の微分 $D: P_n \to P_{n-1}$、転置 $M_{m,n} \to M_{n,m}$。

## 表現行列

> **定理 7.1** $V$ の基底 $\boldsymbol{v}_1, \dots, \boldsymbol{v}_n$、$W$ の基底 $\boldsymbol{w}_1, \dots, \boldsymbol{w}_m$ を決める。線形写像 $f: V \to W$ について
> $$f(\boldsymbol{v}_j) = \sum_{i=1}^{m} a_{ij}\boldsymbol{w}_i \qquad (j = 1, \dots, n)$$
> で $A = (a_{ij})$ を決めると、$\boldsymbol{x}$ の座標を $\boldsymbol{c}$ として、$f(\boldsymbol{x})$ の座標は $A\boldsymbol{c}$。

**証明** $\boldsymbol{x} = \sum_j c_j\boldsymbol{v}_j$ なら、線形性から

$$f(\boldsymbol{x}) = \sum_j c_j f(\boldsymbol{v}_j) = \sum_j c_j\sum_i a_{ij}\boldsymbol{w}_i = \sum_i\Big(\sum_j a_{ij}c_j\Big)\boldsymbol{w}_i = \sum_i (A\boldsymbol{c})_i\,\boldsymbol{w}_i \qquad \blacksquare$$

$A$ を、その基底についての $f$ の**表現行列**といいます。**第 $j$ 列は $f(\boldsymbol{v}_j)$ の座標**です（3章の定理 3.5 を一般にしたもの）。$K^n$ から $K^m$ への線形写像は、標準基底で $A = (f(\boldsymbol{e}_1)\ \cdots\ f(\boldsymbol{e}_n))$ として $f(\boldsymbol{x}) = A\boldsymbol{x}$ と書けます。

$f$ の表現行列が $A$、$g$ の表現行列が $B$ なら、$g \circ f$ の表現行列は $BA$（座標が $A\boldsymbol{c}$ になり、さらに $B(A\boldsymbol{c}) = (BA)\boldsymbol{c}$）。

### 例題 7-1

$f(x, y, z) = (x + 2y,\ y - z)$ の、標準基底についての表現行列を求めよ。

**解答** $f(\boldsymbol{e}_1) = (1, 0)$、$f(\boldsymbol{e}_2) = (2, 1)$、$f(\boldsymbol{e}_3) = (0, -1)$ を列に並べて $A = \begin{pmatrix} 1 & 2 & 0 \\ 0 & 1 & -1 \end{pmatrix}$。

### 例題 7-2

微分 $D: P_2 \to P_2$ の、基底 $1, x, x^2$ についての表現行列を求めよ。

**解答** $D(1) = 0$、$D(x) = 1$、$D(x^2) = 2x$ の座標 $(0, 0, 0)$、$(1, 0, 0)$、$(0, 2, 0)$ を列に並べて

$$\begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 2 \\ 0 & 0 & 0 \end{pmatrix}$$

$3 + 4x + 5x^2$（座標 $(3, 4, 5)$）に掛けると $(4, 10, 0)$、つまり $4 + 10x$。微分の答えと一致します。

## 核と像

**定義** $\mathrm{Ker}\,f = \{\boldsymbol{x} \in V \mid f(\boldsymbol{x}) = \boldsymbol{0}\}$（**核**）、$\mathrm{Im}\,f = \{f(\boldsymbol{x}) \mid \boldsymbol{x} \in V\}$（**像**）。

> **命題 7.2** (1) $\mathrm{Ker}\,f$ は $V$ の、$\mathrm{Im}\,f$ は $W$ の部分空間　(2) $f$ が単射 $\iff$ $\mathrm{Ker}\,f = \{\boldsymbol{0}\}$

**証明** (1) $f(\boldsymbol{u}) = f(\boldsymbol{v}) = \boldsymbol{0}$ なら $f(\boldsymbol{u} + \boldsymbol{v}) = \boldsymbol{0}$、$f(k\boldsymbol{u}) = \boldsymbol{0}$。像も $f(\boldsymbol{u}) + f(\boldsymbol{v}) = f(\boldsymbol{u} + \boldsymbol{v})$、$kf(\boldsymbol{u}) = f(k\boldsymbol{u})$。
(2) ⇐: $f(\boldsymbol{u}) = f(\boldsymbol{v})$ なら $f(\boldsymbol{u} - \boldsymbol{v}) = \boldsymbol{0}$ で $\boldsymbol{u} - \boldsymbol{v} \in \mathrm{Ker}\,f = \{\boldsymbol{0}\}$。⇒: $f(\boldsymbol{x}) = \boldsymbol{0} = f(\boldsymbol{0})$ なら単射から $\boldsymbol{x} = \boldsymbol{0}$。∎

$f(\boldsymbol{x}) = A\boldsymbol{x}$ なら、$\mathrm{Ker}\,A$ は $A\boldsymbol{x} = \boldsymbol{0}$ の解の全体、$\mathrm{Im}\,A$ は**列ベクトルが生成する部分空間**です（命題 2.1）。

> **定理 7.3** $\dim(\mathrm{Im}\,A) = \mathrm{rank}\,A$。特に、ランクは行基本変形のやり方によらない。

**証明** $A$ を行簡約形 $R = PA$（$P$ は正則）にします。$A\boldsymbol{x} = \boldsymbol{0} \iff R\boldsymbol{x} = \boldsymbol{0}$ なので、**$A$ の列の間の1次関係（$\sum x_j\boldsymbol{a}_j = \boldsymbol{0}$）と、$R$ の列の間の1次関係は同じ**です。$R$ のピボットのある列は標準基底の一部で1次独立、ほかの列はそれらの1次結合です。同じことが $A$ の列でも成り立つので、$A$ のピボットのある列が $\mathrm{Im}\,A$ の基底。その数がランクです。$\dim(\mathrm{Im}\,A)$ は $A$ だけで決まる数なので、ランクも変形によりません。∎

## 次元定理

> **定理 7.4**（次元定理）$V$ が有限次元なら $\dim(\mathrm{Ker}\,f) + \dim(\mathrm{Im}\,f) = \dim V$。

**証明** $\mathrm{Ker}\,f$ の基底 $\boldsymbol{u}_1, \dots, \boldsymbol{u}_k$ を、$V$ の基底 $\boldsymbol{u}_1, \dots, \boldsymbol{u}_k, \boldsymbol{v}_1, \dots, \boldsymbol{v}_r$ に延ばします（定理 6.6）。$f(\boldsymbol{v}_1), \dots, f(\boldsymbol{v}_r)$ が $\mathrm{Im}\,f$ の基底であることを示せば $k + r = \dim V$ です。
生成: $\boldsymbol{x} = \sum a_i\boldsymbol{u}_i + \sum b_j\boldsymbol{v}_j$ なら $f(\boldsymbol{u}_i) = \boldsymbol{0}$ なので $f(\boldsymbol{x}) = \sum b_jf(\boldsymbol{v}_j)$。
1次独立: $\sum b_jf(\boldsymbol{v}_j) = \boldsymbol{0}$ なら $f(\sum b_j\boldsymbol{v}_j) = \boldsymbol{0}$ で $\sum b_j\boldsymbol{v}_j \in \mathrm{Ker}\,f$、つまり $\sum b_j\boldsymbol{v}_j = \sum a_i\boldsymbol{u}_i$。$V$ の基底の1次独立性から $b_j = 0$。∎

行列で書くと、$n$ 列の $A$ について $\dim(\mathrm{Ker}\,A) = n - \mathrm{rank}\,A$。4章の定理 4.3 の「自由な文字が $n - r$ 個」です。

> **系 7.5** $\dim V = \dim W = n$ のとき、$f: V \to W$ について 単射 $\iff$ 全射 $\iff$ 全単射。

**証明** 単射 $\iff \dim\mathrm{Ker} = 0 \iff \dim\mathrm{Im} = n \iff \mathrm{Im} = W$（定理 6.6 (3)）$\iff$ 全射。∎

全単射の線形写像を**同型写像**といい、あれば $V \cong W$（**同型**）と書きます。基底を1つ決めると、座標をとる写像 $V \to K^n$ は同型写像です（命題 6.3）。だから**有限次元のベクトル空間は、次元が同じなら同じ形**で、計算は $K^n$ の行列でできます。

> **系 7.6** $\mathrm{rank}\,{}^tA = \mathrm{rank}\,A$（行の生成する部分空間の次元と、列の生成する部分空間の次元は同じ）。

**証明** 行基本変形は、行の1次結合をとって正則な $P$ を掛けるだけなので、行が生成する部分空間は変わりません（$P^{-1}$ で戻せる）。階段行列の 0 でない行は、ピボットの位置を見ると1次独立。よって行の生成する部分空間の次元は $\mathrm{rank}\,A$。一方それは ${}^tA$ の列の生成する部分空間で、定理 7.3 からその次元は $\mathrm{rank}\,{}^tA$。∎

### 例題 7-3

$A = \begin{pmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 1 & 1 & 1 \end{pmatrix}$ の Ker と Im の基底と次元を求めよ。

**解答** 行簡約形は

$$\begin{pmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 1 & 1 & 1 \end{pmatrix} \to \begin{pmatrix} 1 & 2 & 3 \\ 0 & 1 & 2 \\ 0 & 0 & 0 \end{pmatrix} \to \begin{pmatrix} 1 & 0 & -1 \\ 0 & 1 & 2 \\ 0 & 0 & 0 \end{pmatrix}$$

- Ker: $x - z = 0$、$y + 2z = 0$。$z = t$ で $(t, -2t, t)$。基底 $(1, -2, 1)$、次元 1
- Im: ピボットは第1・2列。定理 7.3 から、$A$ の第1・2列 $(1, 2, 1)$、$(2, 4, 1)$ が基底、次元 2

$1 + 2 = 3$ で次元定理のとおり。$R$ の第3列 $= -1 \cdot$ 第1列 $+ 2 \cdot$ 第2列 という関係は、$A$ でも $(3, 6, 1) = -(1, 2, 1) + 2(2, 4, 1)$ と成り立っています。

## 基底の取りかえ

$K^n$ の新しい基底 $\boldsymbol{p}_1, \dots, \boldsymbol{p}_n$ を列に並べた $P$（正則。定理 4.5）を、**基底の変換行列**といいます。

> **定理 7.7** 標準基底での表現行列が $A$ の線形変換 $f$ は、新しい基底では $B = P^{-1}AP$ と表される。

**証明** 新しい基底での座標が $\boldsymbol{c}$ のベクトルは $\boldsymbol{x} = P\boldsymbol{c}$（命題 2.1）。$f(\boldsymbol{x}) = AP\boldsymbol{c}$ の新しい座標 $\boldsymbol{c}'$ は $P\boldsymbol{c}' = AP\boldsymbol{c}$ を解いて

$$\boldsymbol{c}' = P^{-1}AP\,\boldsymbol{c} \qquad \blacksquare$$

$B = P^{-1}AP$ となる正則な $P$ があるとき、$A$ と $B$ は**相似**といいます。同じ線形変換を別の基底で見たものなので、基底によらない量は同じです。

$$\det(P^{-1}AP) = \det P^{-1}\det A\det P = \det A, \qquad \mathrm{tr}(P^{-1}AP) = \mathrm{tr}(APP^{-1}) = \mathrm{tr}\,A$$

（定理 5.4 (6)(7)、定理 2.4）。ランクも同じです（$\mathrm{Im}(P^{-1}AP) = P^{-1}\,\mathrm{Im}(A)$ で、同型写像 $P^{-1}$ は次元を変えない）。

### 例題 7-4

$A = \begin{pmatrix} 4 & 1 \\ 2 & 3 \end{pmatrix}$、$\boldsymbol{p}_1 = (1, 1)$、$\boldsymbol{p}_2 = (1, -2)$ のとき、$P^{-1}AP$ を求めよ。

**解答** $P = \begin{pmatrix} 1 & 1 \\ 1 & -2 \end{pmatrix}$、$P^{-1} = \frac{1}{3}\begin{pmatrix} 2 & 1 \\ 1 & -1 \end{pmatrix}$。

$$AP = \begin{pmatrix} 5 & 2 \\ 5 & -4 \end{pmatrix} = \big(5\boldsymbol{p}_1\ \ 2\boldsymbol{p}_2\big), \qquad P^{-1}AP = \begin{pmatrix} 5 & 0 \\ 0 & 2 \end{pmatrix}$$

$A\boldsymbol{p}_1 = 5\boldsymbol{p}_1$、$A\boldsymbol{p}_2 = 2\boldsymbol{p}_2$ なので、この基底では「$\boldsymbol{p}_1$ の方向に5倍、$\boldsymbol{p}_2$ の方向に2倍」という対角行列になります。こういう基底の見つけ方が8章です。$\det = 10$、$\mathrm{tr} = 7$ は $A$ と同じ。

## 練習問題

1. $f(x, y) = (x + 1, y)$ は線形写像か。
2. $f(x, y) = (x + y,\ 2x + 2y)$ の Ker と Im を求めよ。
3. $5 \times 7$ 行列 $A$ のランクが 4 のとき、$A\boldsymbol{x} = \boldsymbol{0}$ の解の空間の次元はいくつか。
4. （証明）$\mathrm{rank}(AB) \le \min(\mathrm{rank}\,A, \mathrm{rank}\,B)$ を示せ。
5. （証明）線形写像 $f: V \to W$ が単射なら $\dim V \le \dim W$、全射なら $\dim V \ge \dim W$ を示せ。
6. （証明）$f: V \to V$ が $f \circ f = f$ を満たすとき、$V = \mathrm{Ker}\,f + \mathrm{Im}\,f$ かつ $\mathrm{Ker}\,f \cap \mathrm{Im}\,f = \{\boldsymbol{0}\}$ を示せ。

## 練習問題の答え

1. $f(0, 0) = (1, 0) \ne \boldsymbol{0}$ なので線形写像ではない
2. 表現行列 $\begin{pmatrix} 1 & 1 \\ 2 & 2 \end{pmatrix}$、ランク 1。Ker $= \{t(1, -1)\}$、Im $= \{s(1, 2)\}$、どちらも次元 1
3. 次元定理から $7 - 4 = 3$
4. $\mathrm{Im}(AB) = \{A(B\boldsymbol{x})\} \subset \mathrm{Im}\,A$ なので $\mathrm{rank}(AB) \le \mathrm{rank}\,A$。また $\mathrm{Im}(AB)$ は $\mathrm{Im}\,B$ を $A$ で写したもので、$\mathrm{Im}\,B$ の基底の像が生成するので次元は $\dim\mathrm{Im}\,B$ 以下
5. 次元定理から $\dim V = \dim\mathrm{Ker}\,f + \dim\mathrm{Im}\,f$。単射なら $\dim V = \dim\mathrm{Im}\,f \le \dim W$。全射なら $\dim V \ge \dim\mathrm{Im}\,f = \dim W$
6. $\boldsymbol{x} = (\boldsymbol{x} - f(\boldsymbol{x})) + f(\boldsymbol{x})$ で、$f(\boldsymbol{x} - f(\boldsymbol{x})) = f(\boldsymbol{x}) - f(f(\boldsymbol{x})) = \boldsymbol{0}$ なので前が Ker、後が Im。$\boldsymbol{y} \in \mathrm{Ker} \cap \mathrm{Im}$ なら $\boldsymbol{y} = f(\boldsymbol{z})$ で $\boldsymbol{0} = f(\boldsymbol{y}) = f(f(\boldsymbol{z})) = f(\boldsymbol{z}) = \boldsymbol{y}$
