# 6. ベクトル空間

1章の $\mathbb{R}^n$ で使った計算の規則だけを取り出して、「ベクトル」の範囲を広げます。行列・多項式・関数・方程式の解も、同じ定理で扱えるようになります。

## 体とベクトル空間

スカラーとして、実数全体 $\mathbb{R}$ か複素数全体 $\mathbb{C}$ を使います（四則演算ができる数の集まりを**体**といい、$K$ と書きます。有理数 $\mathbb{Q}$ でもよい）。

**定義** 集合 $V$ に、和 $\boldsymbol{u} + \boldsymbol{v} \in V$ とスカラー倍 $k\boldsymbol{v} \in V$（$k \in K$）が決まっていて、次の8つが成り立つとき、$V$ を $K$ 上の**ベクトル空間**（線形空間）といいます。

1. $(\boldsymbol{u} + \boldsymbol{v}) + \boldsymbol{w} = \boldsymbol{u} + (\boldsymbol{v} + \boldsymbol{w})$
2. $\boldsymbol{u} + \boldsymbol{v} = \boldsymbol{v} + \boldsymbol{u}$
3. $\boldsymbol{0} \in V$ があって、すべての $\boldsymbol{v}$ で $\boldsymbol{v} + \boldsymbol{0} = \boldsymbol{v}$
4. 各 $\boldsymbol{v}$ に $-\boldsymbol{v}$ があって $\boldsymbol{v} + (-\boldsymbol{v}) = \boldsymbol{0}$
5. $k(\boldsymbol{u} + \boldsymbol{v}) = k\boldsymbol{u} + k\boldsymbol{v}$
6. $(k + l)\boldsymbol{v} = k\boldsymbol{v} + l\boldsymbol{v}$
7. $(kl)\boldsymbol{v} = k(l\boldsymbol{v})$
8. $1\boldsymbol{v} = \boldsymbol{v}$

> **命題 6.1** (1) $0\boldsymbol{v} = \boldsymbol{0}$　(2) $k\boldsymbol{0} = \boldsymbol{0}$　(3) $(-1)\boldsymbol{v} = -\boldsymbol{v}$

**証明** (1) 6 から $0\boldsymbol{v} = (0 + 0)\boldsymbol{v} = 0\boldsymbol{v} + 0\boldsymbol{v}$。両辺に $-0\boldsymbol{v}$ を足すと（1・3・4）$\boldsymbol{0} = 0\boldsymbol{v}$。(2) も 5 で同じ。(3) $\boldsymbol{v} + (-1)\boldsymbol{v} = 1\boldsymbol{v} + (-1)\boldsymbol{v} = (1 - 1)\boldsymbol{v} = 0\boldsymbol{v} = \boldsymbol{0}$ なので、$(-1)\boldsymbol{v}$ は $\boldsymbol{v}$ に足すと $\boldsymbol{0}$ になるもの。それは1つしかない（$\boldsymbol{w}$、$\boldsymbol{w}'$ がそうなら $\boldsymbol{w} = \boldsymbol{w} + (\boldsymbol{v} + \boldsymbol{w}') = (\boldsymbol{w} + \boldsymbol{v}) + \boldsymbol{w}' = \boldsymbol{w}'$）。∎

| ベクトル空間 | 和とスカラー倍 |
| --- | --- |
| $K^n$ | 成分ごと |
| $M_{m,n}(K)$（$m \times n$ 行列の全体） | 成分ごと |
| $P_n$（$n$ 次以下の多項式の全体） | 多項式の和と定数倍 |
| 区間上の関数の全体 | $(f + g)(x) = f(x) + g(x)$、$(kf)(x) = kf(x)$ |
| $A\boldsymbol{x} = \boldsymbol{0}$ の解の全体 | $K^n$ と同じ |

## 部分空間

**定義** $V$ の部分集合 $W$ が、次を満たすとき**部分空間**といいます: (1) $\boldsymbol{0} \in W$　(2) $\boldsymbol{u}, \boldsymbol{v} \in W \Rightarrow \boldsymbol{u} + \boldsymbol{v} \in W$　(3) $\boldsymbol{v} \in W \Rightarrow k\boldsymbol{v} \in W$。このとき $W$ もそれだけでベクトル空間です（8つの規則は $V$ で成り立っているから）。

### 例題 6-1

$\mathbb{R}^3$ の (1) $W_1 = \{(x, y, z) \mid x + y + z = 0\}$　(2) $W_2 = \{(x, y, z) \mid x + y + z = 1\}$ は部分空間か。

**解答** (1) $\boldsymbol{0} \in W_1$。成分の和が 0 のものどうしの和の成分の和は $0 + 0 = 0$、$k$ 倍は $k \cdot 0 = 0$。部分空間。(2) $\boldsymbol{0} \notin W_2$ なので部分空間ではない。

**定義** $\boldsymbol{v}_1, \dots, \boldsymbol{v}_k$ の**1次結合** $c_1\boldsymbol{v}_1 + \cdots + c_k\boldsymbol{v}_k$ の全体を、$\boldsymbol{v}_1, \dots, \boldsymbol{v}_k$ が**生成する部分空間**といい、$\langle \boldsymbol{v}_1, \dots, \boldsymbol{v}_k\rangle$ と書きます。1次結合どうしの和・スカラー倍はまた1次結合なので部分空間で、$\boldsymbol{v}_1, \dots, \boldsymbol{v}_k$ を含む部分空間の中で一番小さいものです。

部分空間 $W_1$、$W_2$ について、$W_1 \cap W_2$ と $W_1 + W_2 = \{\boldsymbol{w}_1 + \boldsymbol{w}_2 \mid \boldsymbol{w}_i \in W_i\}$ も部分空間です（定義の3条件をそのまま確かめる）。

## 1次独立

**定義** $c_1\boldsymbol{v}_1 + \cdots + c_k\boldsymbol{v}_k = \boldsymbol{0}$ となるのが $c_1 = \cdots = c_k = 0$ のときだけなら、$\boldsymbol{v}_1, \dots, \boldsymbol{v}_k$ は**1次独立**、そうでなければ**1次従属**といいます。

> **補題 6.2** (1) 1次従属 $\iff$ どれか1つが、ほかの1次結合で書ける。
> (2) $\boldsymbol{v}_1, \dots, \boldsymbol{v}_k$ が1次独立で、$\boldsymbol{v} \notin \langle \boldsymbol{v}_1, \dots, \boldsymbol{v}_k\rangle$ なら、$\boldsymbol{v}_1, \dots, \boldsymbol{v}_k, \boldsymbol{v}$ も1次独立。

**証明** (1) $\sum c_i\boldsymbol{v}_i = \boldsymbol{0}$ で $c_j \ne 0$ なら $\boldsymbol{v}_j = -\sum_{i \ne j}\frac{c_i}{c_j}\boldsymbol{v}_i$。逆に $\boldsymbol{v}_j = \sum_{i \ne j} d_i\boldsymbol{v}_i$ なら $\sum_{i \ne j} d_i\boldsymbol{v}_i - \boldsymbol{v}_j = \boldsymbol{0}$ で、$\boldsymbol{v}_j$ の係数が $-1 \ne 0$。
(2) $\sum c_i\boldsymbol{v}_i + c\boldsymbol{v} = \boldsymbol{0}$ とする。$c \ne 0$ なら $\boldsymbol{v} = -\sum\frac{c_i}{c}\boldsymbol{v}_i$ となり仮定に反するので $c = 0$。すると $\sum c_i\boldsymbol{v}_i = \boldsymbol{0}$ で、1次独立だから $c_i = 0$。∎

$K^n$ のベクトルなら、列に並べた $A = (\boldsymbol{v}_1\ \cdots\ \boldsymbol{v}_k)$ で $\sum c_i\boldsymbol{v}_i = A\boldsymbol{c}$（命題 2.1）なので、**1次独立 $\iff$ $A\boldsymbol{c} = \boldsymbol{0}$ の解が $\boldsymbol{0}$ だけ $\iff$ $\mathrm{rank}\,A = k$**（系 4.4）。$k = n$ なら $\iff \det A \ne 0$（定理 4.5・5.4）。

### 例題 6-2

(1) $(1, 2, 1)$、$(2, 1, 0)$、$(1, -1, -1)$　(2) $(1, 1, 0)$、$(0, 1, 1)$、$(1, 0, 1)$ は1次独立か。

**解答** (1) $\begin{vmatrix} 1 & 2 & 1 \\ 2 & 1 & -1 \\ 1 & 0 & -1 \end{vmatrix} = -1 - 2 + 0 - 1 + 4 - 0 = 0$ で1次従属（実際 $\boldsymbol{v}_3 = \boldsymbol{v}_2 - \boldsymbol{v}_1$）。(2) $\begin{vmatrix} 1 & 0 & 1 \\ 1 & 1 & 0 \\ 0 & 1 & 1 \end{vmatrix} = 2 \ne 0$ で1次独立。

## 基底と次元

**定義** $V$ のベクトル $\boldsymbol{v}_1, \dots, \boldsymbol{v}_n$ が、1次独立で $V$ を生成する（$V = \langle \boldsymbol{v}_1, \dots, \boldsymbol{v}_n\rangle$）とき、**基底**といいます。

> **命題 6.3** 基底があると、どの $\boldsymbol{x} \in V$ も $\boldsymbol{x} = c_1\boldsymbol{v}_1 + \cdots + c_n\boldsymbol{v}_n$ とただ1通りに書ける。

**証明** 書けることは生成すること。$\sum c_i\boldsymbol{v}_i = \sum d_i\boldsymbol{v}_i$ なら $\sum(c_i - d_i)\boldsymbol{v}_i = \boldsymbol{0}$ で、1次独立だから $c_i = d_i$。∎

$(c_1, \dots, c_n) \in K^n$ を、その基底についての $\boldsymbol{x}$ の**座標**といいます。

> **定理 6.4**（基本定理）$V$ が $m$ 個のベクトルで生成されるなら、$V$ の $m + 1$ 個以上のベクトルは1次従属。

**証明** $V = \langle \boldsymbol{v}_1, \dots, \boldsymbol{v}_m\rangle$、$\boldsymbol{w}_1, \dots, \boldsymbol{w}_{m+1} \in V$ とし、$\boldsymbol{w}_j = \sum_{i=1}^{m} a_{ij}\boldsymbol{v}_i$ と書きます。$A = (a_{ij})$ は $m \times (m + 1)$ 行列で、式の数 $m$ < 未知数の数 $m + 1$ なので、系 4.4 (2) から $A\boldsymbol{c} = \boldsymbol{0}$ に $\boldsymbol{c} \ne \boldsymbol{0}$ の解があります。そのとき

$$\sum_{j} c_j\boldsymbol{w}_j = \sum_{j} c_j\sum_{i} a_{ij}\boldsymbol{v}_i = \sum_{i}\Big(\sum_{j} a_{ij}c_j\Big)\boldsymbol{v}_i = \sum_i (A\boldsymbol{c})_i\,\boldsymbol{v}_i = \boldsymbol{0} \qquad \blacksquare$$

> **系 6.5** 基底を作るベクトルの個数は、基底の取り方によらない。

**証明** $n$ 個の基底と $n'$ 個の基底があれば、前者が生成し後者が1次独立なので定理 6.4 から $n' \le n$。逆も同じで $n = n'$。∎

この個数を $V$ の**次元**といい、$\dim V$ と書きます（$V = \{\boldsymbol{0}\}$ なら 0）。有限個のベクトルで生成される $V$ を**有限次元**といいます。

- $K^n$ の**標準基底** $\boldsymbol{e}_1, \dots, \boldsymbol{e}_n$。$\dim K^n = n$
- $P_2$ の基底 $1, x, x^2$。$\dim P_2 = 3$
- $M_{m,n}(K)$ の基底 $E_{ij}$（4章）。$\dim = mn$

> **定理 6.6** $\dim V = n$ のとき
> (1) 1次独立な $n$ 個のベクトルは基底　(2) 1次独立なベクトルは、足して基底にできる（**基底の延長**）　(3) $W$ が部分空間なら $\dim W \le n$、等号なら $W = V$

**証明** (2) 1次独立な $\boldsymbol{v}_1, \dots, \boldsymbol{v}_k$ が $V$ を生成しなければ、$\langle\cdots\rangle$ の外の $\boldsymbol{v}$ を足しても1次独立（補題 6.2 (2)）。定理 6.4 から1次独立なものは $n$ 個までなので、$n - k$ 回以内で生成するようになり、基底になる。(1) (2) で足すものがない場合（$n + 1$ 個は1次従属なので）。(3) $W$ の1次独立なベクトルは $n$ 個までなので、$W$ の中で (2) と同じことをすると $W$ の基底が $n$ 個以下でできる。$n$ 個なら (1) で $V$ の基底にもなり $W = V$。∎

### 例題 6-3

$W = \{(x, y, z) \mid x + y + z = 0\}$ の基底と次元を求めよ。

**解答** $y = s$、$z = t$ とおくと $x = -s - t$ で $(x, y, z) = s(-1, 1, 0) + t(-1, 0, 1)$。この2つは $W$ を生成し、片方がもう片方の実数倍でないので1次独立。基底 $\{(-1, 1, 0), (-1, 0, 1)\}$、$\dim W = 2$。

## 次元公式

> **定理 6.7** 有限次元の $V$ の部分空間 $W_1$、$W_2$ について
> $$\dim(W_1 + W_2) = \dim W_1 + \dim W_2 - \dim(W_1 \cap W_2)$$

**証明** $W_1 \cap W_2$ の基底 $\boldsymbol{u}_1, \dots, \boldsymbol{u}_r$ を、定理 6.6 (2) で $W_1$ の基底 $\boldsymbol{u}_1, \dots, \boldsymbol{u}_r, \boldsymbol{x}_1, \dots, \boldsymbol{x}_s$ と $W_2$ の基底 $\boldsymbol{u}_1, \dots, \boldsymbol{u}_r, \boldsymbol{y}_1, \dots, \boldsymbol{y}_t$ に延ばします。全部を並べた $r + s + t$ 個が $W_1 + W_2$ の基底であることを示せば、$r + s + t = (r + s) + (r + t) - r$ で終わりです。生成することは明らか。1次独立を示します。

$$\sum a_i\boldsymbol{u}_i + \sum b_j\boldsymbol{x}_j + \sum c_k\boldsymbol{y}_k = \boldsymbol{0}$$

とすると、$\sum c_k\boldsymbol{y}_k = -\sum a_i\boldsymbol{u}_i - \sum b_j\boldsymbol{x}_j$ は左が $W_2$、右が $W_1$ の元なので $W_1 \cap W_2$ に入り、$\sum c_k\boldsymbol{y}_k = \sum d_i\boldsymbol{u}_i$ と書けます。$W_2$ の基底の1次独立性から $c_k = 0$（$d_i = 0$）。すると残りの式と $W_1$ の基底の1次独立性から $a_i = b_j = 0$。∎

例: $\mathbb{R}^3$ の原点を通る異なる2つの平面は、$2 + 2 - \dim(W_1 \cap W_2) = \dim(W_1 + W_2) \le 3$ から $\dim(W_1 \cap W_2) \ge 1$。必ず直線で交わります。

## 基底についての座標

### 例題 6-4

$\boldsymbol{x} = (3, 2, 1)$ を、基底 $\boldsymbol{b}_1 = (1, 1, 0)$、$\boldsymbol{b}_2 = (0, 1, 1)$、$\boldsymbol{b}_3 = (1, 0, 1)$ の1次結合で表せ。

**解答** $c_1 + c_3 = 3$、$c_1 + c_2 = 2$、$c_2 + c_3 = 1$。足して $c_1 + c_2 + c_3 = 3$ から、$c_2 = 0$、$c_3 = 1$、$c_1 = 2$。$\boldsymbol{x} = 2\boldsymbol{b}_1 + \boldsymbol{b}_3$。

同じベクトルでも基底を変えると座標が変わります。「どの基底で見るか」を選ぶのが、7章（基底の取りかえ）と8章（対角化）の考え方です。

## 練習問題

1. $\mathbb{R}^2$ の $W = \{(x, y) \mid y = x^2\}$ は部分空間か。
2. $(1, 2)$、$(3, k)$ が1次従属になる $k$ を求めよ。
3. $(1, 0, 1)$、$(2, 1, 0)$、$(0, 1, -2)$ で生成される部分空間の次元を求めよ。
4. $P_2$ の $1 + x$、$x + x^2$、$1 + x^2$ は1次独立か。
5. （証明）部分空間 $W_1$、$W_2$ について、$W_1 \cup W_2$ が部分空間 $\iff$ $W_1 \subset W_2$ または $W_2 \subset W_1$ を示せ。
6. （証明）$\mathbb{R}^4$ の2次元の部分空間 $W_1$、$W_2$ で $W_1 \cap W_2 = \{\boldsymbol{0}\}$ なら、$W_1 + W_2 = \mathbb{R}^4$ を示せ。

## 練習問題の答え

1. $(1, 1) \in W$ だが $2(1, 1) = (2, 2)$ は $2 \ne 2^2$ で入らない。部分空間ではない
2. $\begin{vmatrix} 1 & 3 \\ 2 & k \end{vmatrix} = k - 6 = 0$ より $k = 6$
3. 行列式は 0 で、$(0, 1, -2) = (2, 1, 0) - 2(1, 0, 1)$。残りの2つは1次独立なので次元は 2
4. 座標（定数・$x$・$x^2$ の係数）は $(1, 1, 0)$、$(0, 1, 1)$、$(1, 0, 1)$ で、例題 6-2 (2) と同じく行列式 $2 \ne 0$。1次独立
5. ⇐ は明らか（和集合は大きいほう）。⇒: どちらも成り立たないとして、$\boldsymbol{u} \in W_1 \setminus W_2$、$\boldsymbol{v} \in W_2 \setminus W_1$ をとる。$\boldsymbol{u} + \boldsymbol{v} \in W_1 \cup W_2$ なので、例えば $\boldsymbol{u} + \boldsymbol{v} \in W_1$ なら $\boldsymbol{v} = (\boldsymbol{u} + \boldsymbol{v}) - \boldsymbol{u} \in W_1$ で矛盾。$W_2$ でも同じ
6. 定理 6.7 から $\dim(W_1 + W_2) = 2 + 2 - 0 = 4$。定理 6.6 (3) で $W_1 + W_2 = \mathbb{R}^4$
