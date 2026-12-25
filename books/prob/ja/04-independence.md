# 4. 独立性

確率論を測度論から分けるのは、独立性の考えです。

## 定義とπ系の判定法

**定義** 事象 $A_1, \dots, A_n$ が**独立**とは、どの $I \subset \{1, \dots, n\}$ でも $P(\bigcap_{i \in I}A_i) = \prod_{i \in I}P(A_i)$ となること。σ加法族 $\mathcal{F}_1, \dots, \mathcal{F}_n$ が独立とは、どの $A_i \in \mathcal{F}_i$ を選んでも独立なこと。無限個の族は、どの有限個も独立なときに独立といいます。確率変数 $X_i$ が独立とは、$\sigma(X_i)$ が独立なことです。

> **定理 4.1** $\mathcal{P}_1, \dots, \mathcal{P}_n$ がπ系で、$\Omega \in \mathcal{P}_i$、どの $A_i \in \mathcal{P}_i$ でも $P(A_1 \cap \cdots \cap A_n) = \prod_i P(A_i)$ なら、$\sigma(\mathcal{P}_1), \dots, \sigma(\mathcal{P}_n)$ は独立。

**証明** $\Omega \in \mathcal{P}_i$ なので、一部の $A_i$ を $\Omega$ にすれば部分族の積の公式も出ます。$A_2, \dots, A_n$ を止め、$C = A_2 \cap \cdots \cap A_n$ として

$$\mathcal{D} = \{A \in \mathcal{F} \mid P(A \cap C) = P(A)P(C)\}$$

は $\mathcal{P}_1$ を含むλ系です（$B \supset A$ なら $P((B \setminus A) \cap C) = (P(B) - P(A))P(C)$、増加列は連続性）。π-λ定理（測度論 定理 1.5）で $\mathcal{D} \supset \sigma(\mathcal{P}_1)$。$\mathcal{P}_1$ を $\sigma(\mathcal{P}_1)$（π系）に置きかえて、次は2番目の座標で同じことをくり返します。∎

> **系 4.2** $X_1, \dots, X_n$ が独立 $\iff$ $P(X_1 \le x_1, \dots, X_n \le x_n) = \prod_i P(X_i \le x_i)$（すべての $x_i$）$\iff$ 同時分布が周辺分布の直積 $P_{X_1} \times \cdots \times P_{X_n}$。

**証明** $\{X_i \le x\}$ の全体に $\Omega$ を加えたものはπ系で $\sigma(X_i)$ を生成するので、定理 4.1。直積測度は長方形での値で決まります（測度論 定理 8.3）。∎

同じ考えで、独立な族を**交わらない組に分けると、組ごとのσ加法族も独立**です（各組の有限個の共通部分の全体がπ系）。たとえば $X_1, X_2, X_3, X_4$ が独立なら $X_1 + X_2$ と $X_3X_4$ は独立。

> **定理 4.3** $X$、$Y$ が独立で積分可能なら、$XY$ も積分可能で $E[XY] = E[X]E[Y]$。

**証明** 系 4.2 から $P_{(X, Y)} = P_X \times P_Y$。トネリの定理で

$$E\lvert XY\rvert = \int\!\!\int\lvert x\rvert\lvert y\rvert\,dP_X\,dP_Y = E\lvert X\rvert\,E\lvert Y\rvert < \infty$$

$xy$ にフビニの定理を使えば同じ計算で $E[XY] = E[X]E[Y]$。∎

特に、独立なら $\mathrm{Cov}(X, Y) = 0$ で、$\mathrm{Var}(X + Y) = \mathrm{Var}\,X + \mathrm{Var}\,Y$。

## 独立な確率変数の存在

> **定理 4.4** $\mathbb{R}$ 上の確率分布 $\mu_1, \mu_2, \dots$ が与えられれば、$([0, 1], \mathcal{B}, \lambda)$ の上に独立な $X_1, X_2, \dots$ で $X_k$ の分布が $\mu_k$ のものがある。

**証明** 1章の例 1-2 の2進数の桁 $\xi_1, \xi_2, \dots$ は、$P(\xi_1 = a_1, \dots, \xi_n = a_n) = 2^{-n} = \prod P(\xi_i = a_i)$ から独立で、それぞれ公平なコインです。全単射 $\mathbb{N} \to \mathbb{N} \times \mathbb{N}$、$n \mapsto (k, j)$ で桁を無限個の組に分け

$$U_k = \sum_{j \ge 1}\xi_{n(k, j)}2^{-j}$$

とします。$U_k$ の桁は独立な公平なコインなので、2進区間 $[\frac{m}{2^j}, \frac{m+1}{2^j})$ に入る確率は $2^{-j}$。2進区間（と $\varnothing$）はπ系で $\mathcal{B}([0, 1])$ を生成するので、$U_k$ は一様分布（測度論 定理 2.3）。組は交わらないので $U_1, U_2, \dots$ は独立。$X_k = F_k^{-1}(U_k)$（定理 2.2）とします。∎

一般の確率空間の無限直積は、コルモゴロフの拡張定理で作れます。

## 和の分布

$X$、$Y$ が独立で密度 $f$、$g$ を持てば、$X + Y$ の密度は**たたみこみ** $f * g(z) = \int f(z - y)g(y)\,dy$ です。トネリの定理と $x = u - y$ の平行移動で

$$P(X + Y \le z) = \int\Big(\int_{-\infty}^{z - y}f(x)\,dx\Big)g(y)\,dy = \int_{-\infty}^{z}\Big(\int f(u - y)g(y)\,dy\Big)du$$

### 例 4-1

$X$、$Y$ が独立で密度 $e^{-x}$（$x > 0$）なら、$z > 0$ で $f * g(z) = \int_0^z e^{-(z - y)}e^{-y}dy = ze^{-z}$（ガンマ分布）。

## ボレル・カンテリの補題の後半

> **定理 4.5**（ボレル・カンテリの補題 II）$A_n$ が独立で $\sum P(A_n) = \infty$ なら $P(\limsup A_n) = 1$。

**証明** $\{A_n, \Omega\}$ はπ系なので、定理 4.1 から $\sigma(A_n)$ が独立で、$A_n^c$ も独立。$1 - x \le e^{-x}$ から

$$P\Big(\bigcap_{n=k}^{m}A_n^c\Big) = \prod_{n=k}^{m}(1 - P(A_n)) \le \exp\Big(-\sum_{n=k}^{m}P(A_n)\Big) \xrightarrow{m \to \infty} 0$$

よってどの $k$ でも $P(\bigcup_{n \ge k}A_n) = 1$ で、その減少列の極限 $\limsup A_n$ の確率も $1$。∎

前半（測度論 定理 2.2、$\sum P(A_n) < \infty \implies P(\limsup A_n) = 0$）と合わせ、独立な事象では $P(\limsup A_n)$ は $0$ か $1$ です。公平なコインを投げ続けると、「表が $r$ 回続く」はほとんど確実に無限回起こります（交わらない長さ $r$ の区間ごとに独立で、確率 $2^{-r}$）。

## コルモゴロフの0-1法則

**定義** $\mathcal{T} = \bigcap_n\sigma(X_n, X_{n+1}, \dots)$ を**末尾σ加法族**といいます。有限個の $X_n$ を変えても変わらない事象の全体で、$\{\sum X_n \text{ が収束}\}$、$\{\limsup\frac{X_1 + \cdots + X_n}{n} \le c\}$ などが入ります。

> **定理 4.6**（コルモゴロフの0-1法則）$X_1, X_2, \dots$ が独立なら、$A \in \mathcal{T}$ について $P(A) = 0$ または $1$。

**証明** 組に分ける考えで、$\sigma(X_1, \dots, X_n)$ と $\sigma(X_{n+1}, \dots)$ は独立。$\mathcal{T} \subset \sigma(X_{n+1}, \dots)$ なので、$\mathcal{T}$ はどの $\sigma(X_1, \dots, X_n)$ とも独立です。$\bigcup_n\sigma(X_1, \dots, X_n)$ はπ系で $\sigma(X_1, X_2, \dots)$ を生成するので、定理 4.1 から $\mathcal{T}$ は $\sigma(X_1, X_2, \dots) \supset \mathcal{T}$ と独立。よって $A \in \mathcal{T}$ は自分自身と独立で、$P(A) = P(A)^2$。∎

## 練習問題

```quiz
Q: $A$、$B$ が独立で $P(A) = 0.3$、$P(B) = 0.5$ のとき、$P(A \cap B)$ はいくつですか。
A: 0.15

Q: $X$、$Y$ が独立で $\mathrm{Var}\,X = 2$、$\mathrm{Var}\,Y = 3$ のとき、$\mathrm{Var}(X - Y)$ はいくつですか。
A: 5

Q: 例 4-1 の $X + Y$ の密度の $z = 1$ での値はいくつですか（小数第3位まで）。
A: 0.368 | 1/e

Q: サイコロを2回投げて、両方とも偶数になる確率はいくつですか。
A: 0.25 | 1/4

Q: $A_n$ が独立で $P(A_n) = \frac{1}{n}$ のとき、$P(\limsup A_n)$ はいくつですか。
A: 1
E: $\sum\frac{1}{n} = \infty$ なので定理 4.5。
```

```proof
Q: $A$、$B$ が独立なら $A$、$B^c$ も独立であることを示せ。
---
$P(A \cap B^c) = P(A) - P(A \cap B) = P(A) - P(A)P(B) = P(A)P(B^c)$。
```

```proof
Q: 2回のコイン投げで、$A$ =「1回目が表」、$B$ =「2回目が表」、$C$ =「2回が同じ」とする。$A$、$B$、$C$ はどの2つも独立だが、3つは独立でないことを示せ。
---
$P(A) = P(B) = P(C) = \frac{1}{2}$。$A \cap B = A \cap C = B \cap C = \{\text{表表}\}$ で確率 $\frac{1}{4}$ なので、どの2つも独立。しかし $P(A \cap B \cap C) = \frac{1}{4} \ne \frac{1}{8}$。
```

```proof
Q: $X_n$ が独立で、どれも $P(X_n > x) = e^{-x}$（$x \ge 0$）なら、$\displaystyle\limsup_n\frac{X_n}{\log n} = 1$ a.s. を示せ。
---
$P(X_n > c\log n) = n^{-c}$。$c > 1$ なら $\sum n^{-c} < \infty$ で、ボレル・カンテリ I から、a.s. で十分大きい $n$ では $X_n \le c\log n$、よって $\limsup\le c$。$c \downarrow 1$（可算個）で $\limsup \le 1$。$c = 1$ では $\sum n^{-1} = \infty$ で独立なので、定理 4.5 から $X_n > \log n$ が a.s. で無限回起こり、$\limsup \ge 1$。
```
