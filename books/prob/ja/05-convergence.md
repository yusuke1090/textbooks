# 5. 確率変数の収束

極限定理は「どの意味で収束するか」を決めてから述べます。ここでは4つの収束とその関係を導きます。

## 4つの収束

**定義** 確率変数 $X_n$、$X$ について
- **概収束**: $P(X_n \to X) = 1$
- **確率収束**: どの $\varepsilon > 0$ でも $P(\lvert X_n - X\rvert > \varepsilon) \to 0$
- **$L^p$ 収束**: $E\lvert X_n - X\rvert^p \to 0$
- **分布収束**: $F$ の連続点 $x$ のすべてで $F_n(x) \to F(x)$（$F_n$、$F$ は分布関数）

分布収束は分布だけの話で、$X_n$ が別々の確率空間にあってもかまいません。連続点に限るのは、$X_n = \frac{1}{n}$、$X = 0$ でも $F_n(0) = 0 \not\to 1 = F(0)$ となるからです。

> **定理 5.1** (1) 概収束 ⇒ 確率収束　(2) $L^p$ 収束 ⇒ 確率収束　(3) 確率収束 ⇒ 概収束する部分列がある　(4) 確率収束 ⇒ 分布収束

**証明** (1) $1_{\{\lvert X_n - X\rvert > \varepsilon\}} \to 0$ a.s. に有界収束定理。(2) マルコフの不等式 $P(\lvert X_n - X\rvert > \varepsilon) \le \varepsilon^{-p}E\lvert X_n - X\rvert^p$。(3) $P(\lvert X_{n_k} - X\rvert > 2^{-k}) < 2^{-k}$ となる $n_k$ をとると、ボレル・カンテリ I から a.s. で十分大きい $k$ では $\lvert X_{n_k} - X\rvert \le 2^{-k}$。(4) $\varepsilon > 0$ について

$$F(x - \varepsilon) - P(\lvert X_n - X\rvert > \varepsilon) \le F_n(x) \le F(x + \varepsilon) + P(\lvert X_n - X\rvert > \varepsilon)$$

（$X_n \le x$ なら $X \le x + \varepsilon$ か $\lvert X_n - X\rvert > \varepsilon$。下も同じ）。$n \to \infty$ のあと $\varepsilon \to 0$ とすると、$x$ が連続点なら $F_n(x) \to F(x)$。∎

逆はどれも成り立ちません。測度論 例 9-1 の関数列は $L^p$ と確率では収束しますが、概収束しません。$n1_{(0, 1/n)}$ は概収束しますが $L^1$ 収束しません。$X$ を標準正規分布、$X_n = -X$ とすると、分布はすべて同じで分布収束しますが、$P(\lvert X_n - X\rvert > \varepsilon) = P(2\lvert X\rvert > \varepsilon)$ は $0$ になりません。

## 分布収束の言いかえ

> **定理 5.2**（スコロホッドの表現）$X_n \to X$ が分布収束なら、$((0, 1), \mathcal{B}, \lambda)$ の上に、$Y_n$ と $X_n$、$Y$ と $X$ が同じ分布で $Y_n \to Y$ a.s. となるものがある。

**証明** $U(u) = u$ とし、$Y_n = F_n^{-1}(U)$、$Y = F^{-1}(U)$（定理 2.2）。$F^{-1}$ が連続な $u$ で $F_n^{-1}(u) \to F^{-1}(u)$ を示します。単調関数の不連続点は可算個なので、これで a.s. です。

$\varepsilon > 0$ について、$F$ の連続点 $x$ を $F^{-1}(u) - \varepsilon < x < F^{-1}(u)$ にとると（連続点は稠密）、定理 2.2 の証明の同値から $F(x) < u$。$n$ が大きければ $F_n(x) < u$ なので $F_n^{-1}(u) > x$。よって $\liminf F_n^{-1}(u) \ge F^{-1}(u) - \varepsilon$。

上からは、$u < u' < 1$ と連続点 $y$ を $F^{-1}(u') < y < F^{-1}(u') + \varepsilon$ にとると $F(y) \ge u' > u$。$n$ が大きければ $F_n(y) > u$ なので $F_n^{-1}(u) \le y$。よって $\limsup F_n^{-1}(u) \le F^{-1}(u') + \varepsilon$。$u' \downarrow u$ で、$F^{-1}$ が $u$ で連続なら $\limsup F_n^{-1}(u) \le F^{-1}(u)$。∎

> **定理 5.3** $X_n \to X$ が分布収束 $\iff$ 有界連続な $g$ のすべてで $E[g(X_n)] \to E[g(X)]$。

**証明** ⇒: 定理 5.2 の $Y_n \to Y$ a.s. で $g(Y_n) \to g(Y)$、有界収束定理から $E[g(Y_n)] \to E[g(Y)]$。期待値は分布だけで決まります。⇐: $F$ の連続点 $x$ と $\varepsilon > 0$ について、$(-\infty, x]$ で $1$、$[x + \varepsilon, \infty)$ で $0$、間は1次の連続関数 $g$ をとると

$$\limsup F_n(x) \le \lim E[g(X_n)] = E[g(X)] \le F(x + \varepsilon)$$

同じく $(-\infty, x - \varepsilon]$ で $1$、$[x, \infty)$ で $0$ のものから $\liminf F_n(x) \ge F(x - \varepsilon)$。$\varepsilon \to 0$。∎

> **系 5.4**（連続写像定理）$h$ が連続で $X_n \to X$ が分布収束なら、$h(X_n) \to h(X)$ も分布収束。

**証明** $g$ が有界連続なら $g \circ h$ も有界連続。∎

> **定理 5.5**（スルツキーの定理）$X_n \to X$ が分布収束、$Y_n \to c$（定数）が確率収束なら、$X_n + Y_n \to X + c$、$X_nY_n \to cX$ が分布収束。

**証明** 和を示します。$x - c$ を $F_X$ の連続点、$\varepsilon > 0$ を $x - c \pm \varepsilon$ も連続点にとると

$$P(X_n + Y_n \le x) \le P(X_n \le x - c + \varepsilon) + P(\lvert Y_n - c\rvert > \varepsilon)$$

$$P(X_n + Y_n \le x) \ge P(X_n \le x - c - \varepsilon) - P(\lvert Y_n - c\rvert > \varepsilon)$$

$n \to \infty$、$\varepsilon \to 0$ で $F_X(x - c) = P(X + c \le x)$ に収束します。積は練習問題。∎

## 一様可積分性

**定義** $\{X_n\}$ が**一様可積分**とは $\lim_{M \to \infty}\sup_n E[\lvert X_n\rvert; \lvert X_n\rvert > M] = 0$。

ある $p > 1$ で $\sup_n E\lvert X_n\rvert^p < \infty$ なら一様可積分です。$E[\lvert X_n\rvert; \lvert X_n\rvert > M] \le \frac{E\lvert X_n\rvert^p}{M^{p-1}}$ だからです。

> **定理 5.6**（ヴィタリの収束定理）$X_n \to X$ が確率収束で $\{X_n\}$ が一様可積分なら、$X \in L^1$ で $E\lvert X_n - X\rvert \to 0$。

**証明** 一様可積分なら $E\lvert X_n\rvert \le M + E[\lvert X_n\rvert; \lvert X_n\rvert > M]$ は有界。概収束する部分列（定理 5.1）とファトゥの補題で $E\lvert X\rvert \le \sup_n E\lvert X_n\rvert < \infty$。$\phi_M(x) = \max(-M, \min(x, M))$ とすると

$$E\lvert X_n - X\rvert \le E\lvert X_n - \phi_M(X_n)\rvert + E\lvert\phi_M(X_n) - \phi_M(X)\rvert + E\lvert\phi_M(X) - X\rvert$$

1項目は $E[\lvert X_n\rvert; \lvert X_n\rvert > M]$ 以下で、$M$ を大きくすれば $n$ によらず小さい。3項目も優収束定理で小さい。2項目は $\lvert\phi_M(x) - \phi_M(y)\rvert \le \min(\lvert x - y\rvert, 2M)$ から $\varepsilon + 2MP(\lvert X_n - X\rvert > \varepsilon)$ 以下で、$n \to \infty$ で $\varepsilon$ 以下。∎

## 練習問題

```quiz
Q: $X_n = \frac{1}{n}$、$X = 0$ のとき、$\lim_n F_n(0)$ はいくつですか。
A: 0
E: $F(0) = 1$ とは一致しませんが、$0$ は $F$ の不連続点なので、分布収束には反しません。

Q: $X_n$ が確率 $\frac{1}{n}$ で $n$、残りで $0$ のとき、$E[X_n]$ はいくつですか。
A: 1
E: $X_n \to 0$ は確率収束ですが、$L^1$ 収束しません（一様可積分でない）。

Q: $X_n \to Z$（標準正規）が分布収束、$Y_n \to 2$ が確率収束のとき、$\lim P(X_n + Y_n \le 2)$ はいくつですか。
A: 0.5 | 1/2

Q: $X_n$ が $\{\frac{1}{n}, \frac{2}{n}, \dots, 1\}$ の一様分布のとき、極限の分布関数の $x = 0.3$ での値はいくつですか。
A: 0.3

Q: $E[X_n^2] \le 4$ のとき、$E[\lvert X_n\rvert; \lvert X_n\rvert > 10]$ の上限（本文の不等式）はいくつですか。
A: 0.4
E: $\frac{4}{10}$。
```

```proof
Q: スルツキーの定理の積 $X_nY_n \to cX$ を示せ。
---
$X_nY_n = cX_n + (Y_n - c)X_n$。$cX_n \to cX$ は系 5.4。$(Y_n - c)X_n \to 0$ が確率収束することを示せば、和の場合から結論が出ます。$\eta > 0$ に対し、$\pm M$ を $F_X$ の連続点で $P(\lvert X\rvert > M) < \eta$ ととると、$n$ が大きければ $P(\lvert X_n\rvert > M) < 2\eta$。よって

$$P(\lvert(Y_n - c)X_n\rvert > \varepsilon) \le P(\lvert X_n\rvert > M) + P\Big(\lvert Y_n - c\rvert > \frac{\varepsilon}{M}\Big) < 3\eta$$

（$n$ が大きいとき）。
```

```proof
Q: 定数 $c$ への分布収束は、確率収束と同値であることを示せ。
---
確率収束 ⇒ 分布収束は定理 5.1。逆に、$X = c$ の分布関数は $c$ 以外で連続なので、$F_n(c - \varepsilon) \to 0$、$F_n(c + \varepsilon) \to 1$。よって $P(\lvert X_n - c\rvert > \varepsilon) \le F_n(c - \varepsilon) + 1 - F_n(c + \varepsilon) \to 0$。
```

```proof
Q: $\{X_n\}$ が一様可積分なら、「どの $\varepsilon > 0$ にも $\delta > 0$ があって、$P(A) < \delta \implies \sup_n E[\lvert X_n\rvert; A] < \varepsilon$」を示せ。
---
$E[\lvert X_n\rvert; A] \le MP(A) + E[\lvert X_n\rvert; \lvert X_n\rvert > M]$。$M$ を $\sup_n E[\lvert X_n\rvert; \lvert X_n\rvert > M] < \frac{\varepsilon}{2}$ にとり、$\delta = \frac{\varepsilon}{2M}$ とします。
```
