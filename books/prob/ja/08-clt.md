# 8. 中心極限定理

大数の法則は $\frac{S_n}{n} \to \mu$ でした。そのずれ $S_n - n\mu$ は $\sqrt{n}$ の大きさで、**分布は正規分布に近づきます**。特性関数で、各点収束を示せば十分です（定理 7.7）。

> **補題 8.1** 複素数 $z_k$、$w_k$ が $\lvert z_k\rvert, \lvert w_k\rvert \le 1$ なら
> $$\Big\lvert\prod_{k=1}^{n}z_k - \prod_{k=1}^{n}w_k\Big\rvert \le \sum_{k=1}^{n}\lvert z_k - w_k\rvert$$

**証明** $n$ についての帰納法。$\prod_{k=1}^{n}z_k - \prod_{k=1}^{n}w_k = z_1\big(\prod_{k \ge 2}z_k - \prod_{k \ge 2}w_k\big) + (z_1 - w_1)\prod_{k \ge 2}w_k$ で、$\lvert z_1\rvert, \lvert\prod w_k\rvert \le 1$。∎

## 同分布の場合

> **定理 8.2**（中心極限定理）$X_n$ が独立同分布で $E X_1 = \mu$、$\mathrm{Var}\,X_1 = \sigma^2 \in (0, \infty)$ なら
> $$\frac{S_n - n\mu}{\sigma\sqrt{n}} \to N(0, 1) \quad (\text{分布収束})$$

**証明** $\mu = 0$、$\sigma = 1$ としてよい。$\frac{S_n}{\sqrt{n}}$ の特性関数は $\varphi(\frac{t}{\sqrt{n}})^n$。7章の $(*)$ から

$$\Big\lvert\varphi\Big(\frac{t}{\sqrt{n}}\Big) - \Big(1 - \frac{t^2}{2n}\Big)\Big\rvert \le \frac{t^2}{n}E\Big[\min\Big(\frac{\lvert t\rvert\lvert X\rvert^3}{6\sqrt{n}},\ X^2\Big)\Big]$$

右辺の期待値の中身は $X^2$ で抑えられ、各点で $0$ に収束するので、優収束定理で $E[\cdots] \to 0$。$n \ge \frac{t^2}{2}$ なら $\lvert 1 - \frac{t^2}{2n}\rvert \le 1$ なので、補題 8.1 から

$$\Big\lvert\varphi\Big(\frac{t}{\sqrt{n}}\Big)^n - \Big(1 - \frac{t^2}{2n}\Big)^n\Big\rvert \le n \cdot \frac{t^2}{n}E[\cdots] \to 0$$

$(1 - \frac{t^2}{2n})^n \to e^{-t^2/2}$ なので、$\varphi(\frac{t}{\sqrt{n}})^n \to e^{-t^2/2}$。これは連続で $N(0, 1)$ の特性関数なので、定理 7.7 (2)。∎

証明で使ったのは2次の積率までです。極限の正規分布は、$X$ の分布の形を忘れ、平均と分散だけを残します。

## リンデベルグの条件

> **定理 8.3**（リンデベルグ・フェラーの定理）各 $n$ で $X_{n,1}, \dots, X_{n,k_n}$ が独立、$E X_{n,k} = 0$、$\sum_k E[X_{n,k}^2] = 1$ で、どの $\varepsilon > 0$ でも
> $$L_n(\varepsilon) = \sum_k E[X_{n,k}^2; \lvert X_{n,k}\rvert > \varepsilon] \to 0 \qquad (\text{リンデベルグの条件})$$
> なら、$S_n = \sum_k X_{n,k} \to N(0, 1)$（分布収束）。

**証明** $\sigma_{n,k}^2 = E[X_{n,k}^2]$、$\varphi_{n,k}$ を特性関数とします。まず $\sigma_{n,k}^2 \le \varepsilon^2 + L_n(\varepsilon)$ から $\max_k\sigma_{n,k}^2 \to 0$。7章の $(*)$ を $\lvert X\rvert \le \varepsilon$ と $> \varepsilon$ に分けて使うと

$$\Big\lvert\varphi_{n,k}(t) - \Big(1 - \frac{t^2\sigma_{n,k}^2}{2}\Big)\Big\rvert \le \frac{\lvert t\rvert^3\varepsilon}{6}\sigma_{n,k}^2 + t^2E[X_{n,k}^2; \lvert X_{n,k}\rvert > \varepsilon]$$

$k$ について足すと $\frac{\lvert t\rvert^3\varepsilon}{6} + t^2L_n(\varepsilon)$ 以下で、$n \to \infty$ のあと $\varepsilon \to 0$ として $0$ に収束します。$n$ が大きければ $\lvert 1 - \frac{t^2\sigma_{n,k}^2}{2}\rvert \le 1$ なので、補題 8.1 から

$$\Big\lvert\prod_k\varphi_{n,k}(t) - \prod_k\Big(1 - \frac{t^2\sigma_{n,k}^2}{2}\Big)\Big\rvert \to 0$$

最後に、$a \ge 0$ で $\lvert e^{-a} - (1 - a)\rvert \le \frac{a^2}{2}$ と補題 8.1 から

$$\Big\lvert e^{-t^2/2} - \prod_k\Big(1 - \frac{t^2\sigma_{n,k}^2}{2}\Big)\Big\rvert \le \sum_k\frac{t^4\sigma_{n,k}^4}{8} \le \frac{t^4}{8}\max_k\sigma_{n,k}^2 \to 0$$

（$e^{-t^2/2} = \prod_k e^{-t^2\sigma_{n,k}^2/2}$）。定理 7.7 (2) で結論。∎

ある $\delta > 0$ で $\sum_k E\lvert X_{n,k}\rvert^{2+\delta} \to 0$（**リャプノフの条件**）なら、$E[X^2; \lvert X\rvert > \varepsilon] \le \frac{E\lvert X\rvert^{2+\delta}}{\varepsilon^\delta}$ からリンデベルグの条件が成り立ちます。

### 例 8-1

成功確率が試行ごとにちがう独立なベルヌーイ $B_k$（確率 $p_k$）で、$s_n^2 = \sum_{k \le n}p_k(1 - p_k) \to \infty$ なら

$$\frac{\sum_{k \le n}(B_k - p_k)}{s_n} \to N(0, 1)$$

$X_{n,k} = \frac{B_k - p_k}{s_n}$ は $\lvert X_{n,k}\rvert \le \frac{1}{s_n} \to 0$ なので、$n$ が大きければ $\{\lvert X_{n,k}\rvert > \varepsilon\}$ は空で、$L_n(\varepsilon) = 0$。

## デルタ法

> **定理 8.4**（デルタ法）$\sqrt{n}(Y_n - \theta) \to N(0, \sigma^2)$（分布収束）で、$g$ が $\theta$ で微分可能なら
> $$\sqrt{n}(g(Y_n) - g(\theta)) \to N(0, g'(\theta)^2\sigma^2)$$

**証明** スルツキーの定理（積）で $Y_n - \theta = \frac{1}{\sqrt{n}} \cdot \sqrt{n}(Y_n - \theta) \to 0$、よって確率収束（5章の練習問題）。$h(y) = \frac{g(y) - g(\theta)}{y - \theta}$（$y \ne \theta$）、$h(\theta) = g'(\theta)$ は $\theta$ で連続なので、$\delta$ を選べば $P(\lvert h(Y_n) - g'(\theta)\rvert > \varepsilon) \le P(\lvert Y_n - \theta\rvert > \delta) \to 0$。

$$\sqrt{n}(g(Y_n) - g(\theta)) = h(Y_n) \cdot \sqrt{n}(Y_n - \theta)$$

にスルツキーの定理を使います。∎

統計の教科書の、推定量の近似分布はこの形です。

## 練習問題

```quiz
Q: 公平なコインを $100$ 回投げたときの表の数 $S$ の標準偏差はいくつですか。
A: 5
E: $\sqrt{100 \times \frac{1}{4}}$。

Q: 公平なコインを $10000$ 回投げるとき、表の割合が $0.49$ から $0.51$ に入る確率は、中心極限定理でおよそいくつですか（小数第2位まで）。
A: 0.95
E: 標準偏差は $\frac{0.5}{100} = 0.005$ なので $P(\lvert Z\rvert \le 2) \approx 0.954$。

Q: $\sqrt{n}(\bar{X}_n - 2) \to N(0, 1)$ のとき、$\sqrt{n}(\bar{X}_n^2 - 4)$ の極限の正規分布の分散はいくつですか。
A: 16
E: $g(x) = x^2$、$g'(2)^2 = 16$。

Q: 独立同分布で $\mathrm{Var}\,X_1 = 4$ のとき、$\frac{S_n - n\mu}{\sqrt{n}}$ の極限の正規分布の分散はいくつですか。
A: 4

Q: $X_i = \pm 1$（確率 $\frac{1}{2}$ ずつ）のとき、$\lim_n\cos(\frac{1}{\sqrt{n}})^n$ はいくつですか（小数第3位まで）。
A: 0.607
E: $\frac{S_n}{\sqrt{n}}$ の特性関数の $t = 1$ での値で、$e^{-1/2}$ に収束します。
```

```proof
Q: $e^{-n}\sum_{k=0}^{n}\frac{n^k}{k!} \to \frac{1}{2}$ を示せ。
---
パラメータ $1$ のポアソン分布の独立な $n$ 個の和 $N_n$ は、特性関数の積からパラメータ $n$ のポアソン分布で、左辺は $P(N_n \le n)$。平均と分散は $1$ なので、中心極限定理から

$$P(N_n \le n) = P\Big(\frac{N_n - n}{\sqrt{n}} \le 0\Big) \to \Phi(0) = \frac{1}{2}$$

（$0$ は $\Phi$ の連続点）。
```

```proof
Q: $X_n$ が独立同分布で $E X_1 = 0$、$E[X_1^2] = 1$ なら、$\frac{S_n}{\sqrt{n}}$ は確率収束しないことを示せ。
---
確率収束するなら $\frac{S_{2n}}{\sqrt{2n}} - \frac{S_n}{\sqrt{n}} \to 0$（確率収束）。一方

$$\frac{S_{2n}}{\sqrt{2n}} - \frac{S_n}{\sqrt{n}} = \Big(\frac{1}{\sqrt{2}} - 1\Big)\frac{S_n}{\sqrt{n}} + \frac{1}{\sqrt{2}} \cdot \frac{S_{2n} - S_n}{\sqrt{n}}$$

の2項は独立で、それぞれ $N(0, (\frac{1}{\sqrt{2}} - 1)^2)$、$N(0, \frac{1}{2})$ に分布収束します。特性関数の積から、和は $N(0, 2 - \sqrt{2})$ に分布収束し、$0$ ではありません。
```

```proof
Q: $X_i$ が独立同分布のベルヌーイ（確率 $p \in (0, 1)$）、$\hat{p} = \frac{S_n}{n}$ とする。$\sqrt{n}(\hat{p}(1 - \hat{p}) - p(1 - p))$ の極限分布を求めよ。
---
中心極限定理で $\sqrt{n}(\hat{p} - p) \to N(0, p(1 - p))$。$g(x) = x(1 - x)$、$g'(p) = 1 - 2p$ でデルタ法を使うと、$N(0, (1 - 2p)^2p(1 - p))$。$p = \frac{1}{2}$ では分散 $0$ で、定数 $0$ に分布収束します（もっと速い $n$ の尺度が要る）。
```
