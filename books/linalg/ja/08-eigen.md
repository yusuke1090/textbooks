# 8. 固有値と固有ベクトル

## 固有値と固有ベクトル

**定義** $n$ 次の正方行列 $A$ について

$$A\boldsymbol{x} = \lambda\boldsymbol{x}, \qquad \boldsymbol{x} \ne \boldsymbol{0}$$

となる $\lambda \in K$ を**固有値**、$\boldsymbol{x}$ を $\lambda$ に対する**固有ベクトル**といいます。$W(\lambda) = \mathrm{Ker}(A - \lambda E)$ を $\lambda$ の**固有空間**といいます（$\boldsymbol{0}$ と固有ベクトルの全体。命題 7.2 で部分空間）。

![A = (4 1; 2 3) の固有ベクトル。(1, 1) は5倍、(1, −2) は2倍になり、向きは変わらない](images/eigen.svg)

固有ベクトルの方向では、$A$ はただの $\lambda$ 倍です。7章の例題 7-4 で $A$ が対角行列に見えたのは、基底の $\boldsymbol{p}_1$、$\boldsymbol{p}_2$ が固有ベクトルだったからです。

## 固有多項式

> **定理 8.1** $\lambda$ が $A$ の固有値 $\iff$ $\det(\lambda E - A) = 0$。

**証明** $A\boldsymbol{x} = \lambda\boldsymbol{x} \iff (\lambda E - A)\boldsymbol{x} = \boldsymbol{0}$。これが $\boldsymbol{x} \ne \boldsymbol{0}$ の解を持つ $\iff$ $\lambda E - A$ が正則でない（定理 4.5）$\iff$ $\det(\lambda E - A) = 0$（定理 5.4 (7)）。∎

$\varphi_A(\lambda) = \det(\lambda E - A)$ を**固有多項式**（特性多項式）、$\varphi_A(\lambda) = 0$ を**固有方程式**といいます。置換の式（定理 5.3）で各項は $\lambda$ について高々 $n$ 次なので、$\varphi_A$ は $n$ 次多項式です。

> **定理 8.2** (1) $\varphi_A(\lambda) = \lambda^n - (\mathrm{tr}\,A)\lambda^{n-1} + \cdots + (-1)^n\det A$
> (2) $\mathbb{C}$ で $\varphi_A(\lambda) = (\lambda - \lambda_1)\cdots(\lambda - \lambda_n)$ と因数分解すると、$\lambda_1 + \cdots + \lambda_n = \mathrm{tr}\,A$、$\lambda_1\cdots\lambda_n = \det A$
> (3) 相似な行列は固有多項式が同じ（したがって固有値も同じ）

**証明** (1) 置換の式で、$\sigma \ne \mathrm{id}$ の項は対角成分 $\lambda - a_{ii}$ を2つ以上落とす（1つだけ外れる置換はない）ので、$\lambda$ について $n - 2$ 次以下。$\lambda^n$ と $\lambda^{n-1}$ の項は $\sigma = \mathrm{id}$ の $(\lambda - a_{11})\cdots(\lambda - a_{nn})$ からだけ出て、係数は $1$ と $-\sum a_{ii}$。定数項は $\varphi_A(0) = \det(-A) = (-1)^n\det A$。
(2) $(\lambda - \lambda_1)\cdots(\lambda - \lambda_n)$ を展開した $\lambda^{n-1}$ の係数 $-\sum\lambda_i$ と定数項 $(-1)^n\prod\lambda_i$ を (1) と比べる。
(3) $\det(\lambda E - P^{-1}AP) = \det(P^{-1}(\lambda E - A)P) = \det(\lambda E - A)$（練習問題 5-6 と同じ）。∎

2次なら $\varphi_A(\lambda) = \lambda^2 - (\mathrm{tr}\,A)\lambda + \det A$。3章のケーリー・ハミルトンの式の形です。

### 例題 8-1

$A = \begin{pmatrix} 4 & 1 \\ 2 & 3 \end{pmatrix}$ の固有値と固有ベクトルを求めよ。

**解答** $\varphi_A(\lambda) = \lambda^2 - 7\lambda + 10 = (\lambda - 2)(\lambda - 5)$。

- $\lambda = 5$: $(A - 5E)\boldsymbol{x} = \begin{pmatrix} -1 & 1 \\ 2 & -2 \end{pmatrix}\boldsymbol{x} = \boldsymbol{0}$ より $-x + y = 0$。固有ベクトル $t(1, 1)$（$t \ne 0$）
- $\lambda = 2$: $\begin{pmatrix} 2 & 1 \\ 2 & 1 \end{pmatrix}\boldsymbol{x} = \boldsymbol{0}$ より $2x + y = 0$。固有ベクトル $t(1, -2)$

$A - \lambda E$ の2つの行は、固有値なら必ず比例します（$\det = 0$）。和 $5 + 2 = 7 = \mathrm{tr}\,A$、積 $10 = \det A$（定理 8.2）。

### 例題 8-2

$A = \begin{pmatrix} 1 & 2 & 0 \\ 0 & 3 & 0 \\ 2 & -4 & 2 \end{pmatrix}$ の固有値と固有ベクトルを求めよ。

**解答** 第3列で余因子展開すると

$$\varphi_A(\lambda) = \begin{vmatrix} \lambda - 1 & -2 & 0 \\ 0 & \lambda - 3 & 0 \\ -2 & 4 & \lambda - 2 \end{vmatrix} = (\lambda - 2)\begin{vmatrix} \lambda - 1 & -2 \\ 0 & \lambda - 3 \end{vmatrix} = (\lambda - 1)(\lambda - 2)(\lambda - 3)$$

- $\lambda = 1$: $y = 0$、$2x + z = 0$ より $t(1, 0, -2)$
- $\lambda = 2$: $x = y = 0$ より $t(0, 0, 1)$
- $\lambda = 3$: $x = y$、$z = -2y$ より $t(1, 1, -2)$

確かめ: $A(1, 1, -2) = (3, 3, -6)$。

## 対角化

> **定理 8.3** $A$ が対角化できる（$P^{-1}AP$ が対角行列になる正則な $P$ がある）$\iff$ $A$ は $n$ 個の1次独立な固有ベクトルを持つ。このとき $P$ の列は固有ベクトル、対角成分は固有値。

**証明** $P = (\boldsymbol{p}_1\ \cdots\ \boldsymbol{p}_n)$、$D = \mathrm{diag}(\lambda_1, \dots, \lambda_n)$ とすると、命題 2.1 から

$$AP = (A\boldsymbol{p}_1\ \cdots\ A\boldsymbol{p}_n), \qquad PD = (\lambda_1\boldsymbol{p}_1\ \cdots\ \lambda_n\boldsymbol{p}_n)$$

よって $AP = PD \iff$ すべての $j$ で $A\boldsymbol{p}_j = \lambda_j\boldsymbol{p}_j$。$P$ が正則 $\iff$ 列が1次独立（定理 4.5）。$AP = PD$ と $P^{-1}AP = D$ は同じなので、言いかえが終わります。∎

> **定理 8.4** ちがう固有値 $\lambda_1, \dots, \lambda_k$ に対する固有ベクトル $\boldsymbol{p}_1, \dots, \boldsymbol{p}_k$ は1次独立。

**証明** $k$ についての帰納法。$k = 1$ は $\boldsymbol{p}_1 \ne \boldsymbol{0}$ から。$k - 1$ 個まで正しいとして、$\sum_{i=1}^{k} c_i\boldsymbol{p}_i = \boldsymbol{0}$ とします。$A - \lambda_kE$ を掛けると $(A - \lambda_kE)\boldsymbol{p}_i = (\lambda_i - \lambda_k)\boldsymbol{p}_i$ なので

$$\sum_{i=1}^{k-1} c_i(\lambda_i - \lambda_k)\,\boldsymbol{p}_i = \boldsymbol{0}$$

帰納法の仮定から $c_i(\lambda_i - \lambda_k) = 0$、$\lambda_i \ne \lambda_k$ なので $c_i = 0$（$i < k$）。残る $c_k\boldsymbol{p}_k = \boldsymbol{0}$ から $c_k = 0$。∎

> **系 8.5** $n$ 次の $A$ の固有値が全部ちがえば、$A$ は対角化できる。

固有値が重なるときを調べます。$\varphi_A(\lambda) = \prod(\lambda - \lambda_i)^{m_i}$（$\lambda_i$ は全部ちがう）のとき、$m_i$ を**重複度**、$g_i = \dim W(\lambda_i)$ を**幾何的重複度**といいます。

> **定理 8.6** (1) $1 \le g_i \le m_i$　(2) $A$ が対角化できる $\iff$ すべての $i$ で $g_i = m_i$

**証明** (1) $W(\lambda_i)$ の基底 $\boldsymbol{p}_1, \dots, \boldsymbol{p}_g$ を $K^n$ の基底に延ばして $P$ を作ると、最初の $g$ 列で $A\boldsymbol{p}_j = \lambda_i\boldsymbol{p}_j$ なので

$$P^{-1}AP = \begin{pmatrix} \lambda_iE_g & * \\ O & C \end{pmatrix}, \qquad \varphi_A(\lambda) = (\lambda - \lambda_i)^{g}\,\varphi_C(\lambda)$$

（定理 8.2 (3) と、この形の行列式は第1列から順に展開できる）。よって $g \le m_i$。
(2) 各 $W(\lambda_i)$ の基底を全部並べると、定理 8.4 と同じ議論で1次独立です（$\sum_i \boldsymbol{w}_i = \boldsymbol{0}$、$\boldsymbol{w}_i \in W(\lambda_i)$ なら、0 でない $\boldsymbol{w}_i$ はちがう固有値の固有ベクトルなので全部 $\boldsymbol{0}$）。その個数は $\sum g_i \le \sum m_i = n$ で、$n$ 個になる $\iff$ すべて $g_i = m_i$。定理 8.3 で終わり。∎

### 対角化できない例

$A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$: $\varphi_A = (\lambda - 1)^2$ で $m = 2$。$A - E = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ のランクは 1 なので $g = 2 - 1 = 1 < 2$。対角化できません。

### 例題 8-3

$A = \begin{pmatrix} 4 & 1 \\ 2 & 3 \end{pmatrix}$ を対角化し、$A^n$ を求めよ。

**解答** 例題 8-1 から $P = \begin{pmatrix} 1 & 1 \\ 1 & -2 \end{pmatrix}$、$P^{-1}AP = D = \mathrm{diag}(5, 2)$。$A = PDP^{-1}$ なので

$$A^n = (PDP^{-1})(PDP^{-1})\cdots(PDP^{-1}) = PD^nP^{-1}$$

（間の $P^{-1}P = E$ が消える）。

$$A^n = \begin{pmatrix} 1 & 1 \\ 1 & -2 \end{pmatrix}\begin{pmatrix} 5^n & 0 \\ 0 & 2^n \end{pmatrix}\frac{1}{3}\begin{pmatrix} 2 & 1 \\ 1 & -1 \end{pmatrix} = \frac{1}{3}\begin{pmatrix} 2 \cdot 5^n + 2^n & 5^n - 2^n \\ 2 \cdot 5^n - 2^{n+1} & 5^n + 2^{n+1} \end{pmatrix}$$

$n = 1$ で $A$ に戻ります。連立漸化式 $a_{n+1} = 4a_n + b_n$、$b_{n+1} = 2a_n + 3b_n$ は $(a_n, b_n) = A^{n-1}(a_1, b_1)$ なので、この式で一般項が求まります。

## ケーリー・ハミルトンの定理

> **定理 8.7** $\varphi_A(A) = O$。

**証明** $B(\lambda) = \lambda E - A$ の余因子行列 $\tilde{B}(\lambda)$ の成分は $(n - 1)$ 次の行列式なので、$\lambda$ について $n - 1$ 次以下です。行列を係数にして $\tilde{B}(\lambda) = \lambda^{n-1}B_{n-1} + \cdots + \lambda B_1 + B_0$ と書き、$\varphi_A(\lambda) = \lambda^n + c_{n-1}\lambda^{n-1} + \cdots + c_0$ とします。定理 5.6 から

$$(\lambda E - A)\big(\lambda^{n-1}B_{n-1} + \cdots + B_0\big) = \varphi_A(\lambda)E$$

$\lambda$ の各次数の係数を比べると

$$B_{n-1} = E, \quad B_{k-1} - AB_k = c_kE \ (1 \le k \le n - 1), \quad -AB_0 = c_0E$$

$\lambda^k$ の式に左から $A^k$ を掛けて全部足すと、左辺は $A^nB_{n-1} + \sum_k(A^kB_{k-1} - A^{k+1}B_k) - AB_0$ で打ち消し合って $O$、右辺は $A^n + c_{n-1}A^{n-1} + \cdots + c_0E = \varphi_A(A)$。∎

（$\lambda$ に行列 $A$ を「代入」して $\det(AE - A) = 0$ とするのは誤りです。係数を比べてから $A$ を入れるのが正しい手順です。）

## ジョルダン標準形の入口

対角化できない行列も、それに近い形にはできます。2次で見ます。

> **定理 8.8** 2次の $A$ が対角化できないなら、$\varphi_A(\lambda) = (\lambda - \alpha)^2$ で、ある正則な $P$ で $P^{-1}AP = \begin{pmatrix} \alpha & 1 \\ 0 & \alpha \end{pmatrix}$ になる。

**証明** 固有値が2つあれば系 8.5 で対角化できるので、重解 $\alpha$ です。$N = A - \alpha E$ とおくと、定理 8.7 から $N^2 = \varphi_A(A) = O$。対角化できないので $N \ne O$（$N = O$ なら $A = \alpha E$）。$N\boldsymbol{v} \ne \boldsymbol{0}$ となる $\boldsymbol{v}$ をとり $\boldsymbol{w} = N\boldsymbol{v}$ とすると、$N\boldsymbol{w} = N^2\boldsymbol{v} = \boldsymbol{0}$ なので

$$A\boldsymbol{w} = \alpha\boldsymbol{w}, \qquad A\boldsymbol{v} = \alpha\boldsymbol{v} + \boldsymbol{w}$$

$\boldsymbol{w}$、$\boldsymbol{v}$ は1次独立です（$a\boldsymbol{w} + b\boldsymbol{v} = \boldsymbol{0}$ に $N$ を掛けて $b\boldsymbol{w} = \boldsymbol{0}$、$b = 0$、すると $a = 0$）。$P = (\boldsymbol{w}\ \boldsymbol{v})$ で、表現行列の第 $j$ 列は $A$ で写したものの座標（定理 7.1）なので、上の形になります。∎

一般に、どんな正方行列も $\mathbb{C}$ 上で $J(\alpha, k) = \alpha E_k + N_k$（$N_k$ は対角のすぐ上が 1 で残りが 0）を対角に並べた**ジョルダン標準形**に相似です（証明は一般固有空間 $\mathrm{Ker}(A - \alpha E)^{m}$ への分解を使う）。$J^n$ は二項定理で計算できます。2次なら $N^2 = O$ なので

$$\begin{pmatrix} \alpha & 1 \\ 0 & \alpha \end{pmatrix}^n = (\alpha E + N)^n = \alpha^nE + n\alpha^{n-1}N = \begin{pmatrix} \alpha^n & n\alpha^{n-1} \\ 0 & \alpha^n \end{pmatrix}$$

## 練習問題

1. $\begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ の固有値と固有ベクトルを求めよ。
2. $\begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$ を対角化せよ。
3. 3次の $A$ の固有値が $1, 2, 4$ のとき、$\det A$ と $\mathrm{tr}\,A$ を求めよ。
4. （証明）$A$ が正則 $\iff$ 0 が $A$ の固有値でない、を示せ。
5. （証明）$\lambda$ が $A$ の固有値なら、$\lambda^k$ は $A^k$ の固有値で、$A$ が正則なら $1/\lambda$ は $A^{-1}$ の固有値であることを示せ。
6. $A = \begin{pmatrix} 3 & 1 \\ -1 & 1 \end{pmatrix}$ の $A^n$ を求めよ。

## 練習問題の答え

1. $\varphi = (\lambda - 1)^2 - 4 = (\lambda - 3)(\lambda + 1)$。$\lambda = 3$: $t(1, 1)$、$\lambda = -1$: $t(1, -1)$
2. 固有値は対角成分の $2, 3$（三角行列の行列式は対角成分の積）。$\lambda = 2$: $(1, 0)$、$\lambda = 3$: $(1, 1)$。$P = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$、$P^{-1}AP = \mathrm{diag}(2, 3)$
3. 定理 8.2 から $\det A = 8$、$\mathrm{tr}\,A = 7$
4. 0 が固有値 $\iff \det(0E - A) = (-1)^n\det A = 0 \iff$ 正則でない（定理 5.4 (7)）
5. $A\boldsymbol{x} = \lambda\boldsymbol{x}$ なら $A^k\boldsymbol{x} = A^{k-1}(\lambda\boldsymbol{x}) = \cdots = \lambda^k\boldsymbol{x}$。正則なら 4 から $\lambda \ne 0$ で、$\boldsymbol{x} = A^{-1}A\boldsymbol{x} = \lambda A^{-1}\boldsymbol{x}$ より $A^{-1}\boldsymbol{x} = \frac{1}{\lambda}\boldsymbol{x}$
6. $\varphi = \lambda^2 - 4\lambda + 4 = (\lambda - 2)^2$。$N = A - 2E = \begin{pmatrix} 1 & 1 \\ -1 & -1 \end{pmatrix}$ で $N^2 = O$。$2E$ と $N$ は交換できるので二項定理で $A^n = 2^nE + n2^{n-1}N = 2^{n-1}\begin{pmatrix} 2 + n & n \\ -n & 2 - n \end{pmatrix}$
