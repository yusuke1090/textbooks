# 4. 連立1次方程式と掃き出し法

## 行基本変形と基本行列

連立方程式 $A\boldsymbol{x} = \boldsymbol{b}$ を解くときにする、次の3つの操作を**行基本変形**といいます。係数と右辺を並べた**拡大係数行列** $(A \mid \boldsymbol{b})$ の行に対して行います。

1. 第 $i$ 行を $c$ 倍する（$c \ne 0$）
2. 第 $i$ 行と第 $j$ 行を入れかえる
3. 第 $i$ 行に、第 $j$ 行の $c$ 倍を足す（$i \ne j$）

それぞれは、単位行列 $E$ に同じ操作をした行列（**基本行列**）を**左から掛ける**ことと同じです。$E_{ij}$ を $(i, j)$ 成分だけ 1 で残りが 0 の行列として、

| 操作 | 基本行列 | 逆行列 |
| --- | --- | --- |
| 1. 第 $i$ 行を $c$ 倍 | $P_i(c)$: $E$ の $(i, i)$ 成分を $c$ に | $P_i(1/c)$ |
| 2. 第 $i$ 行と第 $j$ 行を入れかえ | $P_{ij}$: $E$ の第 $i$ 行と第 $j$ 行を入れかえ | $P_{ij}$ |
| 3. 第 $i$ 行に第 $j$ 行の $c$ 倍を足す | $P_{ij}(c) = E + cE_{ij}$ | $P_{ij}(-c)$ |

**なぜ左から掛けると行の操作になるか** 命題 2.1 を行で見ると、$PA$ の第 $i$ 行は $\sum_k p_{ik}\,(A \text{ の第 } k \text{ 行})$ です。$P = E + cE_{ij}$ なら $p_{ii} = 1$、$p_{ij} = c$ だけが第 $i$ 行に残るので

$$(PA \text{ の第 } i \text{ 行}) = (A \text{ の第 } i \text{ 行}) + c\,(A \text{ の第 } j \text{ 行})$$

ほかの行は変わりません。逆行列の欄は、逆の操作（$-c$ 倍を足す、など）をすると元に戻ることからわかります。例えば3行の行列で「② − 2 × ①」は

$$P_{21}(-2) = \begin{pmatrix} 1 & 0 & 0 \\ -2 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}$$

> **命題 4.1** 行基本変形をしても、連立方程式の解は変わらない。

**証明** 変形は正則な行列 $P$ を左から掛けること。$A\boldsymbol{x} = \boldsymbol{b}$ なら $PA\boldsymbol{x} = P\boldsymbol{b}$、逆に $PA\boldsymbol{x} = P\boldsymbol{b}$ なら $P^{-1}$ を掛けて $A\boldsymbol{x} = \boldsymbol{b}$。∎

## 階段行列とランク

**定義** 次の形の行列を**階段行列**といいます: 0 だけの行は下にまとまり、0 でない行の左はしの 0 でない成分（**ピボット**）は、下の行ほど右にある。さらに、ピボットがすべて 1 で、ピボットのある列のほかの成分がすべて 0 のものを**行簡約形**といいます。

> **定理 4.2** どんな行列も、行基本変形を何回かすると行簡約形になる。

**証明**（手順）0 でない成分のある、いちばん左の列を見ます。その列で 0 でない成分の行を一番上に入れかえ（操作2）、その成分で割って 1 にし（操作1）、その列のほかの成分を、この行の何倍かを引いて 0 にします（操作3）。一番上の行を除いた残りで同じことをくり返すと、階段行列になります。最後に、下のピボットから順に、上の成分も 0 にします。∎

**定義** 階段行列にしたときの、0 でない行（ピボット）の数を、$A$ の**ランク**（階数）といい、$\mathrm{rank}\,A$ と書きます。変形のやり方によらずに決まることは、7章で $\mathrm{rank}\,A = \dim(\mathrm{Im}\,A)$ を示して確かめます。

### 例題 4-1

$\begin{cases} x + y + z = 6 \\ 2x + 3y + z = 11 \\ x - y + 2z = 5 \end{cases}$ を掃き出し法で解け。

**解答**

$$\left(\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 2 & 3 & 1 & 11 \\ 1 & -1 & 2 & 5 \end{array}\right) \xrightarrow[\text{③} - \text{①}]{\text{②} - 2 \times \text{①}} \left(\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 0 & 1 & -1 & -1 \\ 0 & -2 & 1 & -1 \end{array}\right) \xrightarrow{\text{③} + 2 \times \text{②}} \left(\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 0 & 1 & -1 & -1 \\ 0 & 0 & -1 & -3 \end{array}\right)$$

下から $z = 3$、$y = -1 + z = 2$、$x = 6 - y - z = 1$。行簡約形まで進めると、右の列に答えが並びます。

$$\left(\begin{array}{ccc|c} 1 & 0 & 0 & 1 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 3 \end{array}\right)$$

## 解の判定

> **定理 4.3** 未知数が $n$ 個の $A\boldsymbol{x} = \boldsymbol{b}$ について、$r = \mathrm{rank}\,A$ とすると
> (1) 解がある $\iff$ $\mathrm{rank}\,A = \mathrm{rank}(A \mid \boldsymbol{b})$
> (2) 解があるとき、解は $n - r$ 個の自由な文字（パラメータ）で表され、$r = n$ ならただ1つ

**証明** 命題 4.1 から、$(A \mid \boldsymbol{b})$ を行簡約形 $(A' \mid \boldsymbol{b}')$ にして考えてかまいません。
(1) $\mathrm{rank}(A \mid \boldsymbol{b}) > \mathrm{rank}\,A$ なのは、$(0\ \cdots\ 0 \mid c)$、$c \ne 0$ という行があるとき。この行は $0 = c$ を表すので解がない。そうでなければ、0 でない行は $r$ 本で、それぞれピボットの文字1つを、ピボットのない列の文字で表す式です。
(2) ピボットのない列の文字（$n - r$ 個）を自由に決めると、ピボットの文字（$r$ 個）がただ1つに決まります。∎

### 例題 4-2

$\begin{cases} x + 2y - z = 3 \\ 2x + 4y + z = 9 \\ x + 2y + 2z = 6 \end{cases}$ を解け。

**解答**

$$\left(\begin{array}{ccc|c} 1 & 2 & -1 & 3 \\ 2 & 4 & 1 & 9 \\ 1 & 2 & 2 & 6 \end{array}\right) \to \left(\begin{array}{ccc|c} 1 & 2 & -1 & 3 \\ 0 & 0 & 3 & 3 \\ 0 & 0 & 3 & 3 \end{array}\right) \to \left(\begin{array}{ccc|c} 1 & 2 & 0 & 4 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0 \end{array}\right)$$

$r = 2$、ピボットのない列は $y$。$y = t$ とおくと $z = 1$、$x = 4 - 2t$。

$$\begin{pmatrix} x \\ y \\ z \end{pmatrix} = \begin{pmatrix} 4 \\ 0 \\ 1 \end{pmatrix} + t\begin{pmatrix} -2 \\ 1 \\ 0 \end{pmatrix} \qquad (t \in \mathbb{R})$$

### 例題 4-3

例題 4-2 の3つめの右辺を 7 にするとどうなるか。

**解答** 最後の行が $(0\ 0\ 0 \mid 1)$ になり、$\mathrm{rank}\,A = 2 < 3 = \mathrm{rank}(A \mid \boldsymbol{b})$。解なし。

## 同次連立方程式

右辺が $\boldsymbol{0}$ の $A\boldsymbol{x} = \boldsymbol{0}$ を**同次連立方程式**といいます。$\boldsymbol{x} = \boldsymbol{0}$ はいつも解（**自明な解**）で、解どうしの和・スカラー倍もまた解です（$A(\boldsymbol{x} + \boldsymbol{y}) = \boldsymbol{0}$、$A(k\boldsymbol{x}) = \boldsymbol{0}$）。

> **系 4.4** (1) $A\boldsymbol{x} = \boldsymbol{0}$ が自明でない解を持つ $\iff$ $\mathrm{rank}\,A < n$
> (2) 式の数 $m$ が未知数の数 $n$ より少なければ、自明でない解がある

**証明** (1) 定理 4.3 (2) で、自由な文字が1つ以上あること。(2) ピボットは各行に高々1つなので $\mathrm{rank}\,A \le m < n$。∎

(2) は、6章で「次元が基底の取り方によらない」ことを証明するときの鍵になります。

## 正則行列と逆行列の求め方

> **定理 4.5** $n$ 次の正方行列 $A$ について、次は同値。
> (a) $A$ は正則　(b) $\mathrm{rank}\,A = n$　(c) $A\boldsymbol{x} = \boldsymbol{0}$ の解は $\boldsymbol{0}$ だけ　(d) $A$ は基本行列の積
> さらに、$(A \mid E)$ を行簡約形にすると $(E \mid A^{-1})$ になる。

**証明** (b)⇔(c) は系 4.4。
(b)⇒(d): $\mathrm{rank}\,A = n$ なら、正方行列の行簡約形は $E$ です。変形に使った基本行列を $P_1, \dots, P_k$ とすると $P_k \cdots P_1 A = E$。基本行列は正則なので $A = P_1^{-1} \cdots P_k^{-1}$ で、各 $P_i^{-1}$ も基本行列。
(d)⇒(a): 正則な行列の積は正則（命題 3.3）。
(a)⇒(c): $A\boldsymbol{x} = \boldsymbol{0}$ なら $\boldsymbol{x} = A^{-1}\boldsymbol{0} = \boldsymbol{0}$。
最後に、$P = P_k \cdots P_1$ とおくと $PA = E$ なので $P = A^{-1}$。同じ変形を $E$ にすると $PE = A^{-1}$ になります。

$$P\,(A \mid E) = (PA \mid PE) = (E \mid A^{-1}) \qquad \blacksquare$$

> **系 4.6** 正方行列で $XA = E$ なら $AX = E$（片側だけ確かめればよい）。

**証明** $A\boldsymbol{x} = \boldsymbol{0}$ なら $\boldsymbol{x} = XA\boldsymbol{x} = \boldsymbol{0}$ なので (c) が成り立ち、$A$ は正則。$X = XAA^{-1} = A^{-1}$。∎

### 例題 4-4

$A = \begin{pmatrix} 1 & 2 & 1 \\ 2 & 5 & 2 \\ 1 & 2 & 2 \end{pmatrix}$ の逆行列を求めよ。

**解答**

$$\left(\begin{array}{ccc|ccc} 1 & 2 & 1 & 1 & 0 & 0 \\ 2 & 5 & 2 & 0 & 1 & 0 \\ 1 & 2 & 2 & 0 & 0 & 1 \end{array}\right) \xrightarrow[\text{③} - \text{①}]{\text{②} - 2 \times \text{①}} \left(\begin{array}{ccc|ccc} 1 & 2 & 1 & 1 & 0 & 0 \\ 0 & 1 & 0 & -2 & 1 & 0 \\ 0 & 0 & 1 & -1 & 0 & 1 \end{array}\right) \xrightarrow{\text{①} - 2 \times \text{②} - \text{③}} \left(\begin{array}{ccc|ccc} 1 & 0 & 0 & 6 & -2 & -1 \\ 0 & 1 & 0 & -2 & 1 & 0 \\ 0 & 0 & 1 & -1 & 0 & 1 \end{array}\right)$$

$$A^{-1} = \begin{pmatrix} 6 & -2 & -1 \\ -2 & 1 & 0 \\ -1 & 0 & 1 \end{pmatrix}$$

系 4.6 から、確かめは $A^{-1}A = E$ だけでよい: 例えば第1行と $A$ の第1列で $6 - 4 - 1 = 1$。

## 練習問題

1. 掃き出し法で解け: $\begin{cases} x + 2y = 5 \\ 3x - y = 1 \end{cases}$
2. $\begin{pmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \\ 1 & 1 & 1 \end{pmatrix}$ のランクを求めよ。
3. $\begin{cases} x + y = 1 \\ 2x + 2y = a \end{cases}$ が解を持つ $a$ と、そのときの解を求めよ。
4. （証明）$P_{ij}(c)P_{ij}(-c) = E$ を示せ（$i \ne j$）。
5. （証明）対角成分がすべて 0 でない上三角行列は正則であることを示せ。
6. （証明）$A$ が $m \times n$、$B$ が $n \times m$ で $m > n$ なら、$AB$ は正則でないことを示せ。

## 練習問題の答え

1. $\left(\begin{array}{cc|c} 1 & 2 & 5 \\ 3 & -1 & 1 \end{array}\right) \to \left(\begin{array}{cc|c} 1 & 2 & 5 \\ 0 & -7 & -14 \end{array}\right)$ より $y = 2$、$x = 1$
2. ② − 2 × ① は 0 の行、③ − ① は $(0, -1, -2)$。ランクは 2
3. ② − 2 × ① で $(0\ 0 \mid a - 2)$。解を持つのは $a = 2$ のときで、$x = 1 - t$、$y = t$
4. $E_{ij}E_{ij} = O$（$i \ne j$ なので、$E_{ij}$ の第 $j$ 行は 0）。よって $(E + cE_{ij})(E - cE_{ij}) = E - c^2E_{ij}E_{ij} = E$
5. 対角成分 $d_i \ne 0$ がすでにピボットで、階段行列になっている。0 でない行が $n$ 本なので $\mathrm{rank} = n$、定理 4.5 から正則
6. $B\boldsymbol{x} = \boldsymbol{0}$ は式が $n$ 本・未知数が $m$ 個（$n < m$）なので、系 4.4 から $\boldsymbol{x} \ne \boldsymbol{0}$ の解がある。すると $AB\boldsymbol{x} = \boldsymbol{0}$ で、定理 4.5 (c) から $AB$ は正則でない
