# 7. ファトゥの補題と優収束定理

単調収束定理は増加列にしか使えません。ここでは、単調でない列で極限と積分を入れかえる条件を導きます。鍵は**ファトゥの補題**で、そこから**優収束定理**が出ます。

## ファトゥの補題

> **定理 7.1**（ファトゥの補題）可測な $f_n \ge 0$ について
> $$\int\liminf_{n \to \infty}f_n\,d\mu \le \liminf_{n \to \infty}\int f_n\,d\mu$$

**証明** $g_k = \inf_{n \ge k}f_n$ とおくと、$g_k$ は可測（定理 5.4）で $0 \le g_k \uparrow \liminf f_n$。$n \ge k$ なら $g_k \le f_n$ なので $\int g_k \le \inf_{n \ge k}\int f_n$。単調収束定理（定理 6.2）から

$$\int\liminf_n f_n = \lim_k\int g_k \le \lim_k\inf_{n \ge k}\int f_n = \liminf_n\int f_n$$

∎

等号にならない例: $f_n = n\,1_{(0, 1/n)}$ は各点で $0$ に収束しますが、$\int f_n = 1$。積分の「重さ」が1点に集まって消えます。$f_n = 1_{[n, n+1]}$ では重さが無限の遠くへ逃げます。

## 優収束定理

> **定理 7.2**（優収束定理）可測な $f_n$ が a.e. で $f$ に収束し、$g \in L^1$ があって各 $n$ で $\lvert f_n\rvert \le g$ a.e. なら、$f \in L^1$ で
> $$\int\lvert f_n - f\rvert\,d\mu \to 0, \qquad \int f_n\,d\mu \to \int f\,d\mu$$

**証明** 例外の零集合は可算個なので、その和集合（零集合）の上で $f_n$、$f$ を $0$ に変えても積分は変わりません（命題 6.4）。よって各点で収束し $\lvert f_n\rvert \le g$ としてよく、$\lvert f\rvert \le g$ から $f \in L^1$。$2g - \lvert f_n - f\rvert \ge 0$ にファトゥの補題を使うと、$\lvert f_n - f\rvert \to 0$ なので

$$\int 2g = \int\liminf_n\big(2g - \lvert f_n - f\rvert\big) \le \liminf_n\int\big(2g - \lvert f_n - f\rvert\big) = \int 2g - \limsup_n\int\lvert f_n - f\rvert$$

$\int 2g < \infty$ を両辺から引いて $\limsup\int\lvert f_n - f\rvert \le 0$。最後に $\left\lvert\int f_n - \int f\right\rvert \le \int\lvert f_n - f\rvert$（定理 6.5）。∎

**優関数** $g$ の役目は、上の例のような重さの集中や逃げを止めることです。$f_n = n\,1_{(0, 1/n)}$ では $\sup_n f_n$ が $\frac{1}{x}$ くらいになり、積分可能になりません。

> **系 7.3**（有界収束定理）$\mu(X) < \infty$、$\lvert f_n\rvert \le M$、$f_n \to f$ a.e. なら $\int f_n \to \int f$。

**証明** 定数 $g = M$ が積分可能。∎

> **系 7.4** 可測な $f_n$ について $\sum_n\int\lvert f_n\rvert < \infty$ なら、$\sum_n f_n$ は a.e. で絶対収束し、積分可能で $\int\sum_n f_n = \sum_n\int f_n$。

**証明** $G = \sum_n\lvert f_n\rvert$ は系 6.3 (2) から $\int G = \sum_n\int\lvert f_n\rvert < \infty$ なので、$G < \infty$ a.e.（命題 6.4）。そこで級数は絶対収束し、部分和は $G$ で抑えられます。部分和に優収束定理を使います。∎

### 例 7-1

$\displaystyle\lim_{n \to \infty}\int_0^n\Big(1 - \frac{x}{n}\Big)^n dx$ を求めます。$f_n = (1 - \frac{x}{n})^n 1_{[0, n]}$ とおくと、$\log(1 - u) \le -u$ から

$$0 \le f_n(x) \le e^{-x}, \qquad f_n(x) \to e^{-x}$$

$e^{-x}$ は $[0, \infty)$ で積分可能（積分は1）なので、優収束定理から極限は $\int_0^\infty e^{-x}\,dx = 1$。直接計算しても $\int_0^n(1 - \frac{x}{n})^n dx = \frac{n}{n + 1} \to 1$ で合います。

## パラメータを含む積分

> **定理 7.5** $I \subset \mathbb{R}$ を開区間、$f: X \times I \to \mathbb{R}$ で、各 $t$ について $f(\cdot, t) \in L^1$ とし、$F(t) = \int f(x, t)\,d\mu(x)$ とする。
> (1) a.e. の $x$ で $t \mapsto f(x, t)$ が $t_0$ で連続で、$g \in L^1$ があってすべての $t$ で $\lvert f(x, t)\rvert \le g(x)$ なら、$F$ は $t_0$ で連続。
> (2) すべての $x$、$t$ で $\frac{\partial f}{\partial t}(x, t)$ があり、$g \in L^1$ があって $\left\lvert\frac{\partial f}{\partial t}(x, t)\right\rvert \le g(x)$ なら、$F$ は微分可能で
> $$F'(t) = \int\frac{\partial f}{\partial t}(x, t)\,d\mu(x)$$

**証明** (1) $t_n \to t_0$ をとると $f(x, t_n) \to f(x, t_0)$ a.e. で、$g$ で抑えられるので、優収束定理から $F(t_n) \to F(t_0)$。(2) $t_n \to t$（$t_n \ne t$）をとり

$$h_n(x) = \frac{f(x, t_n) - f(x, t)}{t_n - t} \to \frac{\partial f}{\partial t}(x, t)$$

$\frac{\partial f}{\partial t}(\cdot, t)$ は可測関数 $h_n$ の極限なので可測。平均値の定理から $h_n(x) = \frac{\partial f}{\partial t}(x, \xi)$（$\xi$ は $t$ と $t_n$ の間）なので $\lvert h_n\rvert \le g$。優収束定理から $\frac{F(t_n) - F(t)}{t_n - t} = \int h_n \to \int\frac{\partial f}{\partial t}(x, t)\,d\mu$。∎

### 例 7-2

$t > 0$ で $\int_0^\infty e^{-tx}\,dx = \frac{1}{t}$。$t$ で $n$ 回微分すると

$$\int_0^\infty x^n e^{-tx}\,dx = \frac{n!}{t^{n+1}}$$

$t \in (a, \infty)$（$a > 0$）では $\left\lvert\frac{\partial^k}{\partial t^k}e^{-tx}\right\rvert = x^k e^{-tx} \le x^k e^{-ax}$ が積分可能なので、定理 7.5 (2) を $k = 1, \dots, n$ と順に使えます。$t = 1$ として

$$\Gamma(n + 1) = \int_0^\infty x^n e^{-x}\,dx = n!$$

## 練習問題

```quiz
Q: $\displaystyle\lim_{n \to \infty}\int_0^\infty\frac{n}{1 + n^2x^2}\,dx$ はいくつですか（小数第3位まで）。
A: 1.571 | π/2
E: $y = nx$ と置くと、どの $n$ でも $\int_0^\infty\frac{dy}{1 + y^2} = \frac{\pi}{2}$。各点の極限は（$x > 0$ で）$0$ なので、極限と積分は入れかえられません。

Q: $f_n = 1_{[n, n+1]}$ のとき、$\int\liminf_n f_n\,d\lambda$ はいくつですか。
A: 0
E: $\liminf f_n = 0$ ですが、$\liminf\int f_n = 1$。ファトゥの補題の不等号が真になる例です。

Q: $\int_0^\infty x^3e^{-x}\,dx$ はいくつですか。
A: 6

Q: $\displaystyle\lim_{n \to \infty}\int_0^n\Big(1 - \frac{x}{n}\Big)^n x\,dx$ はいくつですか。
A: 1
E: 例 7-1 と同じく $x e^{-x}$ で抑えられ、$\int_0^\infty xe^{-x}\,dx = 1$。

Q: $F(t) = \int_0^1 e^{tx}\,dx$ のとき、$F'(0)$ はいくつですか。
A: 0.5 | 1/2
E: 定理 7.5 (2) で $F'(0) = \int_0^1 x\,dx$。
```

```proof
Q: $\displaystyle\lim_{n \to \infty}\int_0^\infty\Big(1 + \frac{x}{n}\Big)^{-n}\sin\frac{x}{n}\,dx = 0$ を示せ。
---
$n \ge 2$ なら、二項展開の3項目までで

$$\Big(1 + \frac{x}{n}\Big)^n \ge 1 + x + \frac{n - 1}{2n}x^2 \ge 1 + \frac{x^2}{4}$$

よって被積分関数の絶対値は $\frac{1}{1 + x^2/4}$ 以下で、これは積分可能（積分は $\pi$）。各点で $\sin\frac{x}{n} \to 0$ なので、優収束定理から極限は $0$。
```

```proof
Q: 可測な $f_n$ と $g \in L^1$ について、すべての $n$ で $f_n \le g$ なら $\displaystyle\limsup_n\int f_n \le \int\limsup_n f_n$ を示せ（右辺は $-\infty$ もありうる）。
---
$f_n^+ \le g^+$ なので $\int f_n$ と $\int\limsup f_n$ は $[-\infty, \infty)$ の値で決まります。$g - f_n \ge 0$ で $\liminf_n(g - f_n) = g - \limsup_n f_n$ なので、ファトゥの補題から

$$\int g - \int\limsup_n f_n = \int\big(g - \limsup_n f_n\big) \le \liminf_n\int(g - f_n) = \int g - \limsup_n\int f_n$$

有限な $\int g$ を引いて結論。
```

```proof
Q:（シェフェの補題）$f_n, f \ge 0$、$f_n \to f$ a.e.、$\int f_n \to \int f < \infty$ なら $\int\lvert f_n - f\rvert \to 0$ を示せ。
---
場合を分けて確かめると $\lvert f_n - f\rvert = (f_n - f) + 2(f - f_n)^+$。$0 \le (f - f_n)^+ \le f$ で $(f - f_n)^+ \to 0$ a.e. なので、優収束定理から $\int(f - f_n)^+ \to 0$。$n$ が大きければ $\int f_n < \infty$ なので

$$\int\lvert f_n - f\rvert = \int f_n - \int f + 2\int(f - f_n)^+ \to 0$$
```
