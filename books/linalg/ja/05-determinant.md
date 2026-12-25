# 5. 行列式

## $ad - bc$ はどこから来るか

$\begin{cases} ax + by = p \\ cx + dy = q \end{cases}$ から $y$ を消します。1つめを $d$ 倍、2つめを $b$ 倍して引くと

$$(ad - bc)\,x = pd - bq$$

$x$ がただ1つに決まるのは $ad - bc \ne 0$ のときです。3元の連立方程式で同じことをすると、サラスの方法の6項の式が出てきます。$n$ 次でこの数を作るために、次の3つの性質から出発します。

## 行列式の性質から式を作る

$n$ 次の正方行列を、行ベクトル $\boldsymbol{a}_1, \dots, \boldsymbol{a}_n$ を上から並べたものと見て、$D(A) = D(\boldsymbol{a}_1, \dots, \boldsymbol{a}_n)$ と書きます。$D$ に次を求めます。

- **(D1) 各行について線形**: $D(\dots, \boldsymbol{a} + \boldsymbol{a}', \dots) = D(\dots, \boldsymbol{a}, \dots) + D(\dots, \boldsymbol{a}', \dots)$、$D(\dots, c\boldsymbol{a}, \dots) = c\,D(\dots, \boldsymbol{a}, \dots)$
- **(D2) 交代的**: 2つの行が同じなら $D = 0$
- **(D3)** $D(E) = 1$

2次の $ad - bc$ は、この3つを満たします。

> **補題 5.1** (D1)(D2) を満たす $D$ は、2つの行を入れかえると符号が変わる。

**証明** 第 $i$ 行と第 $j$ 行に $\boldsymbol{a} + \boldsymbol{b}$ を入れると (D2) から 0。(D1) で展開すると

$$0 = D(\boldsymbol{a} + \boldsymbol{b}, \boldsymbol{a} + \boldsymbol{b}) = \underbrace{D(\boldsymbol{a}, \boldsymbol{a})}_{0} + D(\boldsymbol{a}, \boldsymbol{b}) + D(\boldsymbol{b}, \boldsymbol{a}) + \underbrace{D(\boldsymbol{b}, \boldsymbol{b})}_{0}$$

（ほかの行は書いていない）。よって $D(\boldsymbol{b}, \boldsymbol{a}) = -D(\boldsymbol{a}, \boldsymbol{b})$。∎

### 置換と符号

$\{1, \dots, n\}$ から自分自身への全単射を**置換**といい、その全体を $S_n$ と書きます（$n!$ 個）。$\sigma \in S_n$ を $(\sigma(1), \dots, \sigma(n))$ と並べたとき、$i < j$ なのに $\sigma(i) > \sigma(j)$ となる組の数を**転倒数** $\mathrm{inv}(\sigma)$ といい、$\mathrm{sgn}(\sigma) = (-1)^{\mathrm{inv}(\sigma)}$ を**符号**といいます。

> **補題 5.2** 並びの中の2つを入れかえると、転倒数の偶奇が変わる。

**証明** となりどうしの入れかえでは、その2つの組の順序だけが変わるので、転倒数はちょうど 1 増えるか減る。位置 $i < j$ の入れかえは、となりどうしの入れかえ $(j - i) + (j - i - 1) = 2(j - i) - 1$ 回（奇数回）でできる。∎

### 式を導く

第 $i$ 行を標準基底で $\boldsymbol{a}_i = \sum_{j} a_{ij}\boldsymbol{e}_j$ と書き、(D1) で全部の行を展開します。

$$D(A) = \sum_{j_1, \dots, j_n} a_{1j_1}a_{2j_2}\cdots a_{nj_n}\,D(\boldsymbol{e}_{j_1}, \dots, \boldsymbol{e}_{j_n})$$

(D2) から、$j_1, \dots, j_n$ に同じものがある項は 0。残るのは $(j_1, \dots, j_n) = (\sigma(1), \dots, \sigma(n))$ が置換の項だけです。$D(\boldsymbol{e}_{\sigma(1)}, \dots, \boldsymbol{e}_{\sigma(n)})$ は、行を入れかえて $E$ に並べなおすと、補題 5.1 で1回ごとに符号が変わり、補題 5.2 で転倒数の偶奇も1回ごとに変わります。転倒数 0（$E$）まで来たとき $D(E) = 1$ なので、$D(\boldsymbol{e}_{\sigma(1)}, \dots, \boldsymbol{e}_{\sigma(n)}) = \mathrm{sgn}(\sigma)\,D(E)$。

> **定理 5.3** (D1)(D2) を満たす $D$ は $D(A) = D(E)\det A$ と書ける。ここで
> $$\det A = \sum_{\sigma \in S_n} \mathrm{sgn}(\sigma)\, a_{1\sigma(1)}a_{2\sigma(2)}\cdots a_{n\sigma(n)}$$
> 逆に、この $\det$ は (D1)(D2)(D3) を満たす。つまり (D1)(D2)(D3) を満たす関数は $\det$ ただ1つ。

**証明** 前半は上の計算。後半: (D1) は、どの項にも第 $i$ 行の成分がちょうど1つ掛かっているから。(D3) は $\sigma = \mathrm{id}$ の項だけが 1 で残るから。(D2): 第 $k$ 行と第 $l$ 行が同じとき、$\sigma$ と、$\sigma$ の $k$ 番目と $l$ 番目を入れかえた $\sigma'$ を組にすると、2つの項の積は同じで、補題 5.2 から符号は逆。全部打ち消し合って 0。∎

$\det A$ を $A$ の**行列式**といい、$\lvert A\rvert$ とも書きます。$n = 2$ では $S_2 = \{(1,2), (2,1)\}$ で $a_{11}a_{22} - a_{12}a_{21}$。$n = 3$ では6つの置換のうち、転倒数が偶数の $(1,2,3)$、$(2,3,1)$、$(3,1,2)$ が $+$、奇数の $(3,2,1)$、$(2,1,3)$、$(1,3,2)$ が $-$ で、これが**サラスの方法**です。

$$\begin{vmatrix} a_{11} & a_{12} & a_{13} \\ a_{21} & a_{22} & a_{23} \\ a_{31} & a_{32} & a_{33} \end{vmatrix} = a_{11}a_{22}a_{33} + a_{12}a_{23}a_{31} + a_{13}a_{21}a_{32} - a_{13}a_{22}a_{31} - a_{12}a_{21}a_{33} - a_{11}a_{23}a_{32}$$

### 例題 5-1

$\begin{vmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 10 \end{vmatrix}$ を求めよ。

**解答** $50 + 84 + 96 - 105 - 80 - 48 = -3$。

## 行列式の性質

> **定理 5.4** (1) 2つの行を入れかえると $-1$ 倍　(2) 1つの行を $c$ 倍すると $c$ 倍　(3) ある行に別の行の $c$ 倍を足しても変わらない　(4) 上三角行列なら対角成分の積　(5) $\det({}^tA) = \det A$　(6) $\det(AB) = \det A\,\det B$　(7) $A$ が正則 $\iff$ $\det A \ne 0$ で、そのとき $\det(A^{-1}) = 1/\det A$

**証明** (1) 補題 5.1。(2) (D1)。(3) (D1)(D2) から

$$D(\dots, \boldsymbol{a}_i + c\boldsymbol{a}_j, \dots, \boldsymbol{a}_j, \dots) = D(\dots, \boldsymbol{a}_i, \dots, \boldsymbol{a}_j, \dots) + c\,\underbrace{D(\dots, \boldsymbol{a}_j, \dots, \boldsymbol{a}_j, \dots)}_{0}$$

(4) 上三角では $j < i$ のとき $a_{ij} = 0$ なので、0 でない項は全部の $i$ で $\sigma(i) \ge i$ のもの。$\sigma(n) \ge n$ から $\sigma(n) = n$、次に $\sigma(n-1) = n - 1$、… と $\sigma = \mathrm{id}$ だけが残る。
(5) 項 $a_{1\sigma(1)}\cdots a_{n\sigma(n)}$ を列の番号の順に並べかえると $a_{\sigma^{-1}(1)1}\cdots a_{\sigma^{-1}(n)n}$。$\sigma$ と $\sigma^{-1}$ は転倒する組が1対1に対応するので符号が同じ。$\sigma$ が $S_n$ 全体を動くと $\sigma^{-1}$ も全体を動くので、和は $\det({}^tA)$ と同じ。
(6) $B$ を決めて $D(A) = \det(AB)$ とおきます。$AB$ の第 $i$ 行は（$A$ の第 $i$ 行）$\times B$ なので、$D$ は $A$ の各行について線形で、2つの行が同じなら $AB$ も2つの行が同じで 0。定理 5.3 から $D(A) = D(E)\det A = \det B\,\det A$。
(7) 正則なら (6) で $\det A\,\det(A^{-1}) = \det E = 1$。正則でなければ、定理 4.2 の変形で $\mathrm{rank}\,A < n$ の階段行列になり、最後の行が 0。(1)〜(3) で行列式は 0 でない数倍しか変わらず、0 の行がある行列式は (D1) で 0。∎

(5) から、**「行」についての性質は、すべて「列」についても成り立ちます**。計算は (3) で 0 を増やしてから行うのが基本です。

### 図形の意味

2次では2つの列でできる平行四辺形の（向きつきの）面積、3次では3つの列でできる平行六面体の体積です（3章の定理 3.6）。(D1)〜(D3) は「1辺を $c$ 倍すると体積も $c$ 倍」「2辺が重なると体積 0」「単位立方体の体積は 1」を式にしたものと読めます。

## 余因子展開

$A$ から第 $i$ 行と第 $j$ 列を取り除いた $(n - 1)$ 次の行列式を $D_{ij}$ とし、$\tilde{a}_{ij} = (-1)^{i+j}D_{ij}$ を **$(i, j)$ 余因子**といいます。

> **定理 5.5**（余因子展開）どの $i$ についても $\det A = \sum_{j=1}^{n} a_{ij}\tilde{a}_{ij}$（第 $i$ 行での展開）。列でも同じ: $\det A = \sum_{i=1}^{n} a_{ij}\tilde{a}_{ij}$。

**証明** 第 $i$ 行を $\sum_j a_{ij}\boldsymbol{e}_j$ と書いて (D1) で分けると、$\det A = \sum_j a_{ij}\det A^{(j)}$。$A^{(j)}$ は、第 $i$ 行を $\boldsymbol{e}_j$ にした行列です。$A^{(j)}$ の第 $i$ 行を、となりどうしの入れかえ $i - 1$ 回で一番上へ、第 $j$ 列を $j - 1$ 回で一番左へ動かすと、符号は $(-1)^{(i-1)+(j-1)} = (-1)^{i+j}$ で

$$\det A^{(j)} = (-1)^{i+j}\begin{vmatrix} 1 & 0 \\ * & M_{ij} \end{vmatrix} = (-1)^{i+j}\det M_{ij} = \tilde{a}_{ij}$$

（$M_{ij}$ は第 $i$ 行・第 $j$ 列を除いた行列。左の形の行列式は、置換の式で $\sigma(1) = 1$ の項しか残らないので $\det M_{ij}$）。列は定理 5.4 (5)。∎

符号 $(-1)^{i+j}$ は、左上を $+$ にした市松模様です。3次の第1行での展開は、サラスの6項を $a_{11}$、$a_{12}$、$a_{13}$ でくくったものです。

$$\det A = a_{11}(a_{22}a_{33} - a_{23}a_{32}) - a_{12}(a_{21}a_{33} - a_{23}a_{31}) + a_{13}(a_{21}a_{32} - a_{22}a_{31})$$

### 例題 5-2

$\begin{vmatrix} 1 & 2 & 0 & 1 \\ 2 & 5 & 1 & 2 \\ 0 & 1 & 3 & 1 \\ 1 & 2 & 1 & 3 \end{vmatrix}$ を求めよ。

**解答** ② − 2 × ①、④ − ① で第1列の下を 0 にして（定理 5.4 (3)）、第1列で展開します。

$$= \begin{vmatrix} 1 & 2 & 0 & 1 \\ 0 & 1 & 1 & 0 \\ 0 & 1 & 3 & 1 \\ 0 & 0 & 1 & 2 \end{vmatrix} = 1 \cdot \begin{vmatrix} 1 & 1 & 0 \\ 1 & 3 & 1 \\ 0 & 1 & 2 \end{vmatrix} = 6 + 0 + 0 - 0 - 2 - 1 = 3$$

### 例題 5-3（ヴァンデルモンドの行列式）

$\begin{vmatrix} 1 & 1 & 1 \\ a & b & c \\ a^2 & b^2 & c^2 \end{vmatrix} = (b - a)(c - a)(c - b)$ を示せ。

**解答** 第2列と第3列から第1列を引き、第1行で展開します。

$$\begin{vmatrix} 1 & 0 & 0 \\ a & b - a & c - a \\ a^2 & b^2 - a^2 & c^2 - a^2 \end{vmatrix} = \begin{vmatrix} b - a & c - a \\ (b - a)(b + a) & (c - a)(c + a) \end{vmatrix} = (b - a)(c - a)\begin{vmatrix} 1 & 1 \\ b + a & c + a \end{vmatrix}$$

最後は (D1) で各列からくくり出しました。$\begin{vmatrix} 1 & 1 \\ b + a & c + a \end{vmatrix} = c - b$。

## 余因子行列と逆行列

$(i, j)$ 成分が $\tilde{a}_{ji}$（**転置に注意**）の行列を**余因子行列** $\tilde{A}$ といいます。

> **定理 5.6** $A\tilde{A} = \tilde{A}A = (\det A)E$。よって $\det A \ne 0$ なら $A^{-1} = \dfrac{1}{\det A}\tilde{A}$。

**証明** $(A\tilde{A})_{ik} = \sum_j a_{ij}\tilde{a}_{kj}$。これは「$A$ の第 $k$ 行を第 $i$ 行で置きかえた行列」の、第 $k$ 行での余因子展開です（第 $k$ 行の余因子は第 $k$ 行の成分を使わない）。$i = k$ なら $\det A$、$i \ne k$ なら2つの行が同じなので 0。$\tilde{A}A$ は列で同じことをする。∎

2次では $\tilde{A} = \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$ で、3章の定理 3.2 になります。

### 例題 5-4

$A = \begin{pmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}$ の逆行列を余因子行列で求めよ。

**解答** $\det A = 8 + 1 + 1 - 2 - 2 - 2 = 4$。$\tilde{a}_{11} = \begin{vmatrix} 2 & 1 \\ 1 & 2 \end{vmatrix} = 3$、$\tilde{a}_{12} = -\begin{vmatrix} 1 & 1 \\ 1 & 2 \end{vmatrix} = -1$、$\tilde{a}_{13} = \begin{vmatrix} 1 & 2 \\ 1 & 1 \end{vmatrix} = -1$。$A$ は対称なので残りも同じ形で

$$A^{-1} = \frac{1}{4}\begin{pmatrix} 3 & -1 & -1 \\ -1 & 3 & -1 \\ -1 & -1 & 3 \end{pmatrix}$$

## クラメルの公式

> **定理 5.7** $\det A \ne 0$ のとき、$A\boldsymbol{x} = \boldsymbol{b}$ の解は $x_j = \dfrac{\det A_j}{\det A}$。$A_j$ は $A$ の第 $j$ 列を $\boldsymbol{b}$ に替えた行列。

**証明** 定理 5.6 から $\boldsymbol{x} = A^{-1}\boldsymbol{b} = \frac{1}{\det A}\tilde{A}\boldsymbol{b}$ なので

$$x_j = \frac{1}{\det A}\sum_i \tilde{a}_{ij}\,b_i$$

$\sum_i b_i\tilde{a}_{ij}$ は、$A_j$ の第 $j$ 列での余因子展開（第 $j$ 列の余因子は第 $j$ 列を使わないので $A$ と $A_j$ で同じ）なので $\det A_j$。∎

### 例題 5-5

$\begin{cases} 2x + y = 5 \\ x + 3y = 10 \end{cases}$ をクラメルの公式で解け。

**解答** $\det A = 5$。$x = \frac{1}{5}\begin{vmatrix} 5 & 1 \\ 10 & 3 \end{vmatrix} = 1$、$y = \frac{1}{5}\begin{vmatrix} 2 & 5 \\ 1 & 10 \end{vmatrix} = 3$。最初の節の $(ad - bc)x = pd - bq$ は、このクラメルの公式の2次の場合でした。

## 練習問題

1. $\begin{vmatrix} 2 & 0 & 1 \\ 1 & 3 & 2 \\ 1 & 1 & 1 \end{vmatrix}$ を求めよ。
2. $\begin{vmatrix} 1 & 2 & 3 & 4 \\ 0 & 2 & 3 & 4 \\ 0 & 0 & 3 & 4 \\ 0 & 0 & 0 & 4 \end{vmatrix}$ を求めよ。
3. $\det A = 3$ の3次の正方行列について、$\det(2A)$ と $\det(A^{-1})$ を求めよ。
4. 置換 $\sigma = (3, 1, 4, 2)$（$\sigma(1) = 3, \dots$）の符号を求めよ。
5. （証明）$n$ が奇数のとき、${}^tA = -A$（交代行列）の行列式は 0 であることを示せ。
6. （証明）$P$ が正則なら $\det(P^{-1}AP) = \det A$ を示せ。

## 練習問題の答え

1. $6 + 0 + 1 - 3 - 0 - 4 = 0$
2. 上三角なので対角成分の積 $1 \cdot 2 \cdot 3 \cdot 4 = 24$
3. 3つの行がそれぞれ2倍になるので (D1) から $2^3 \cdot 3 = 24$。$\det(A^{-1}) = \frac{1}{3}$
4. 転倒する組は $(3,1)$、$(3,2)$、$(4,2)$ の3つ。$\mathrm{sgn} = (-1)^3 = -1$
5. 定理 5.4 (5)(2) から $\det A = \det({}^tA) = \det(-A) = (-1)^n\det A = -\det A$。よって $\det A = 0$
6. 定理 5.4 (6)(7) から $\det(P^{-1}AP) = \det(P^{-1})\det A\det P = \frac{1}{\det P}\det A\det P = \det A$
