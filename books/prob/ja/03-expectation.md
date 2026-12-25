# 3. 期待値

## 期待値と分布

**定義** $X \ge 0$ または $X \in L^1(P)$ のとき、$E[X] = \int X\,dP$ を**期待値**といいます。$E[X; A] = E[X1_A]$ とも書きます。

像測度の変数変換（測度論 定理 6.7）と密度（測度論 定理 6.8）から、期待値は分布だけで計算できます。

$$E[g(X)] = \int g\,dP_X = \begin{cases}\sum_k g(x_k)P(X = x_k) & \text{（離散）}\\[4pt] \int g(x)f(x)\,dx & \text{（密度 } f\text{）}\end{cases}$$

$X \in L^2$ のとき**分散** $\mathrm{Var}\,X = E[(X - E X)^2] = E[X^2] - (E X)^2$。確率測度では $L^2 \subset L^1$ です（測度論 9章の練習問題）。

> **命題 3.1** $X \ge 0$ なら $E[X] = \int_0^\infty P(X > t)\,dt$。$X$ が 0 以上の整数値なら $E[X] = \sum_{n \ge 1}P(X \ge n)$。

**証明** 前半は測度論 系 8.6。後半は $t \in [n - 1, n)$ で $P(X > t) = P(X \ge n)$。∎

### 例 3-1

成功確率 $p$ の試行を、成功するまでくり返す回数 $X$（幾何分布）は $P(X \ge n) = (1 - p)^{n-1}$ なので、$E[X] = \sum_{n \ge 1}(1 - p)^{n-1} = \frac{1}{p}$。

## 不等式

> **定理 3.2** (1)（マルコフ）$t > 0$ なら $P(\lvert X\rvert \ge t) \le \frac{E\lvert X\rvert}{t}$
> (2)（チェビシェフ）$X \in L^2$、$t > 0$ なら $P(\lvert X - E X\rvert \ge t) \le \frac{\mathrm{Var}\,X}{t^2}$

**証明** (1) は測度論 命題 6.4。(2) は (1) を $(X - E X)^2$ と $t^2$ に使います。∎

> **定理 3.3**（イェンセンの不等式）$\varphi: \mathbb{R} \to \mathbb{R}$ が凸、$X$ と $\varphi(X)$ が積分可能なら $\varphi(E X) \le E\varphi(X)$。

**証明** 凸関数は各点で右微分 $c = \varphi'_+(m)$ を持ち、$m = E X$ での支持直線 $\varphi(x) \ge \varphi(m) + c(x - m)$ が成り立ちます。$x = X$ として期待値をとると $E\varphi(X) \ge \varphi(m)$。∎

$\varphi(x) = \lvert x\rvert$ で $\lvert E X\rvert \le E\lvert X\rvert$、$\varphi(x) = x^2$ で $(E X)^2 \le E[X^2]$、$\varphi(x) = \lvert x\rvert^{r/p}$ で $\lVert X\rVert_p \le \lVert X\rVert_r$（$p \le r$）。

コーシー・シュワルツ（測度論 定理 9.1）から $\lvert\mathrm{Cov}(X, Y)\rvert \le \sqrt{\mathrm{Var}\,X\,\mathrm{Var}\,Y}$。ここで $\mathrm{Cov}(X, Y) = E[(X - E X)(Y - E Y)]$ で、**相関係数** $\rho = \frac{\mathrm{Cov}(X, Y)}{\sqrt{\mathrm{Var}\,X\,\mathrm{Var}\,Y}}$ は $-1 \le \rho \le 1$。

## 積率母関数

**定義** $M(t) = E[e^{tX}]$ を**積率母関数**といいます。

> **定理 3.4** ある $\delta > 0$ で $\lvert t\rvert < \delta$ なら $M(t) < \infty$ とする。このとき $X$ のすべての積率は有限で、$\lvert t\rvert < \delta$ で
> $$M(t) = \sum_{k=0}^{\infty}\frac{t^k}{k!}E[X^k], \qquad M^{(k)}(0) = E[X^k]$$

**証明** $e^{\lvert tx\rvert} \le e^{tx} + e^{-tx}$ なので、$\lvert t\rvert < \delta$ で $E[e^{\lvert tX\rvert}] < \infty$。$\sum_k\frac{\lvert tX\rvert^k}{k!} = e^{\lvert tX\rvert}$ は積分可能なので、項別積分（測度論 系 7.4）で $M(t) = \sum_k\frac{t^k}{k!}E[X^k]$。各項から $E\lvert X\rvert^k \le \frac{k!}{\lvert t\rvert^k}E[e^{\lvert tX\rvert}] < \infty$。$\lvert t\rvert < \delta$ で収束するべき級数なので、項別に微分できて $M^{(k)}(0) = E[X^k]$。∎

### 例 3-2

- ポアソン分布 $P(X = n) = e^{-\lambda}\frac{\lambda^n}{n!}$: $M(t) = \sum_n e^{-\lambda}\frac{(\lambda e^t)^n}{n!} = e^{\lambda(e^t - 1)}$。$M'(0) = \lambda$、$M''(0) = \lambda^2 + \lambda$ から $E X = \mathrm{Var}\,X = \lambda$
- 標準正規分布: 平方完成 $tx - \frac{x^2}{2} = -\frac{(x - t)^2}{2} + \frac{t^2}{2}$ から $M(t) = e^{t^2/2} = \sum_k\frac{t^{2k}}{2^kk!}$。係数を比べて $E[X^{2k}] = \frac{(2k)!}{2^kk!}$、奇数次は $0$。$E[X^4] = 3$

## 練習問題

```quiz
Q: 密度 $2e^{-2x}$（$x > 0$）の指数分布の期待値はいくつですか。
A: 0.5 | 1/2
E: 命題 3.1 で $\int_0^\infty e^{-2t}dt$。

Q: パラメータ $3$ のポアソン分布の分散はいくつですか。
A: 3

Q: 標準正規分布で $E[X^4]$ はいくつですか。
A: 3

Q: チェビシェフの不等式で、$P(\lvert X - \mu\rvert \ge 2\sigma)$ の上限はいくつですか。
A: 0.25 | 1/4

Q: 成功確率 $0.25$ の幾何分布の期待値はいくつですか。
A: 4
```

```proof
Q: $X \in L^2$ について、$\mathrm{Var}\,X = 0$ と「$X$ は a.s. で定数」が同値であることを示せ。
---
$X = c$ a.s. なら $E X = c$ で $\mathrm{Var}\,X = 0$。逆に $E[(X - E X)^2] = 0$ なら、測度論 命題 6.4 (2) から $(X - E X)^2 = 0$ a.s.、つまり $X = E X$ a.s.。
```

```proof
Q: $X \ge 0$、$0 < E[X^2] < \infty$ なら $P(X > 0) \ge \frac{(E X)^2}{E[X^2]}$ を示せ。
---
$X = X1_{\{X > 0\}}$ にコーシー・シュワルツを使うと

$$E X = E[X1_{\{X > 0\}}] \le \sqrt{E[X^2]}\sqrt{P(X > 0)}$$

両辺を2乗して $E[X^2]$ で割ります。
```

```proof
Q: $X$ が積分可能なら $\lim_{t \to \infty}tP(\lvert X\rvert > t) = 0$ を示せ。逆は成り立つか。
---
$tP(\lvert X\rvert > t) \le E[\lvert X\rvert; \lvert X\rvert > t]$。$\lvert X\rvert1_{\{\lvert X\rvert > t\}} \to 0$（$\lvert X\rvert < \infty$ a.s.）で $\lvert X\rvert$ で抑えられるので、優収束定理から $0$ に収束します。逆は成り立ちません。$P(X > t) = \frac{1}{t\log t}$（$t \ge e$）とすると $tP(X > t) \to 0$ ですが、命題 3.1 から $E X \ge \int_e^\infty\frac{dt}{t\log t} = \infty$。
```
