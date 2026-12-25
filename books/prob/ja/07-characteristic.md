# 7. 特性関数

分布を、フーリエ変換で関数に写します。独立な和が**積**になり、分布収束が**各点収束**になるので、中心極限定理の道具になります。

## 定義と例

**定義** $\varphi_X(t) = E[e^{itX}] = E[\cos tX] + iE[\sin tX]$（$t \in \mathbb{R}$）を**特性関数**といいます。複素数値の積分は、実部と虚部それぞれの積分です。

被積分関数の絶対値は $1$ なので、どの分布にもあります。性質は次のとおり。

- $\varphi(0) = 1$、$\lvert\varphi(t)\rvert \le 1$、$\varphi(-t) = \overline{\varphi(t)}$
- 一様連続: $\lvert\varphi(t + h) - \varphi(t)\rvert \le E\lvert e^{ihX} - 1\rvert \to 0$（$h \to 0$、優収束定理）
- $\varphi_{aX + b}(t) = e^{itb}\varphi_X(at)$
- $X$、$Y$ が独立なら $\varphi_{X + Y} = \varphi_X\varphi_Y$（定理 4.3 を実部と虚部に使う）

### 例 7-1

- $P(X = \pm 1) = \frac{1}{2}$: $\varphi(t) = \cos t$
- ポアソン分布: $\varphi(t) = \sum_n e^{-\lambda}\frac{(\lambda e^{it})^n}{n!} = e^{\lambda(e^{it} - 1)}$
- $(-1, 1)$ の一様分布: $\varphi(t) = \frac{1}{2}\int_{-1}^{1}\cos tx\,dx = \frac{\sin t}{t}$
- 密度 $e^{-x}$（$x > 0$）: $\varphi(t) = \int_0^\infty e^{(it - 1)x}dx = \frac{1}{1 - it}$

### 例 7-2

標準正規分布の密度を $\phi(x) = \frac{1}{\sqrt{2\pi}}e^{-x^2/2}$ とします。奇関数の部分は消えるので $\varphi(t) = \int\cos(tx)\phi(x)\,dx$。$\lvert x\sin tx\,\phi(x)\rvert \le \lvert x\rvert\phi(x)$ は積分可能なので、積分記号の下で微分でき（測度論 定理 7.5）、$\phi'(x) = -x\phi(x)$ で部分積分すると

$$\varphi'(t) = -\int x\sin(tx)\phi(x)\,dx = \int\sin(tx)\phi'(x)\,dx = -t\int\cos(tx)\phi(x)\,dx = -t\varphi(t)$$

$\varphi(0) = 1$ から $\varphi(t) = e^{-t^2/2}$。$N(\mu, \sigma^2)$ なら $e^{i\mu t - \sigma^2t^2/2}$。

## 積率とテイラー展開

> **定理 7.1** $E\lvert X\rvert^n < \infty$ なら $\varphi$ は $C^n$ 級で、$\varphi^{(k)}(0) = i^kE[X^k]$（$k \le n$）。

**証明** $\lvert\frac{\partial^k}{\partial t^k}e^{itx}\rvert = \lvert x\rvert^k$ は積分可能なので、測度論 定理 7.5 を $k$ 回使います。連続性は優収束定理。∎

> **補題 7.2** 実数 $x$ と $n \ge 1$ について
> $$\Big\lvert e^{ix} - \sum_{k=0}^{n}\frac{(ix)^k}{k!}\Big\rvert \le \min\Big(\frac{\lvert x\rvert^{n+1}}{(n + 1)!},\ \frac{2\lvert x\rvert^n}{n!}\Big)$$

**証明** 左辺の中身を $R_n(x)$ とします。部分積分で $n$ についての帰納法から

$$R_n(x) = \frac{i^{n+1}}{n!}\int_0^x(x - s)^ne^{is}\,ds$$

（$n = 0$ は $i\int_0^x e^{is}ds = e^{ix} - 1$）。絶対値は $\frac{1}{n!}\lvert\int_0^x\lvert x - s\rvert^nds\rvert = \frac{\lvert x\rvert^{n+1}}{(n+1)!}$ 以下。また $R_n = R_{n-1} - \frac{(ix)^n}{n!}$ と $\frac{x^n}{n} = \int_0^x(x - s)^{n-1}ds$ から

$$R_n(x) = \frac{i^n}{(n - 1)!}\int_0^x(x - s)^{n-1}(e^{is} - 1)\,ds$$

で、$\lvert e^{is} - 1\rvert \le 2$ から $\frac{2\lvert x\rvert^n}{n!}$ 以下。∎

$n = 2$ では、$E X = 0$、$E[X^2] = \sigma^2$ のとき

$$\Big\lvert\varphi(t) - \Big(1 - \frac{\sigma^2t^2}{2}\Big)\Big\rvert \le E\Big[\min\Big(\frac{\lvert tX\rvert^3}{6},\ \lvert tX\rvert^2\Big)\Big] \qquad (*)$$

これが中心極限定理の証明の中心です。

## 反転公式と一意性

> **定理 7.3**（反転公式）$a < b$ で $P(X = a) = P(X = b) = 0$ なら
> $$P(a < X < b) = \lim_{T \to \infty}\frac{1}{2\pi}\int_{-T}^{T}\frac{e^{-ita} - e^{-itb}}{it}\varphi(t)\,dt$$

**証明** まず $S(y) = \int_0^y\frac{\sin x}{x}dx \to \frac{\pi}{2}$（$y \to \infty$）を示します。$\frac{1}{x} = \int_0^\infty e^{-xu}du$ と、$\int_0^y\!\int_0^\infty\lvert\sin x\rvert e^{-xu}\,du\,dx = \int_0^y\frac{\lvert\sin x\rvert}{x}dx < \infty$ からフビニの定理で

$$S(y) = \int_0^\infty\Big(\int_0^y e^{-xu}\sin x\,dx\Big)du = \int_0^\infty\frac{1 - e^{-uy}(u\sin y + \cos y)}{1 + u^2}\,du$$

$y \ge 1$ では被積分関数は $\frac{1 + (u + 1)e^{-u}}{1 + u^2} \le \frac{2}{1 + u^2}$ で抑えられるので、優収束定理で $S(y) \to \int_0^\infty\frac{du}{1 + u^2} = \frac{\pi}{2}$。$S$ は奇関数で有界です。

次に、$\lvert\frac{e^{-ita} - e^{-itb}}{it}\rvert = \lvert\int_a^b e^{-itx}dx\rvert \le b - a$ なので、$[-T, T] \times \Omega$ でフビニの定理が使えます。$\frac{\cos}{t}$ の部分は奇関数で消え、$\int_{-T}^{T}\frac{\sin ct}{t}dt = 2S(cT)$ なので

$$\frac{1}{2\pi}\int_{-T}^{T}\frac{e^{-ita} - e^{-itb}}{it}\varphi(t)\,dt = E\Big[\frac{S(T(X - a)) - S(T(X - b))}{\pi}\Big]$$

$T \to \infty$ で中身は $a < X < b$ なら $1$、$X = a, b$ なら $\frac{1}{2}$、それ以外は $0$ に収束し、有界なので有界収束定理から $P(a < X < b) + \frac{1}{2}P(X \in \{a, b\})$。∎

> **系 7.4**（一意性）$\varphi_X = \varphi_Y$ なら $X$ と $Y$ は同じ分布。

**証明** $X$、$Y$ のどちらの原子でもない点（可算個を除くすべて）$a < b$ で $P(a < X < b) = P(a < Y < b)$。$a \to -\infty$ とすると、そのような $b$ で $F_X(b) = F_Y(b)$。右連続性からすべての $b$ で一致します。∎

たとえば、独立な $N(0, a)$ と $N(0, b)$ の和は、特性関数が $e^{-at^2/2}e^{-bt^2/2}$ なので $N(0, a + b)$ です。

## レヴィの連続性定理

> **定理 7.5**（ヘリーの選出定理）分布関数の列 $F_n$ には、部分列 $F_{n_k}$ と、非減少・右連続で $0 \le G \le 1$ の $G$ があり、$G$ の連続点で $F_{n_k}(x) \to G(x)$。

**証明** 有理数を並べ、対角線論法ですべての $q \in \mathbb{Q}$ で $F_{n_k}(q) \to H(q)$ となる部分列をとります。$G(x) = \inf_{q > x}H(q)$ は非減少で右連続。$G$ の連続点 $x$ と有理数 $r < x < s$ について、$F_{n_k}(r) \le F_{n_k}(x) \le F_{n_k}(s)$ から

$$G(r') \le H(r) \le \liminf F_{n_k}(x) \le \limsup F_{n_k}(x) \le H(s) \qquad (r' < r)$$

$s \downarrow x$ で右端は $G(x)$、$r' \uparrow x$ で左端は $G(x-) = G(x)$。∎

$G$ が分布関数（$G(-\infty) = 0$、$G(\infty) = 1$）になるには、確率が無限の遠くへ逃げないことが要ります。$\{X_n\}$ が**緊密**とは、どの $\varepsilon$ にも $M$ があって $\sup_n P(\lvert X_n\rvert > M) < \varepsilon$ となること。緊密なら、$\pm M$ の外の $G$ の連続点で $G \ge 1 - \varepsilon$、$G \le \varepsilon$ となり、$G$ は分布関数です。

> **補題 7.6** $u > 0$ なら $P(\lvert X\rvert > \frac{2}{u}) \le \frac{1}{u}\int_{-u}^{u}(1 - \varphi(t))\,dt$。

**証明** フビニの定理で右辺は $E[2 - \frac{2\sin uX}{uX}]$。$\lvert\frac{\sin y}{y}\rvert \le 1$ から中身は 0 以上で、$\lvert uX\rvert \ge 2$ では $2 - \frac{2}{\lvert uX\rvert} \ge 1$。∎

> **定理 7.7**（レヴィの連続性定理）(1) $X_n \to X$ が分布収束なら、すべての $t$ で $\varphi_n(t) \to \varphi(t)$。(2) すべての $t$ で $\varphi_n(t) \to \varphi(t)$ で、$\varphi$ が $0$ で連続なら、$\varphi$ はある $X$ の特性関数で、$X_n \to X$ が分布収束。

**証明** (1) $\cos tx$、$\sin tx$ は有界連続なので定理 5.3。(2) 緊密性: $\lvert 1 - \varphi_n\rvert \le 2$ なので有界収束定理で $\frac{1}{u}\int_{-u}^{u}(1 - \varphi_n) \to \frac{1}{u}\int_{-u}^{u}(1 - \varphi)$。$\varphi(0) = 1$ で $0$ で連続なので、$u$ を小さくすれば右辺は $\varepsilon$ 未満。補題 7.6 から $n$ が大きければ $P(\lvert X_n\rvert > \frac{2}{u}) < 2\varepsilon$、有限個の $n$ は $M$ を大きくして処理します。

ヘリーの定理と緊密性から、どの部分列にも分布収束するさらなる部分列があり、(1) からその極限の特性関数は $\varphi$。系 7.4 から極限の分布はただ1つ（$X$ とする）。$X_n \to X$ でなければ、$X$ の分布関数の連続点 $x$ と部分列で $\lvert F_{n_k}(x) - F(x)\rvert \ge \delta$ となるものがあり、そのさらなる部分列が $X$ に分布収束することに矛盾します。∎

## 練習問題

```quiz
Q: $P(X = \pm 1) = \frac{1}{2}$ のとき、$\varphi(\frac{\pi}{3})$ はいくつですか。
A: 0.5 | 1/2

Q: 特性関数が $e^{-t^2}$ のとき、$E[X^2]$ はいくつですか。
A: 2
E: 定理 7.1 で $\varphi''(0) = -E[X^2]$、$\varphi''(0) = -2$。

Q: 独立なポアソン分布（パラメータ $2$ と $3$）の和は、パラメータいくつのポアソン分布ですか。
A: 5
E: $e^{2(e^{it} - 1)}e^{3(e^{it} - 1)} = e^{5(e^{it} - 1)}$ と系 7.4。

Q: $\int_0^\infty\frac{\sin x}{x}dx$（$\lim_{y \to \infty}S(y)$）はいくつですか（小数第3位まで）。
A: 1.571 | π/2

Q: 密度 $e^{-x}$（$x > 0$）の分布で、$\lvert\varphi(1)\rvert$ はいくつですか（小数第3位まで）。
A: 0.707 | 1/√2
E: $\lvert\frac{1}{1 - i}\rvert = \frac{1}{\sqrt{2}}$。
```

```proof
Q: $\varphi_X$ が実数値であることと、$X$ と $-X$ が同じ分布であることが同値であることを示せ。
---
$\varphi_{-X}(t) = \varphi_X(-t) = \overline{\varphi_X(t)}$。$\varphi_X$ が実数値 $\iff$ $\varphi_{-X} = \varphi_X$ $\iff$（系 7.4）$-X$ と $X$ が同じ分布。
```

```proof
Q: ある $t_0 \ne 0$ で $\lvert\varphi(t_0)\rvert = 1$ なら、$X$ は a.s. で格子 $\{a + \frac{2\pi}{t_0}k \mid k \in \mathbb{Z}\}$ に値をとることを示せ。
---
$\varphi(t_0) = e^{i\theta}$ と書くと $E[e^{i(t_0X - \theta)}] = 1$ で、実部をとると $E[1 - \cos(t_0X - \theta)] = 0$。中身は 0 以上なので $\cos(t_0X - \theta) = 1$ a.s.、つまり $t_0X - \theta \in 2\pi\mathbb{Z}$。$a = \frac{\theta}{t_0}$ とします。
```

```proof
Q: 二項分布 $B(n, \frac{\lambda}{n})$ がパラメータ $\lambda$ のポアソン分布に分布収束することを、特性関数で示せ。
---
$B(n, p)$ は独立なベルヌーイ $n$ 個の和なので、$\varphi_n(t) = (1 + p(e^{it} - 1))^n = \big(1 + \frac{\lambda(e^{it} - 1)}{n}\big)^n$。複素数 $z$ について $(1 + \frac{z}{n})^n \to e^z$ なので、$\varphi_n(t) \to e^{\lambda(e^{it} - 1)}$。これはポアソン分布の特性関数で連続なので、定理 7.7 (2)。
```
