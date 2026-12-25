# 8. 直積測度とフビニの定理

2つの測度空間から平面の測度を作り、**重積分を累次積分（1変数ずつの積分）で計算してよい条件**を導きます。この章では $(X, \mathcal{F}, \mu)$、$(Y, \mathcal{G}, \nu)$ をσ有限とします。

## 直積σ加法族と切り口

**定義** $A \times B$（$A \in \mathcal{F}$、$B \in \mathcal{G}$）を**可測長方形**といい、それが生成するσ加法族を $\mathcal{F} \otimes \mathcal{G}$ と書きます。可測長方形の全体はπ系です（$(A \times B) \cap (A' \times B') = (A \cap A') \times (B \cap B')$）。

$E \subset X \times Y$ の**切り口**を $E_x = \{y \mid (x, y) \in E\}$、$E^y = \{x \mid (x, y) \in E\}$ とします。

> **補題 8.1** $E \in \mathcal{F} \otimes \mathcal{G}$ なら、すべての $x$ で $E_x \in \mathcal{G}$、すべての $y$ で $E^y \in \mathcal{F}$。$f$ が $\mathcal{F} \otimes \mathcal{G}$ 可測なら、$f(x, \cdot)$ は $\mathcal{G}$ 可測、$f(\cdot, y)$ は $\mathcal{F}$ 可測。

**証明** 良い集合の原理です。$\mathcal{D} = \{E \mid \text{すべての } x \text{ で } E_x \in \mathcal{G}\}$ は長方形を含み（$(A \times B)_x$ は $B$ か $\varnothing$）、切り口は補集合と可算和と交換する（$(E^c)_x = (E_x)^c$、$(\bigcup E_n)_x = \bigcup(E_n)_x$）のでσ加法族。よって $\mathcal{D} \supset \mathcal{F} \otimes \mathcal{G}$。関数は $\{f(x, \cdot) \in B\} = (f^{-1}(B))_x$。∎

> **補題 8.2** $E \in \mathcal{F} \otimes \mathcal{G}$ なら、$x \mapsto \nu(E_x)$ は $\mathcal{F}$ 可測、$y \mapsto \mu(E^y)$ は $\mathcal{G}$ 可測で
> $$\int_X\nu(E_x)\,d\mu(x) = \int_Y\mu(E^y)\,d\nu(y)$$

**証明** まず $\mu$、$\nu$ が有限のとき。主張が成り立つ $E$ の全体を $\mathcal{D}$ とします。長方形では $\nu((A \times B)_x) = 1_A(x)\nu(B)$ で、両辺とも $\mu(A)\nu(B)$。$\mathcal{D}$ はλ系です。

- $X \times Y \in \mathcal{D}$（長方形）
- $E \subset F$ がどちらも $\mathcal{D}$ にあれば、$\nu((F \setminus E)_x) = \nu(F_x) - \nu(E_x)$（有限）は可測で、積分も引き算できる
- $E_n \uparrow E$ なら $\nu((E_n)_x) \uparrow \nu(E_x)$ で可測、積分は単調収束定理

π-λ定理（定理 1.5）から $\mathcal{D} \supset \mathcal{F} \otimes \mathcal{G}$。σ有限のときは $X_m \uparrow X$、$Y_m \uparrow Y$（測度有限）をとり、有限測度 $\mu_m = \mu(\cdot \cap X_m)$、$\nu_m = \nu(\cdot \cap Y_m)$ に今の結果を使います。$\nu_m(E_x) \uparrow \nu(E_x)$ なので可測で、$\int g\,d\mu_m = \int g1_{X_m}\,d\mu$（定理 6.8）と単調収束定理から、$m \to \infty$ で等式が残ります。∎

> **定理 8.3**（直積測度）$\mathcal{F} \otimes \mathcal{G}$ 上の測度 $\mu \times \nu$ で $(\mu \times \nu)(A \times B) = \mu(A)\nu(B)$ となるものがただ1つあり、
> $$(\mu \times \nu)(E) = \int_X\nu(E_x)\,d\mu(x) = \int_Y\mu(E^y)\,d\nu(y)$$

**証明** 右辺で定義します。$E_n$ が互いに素なら $(\bigcup E_n)_x = \bigcup(E_n)_x$ も互いに素なので、$\nu$ の可算加法性と系 6.3 (2) から可算加法的。長方形での値は補題 8.2 の証明のとおり。一意性は、長方形がπ系で $X_m \times Y_m \uparrow X \times Y$ が有限測度なので、定理 2.3。∎

$\mathbb{R}^2$ では $\mathcal{B}(\mathbb{R}) \otimes \mathcal{B}(\mathbb{R}) = \mathcal{B}(\mathbb{R}^2)$ です（開集合は有理数の端点を持つ開長方形の可算和）。$\lambda \times \lambda$ の完備化が2次元のルベーグ測度 $\lambda^2$ です。

## トネリの定理とフビニの定理

> **定理 8.4**（トネリの定理）$f \ge 0$ が $\mathcal{F} \otimes \mathcal{G}$ 可測なら、$x \mapsto \int_Y f(x, y)\,d\nu(y)$ は $\mathcal{F}$ 可測、$y \mapsto \int_X f(x, y)\,d\mu(x)$ は $\mathcal{G}$ 可測で
> $$\int_{X \times Y}f\,d(\mu \times \nu) = \int_X\Big(\int_Y f(x, y)\,d\nu(y)\Big)d\mu(x) = \int_Y\Big(\int_X f(x, y)\,d\mu(x)\Big)d\nu(y)$$

**証明** $f = 1_E$ なら $\int_Y 1_E(x, y)\,d\nu(y) = \nu(E_x)$ なので、補題 8.2 と定理 8.3 そのもの。単関数は線形性。一般の $f$ は単関数 $\varphi_n \uparrow f$（定理 5.5）をとると、各 $x$ で内側の積分が単調収束定理で $\uparrow$ するので可測で、外側にもう一度単調収束定理。∎

> **定理 8.5**（フビニの定理）$f \in L^1(\mu \times \nu)$ なら、a.e. の $x$ で $f(x, \cdot) \in L^1(\nu)$、$x \mapsto \int_Y f(x, y)\,d\nu(y)$（a.e. で定義される）は $L^1(\mu)$ に入り、定理 8.4 と同じ等式が成り立つ。$y$ についても同じ。

**証明** $\lvert f\rvert$ にトネリの定理を使うと $\int_X\big(\int_Y\lvert f(x, y)\rvert\,d\nu\big)d\mu = \int\lvert f\rvert < \infty$ なので、内側は a.e. で有限（命題 6.4）。内側が無限になる零集合 $N$ の上では $0$ と決めます。$f^+$、$f^-$ それぞれにトネリの定理を使うと値はすべて有限で、引き算すれば等式です。∎

使い方は決まっています。**まずトネリの定理で $\int\!\!\int\lvert f\rvert$ をどちらかの順で計算し、有限ならフビニの定理で順番を入れかえる**。

### 例 8-1

積分可能でないと順番で値が変わります。$(0, 1]^2$ で $f(x, y) = \frac{x^2 - y^2}{(x^2 + y^2)^2}$ とすると、$\frac{\partial}{\partial y}\frac{y}{x^2 + y^2} = \frac{x^2 - y^2}{(x^2 + y^2)^2}$ なので

$$\int_0^1\Big(\int_0^1 f(x, y)\,dy\Big)dx = \int_0^1\frac{dx}{1 + x^2} = \frac{\pi}{4}$$

$f(y, x) = -f(x, y)$ なので、逆の順では $-\frac{\pi}{4}$。フビニの定理から $\int\!\!\int\lvert f\rvert = \infty$ です。

### 例 8-2

ガウス積分 $I = \int_0^\infty e^{-x^2}dx$ を、極座標を使わずに求めます。

$$I^2 = \int_0^\infty\Big(\int_0^\infty e^{-(x^2 + y^2)}dy\Big)dx$$

$x > 0$ を止めて $y = xs$（$dy = x\,ds$）と置くと、内側は $\int_0^\infty xe^{-x^2(1 + s^2)}ds$。被積分関数は 0 以上なのでトネリの定理で順番を変えて

$$I^2 = \int_0^\infty\Big(\int_0^\infty xe^{-x^2(1 + s^2)}dx\Big)ds = \int_0^\infty\frac{ds}{2(1 + s^2)} = \frac{\pi}{4}$$

よって $I = \frac{\sqrt{\pi}}{2}$、$\int_{-\infty}^\infty e^{-x^2/2}dx = \sqrt{2\pi}$。正規分布の密度の定数はここから来ます。

## 層の分解

> **系 8.6** $\mu$ がσ有限、$f \ge 0$ が可測なら
> $$\int f\,d\mu = \int_0^\infty\mu(f > t)\,dt$$

**証明** $f(x) = \int_0^\infty 1_{\{t < f(x)\}}\,dt$ です。$E = \{(x, t) \mid t < f(x)\} = \bigcup_{q \in \mathbb{Q}_{>0}}\{f > q\} \times [0, q)$ は $\mathcal{F} \otimes \mathcal{B}$ 可測なので、トネリの定理（$[0, \infty)$ のルベーグ測度はσ有限）で順番を変えると、$E^t = \{f > t\}$ から右辺。∎

確率論では、$X \ge 0$ について $E[X] = \int_0^\infty P(X > t)\,dt$ です。

## 練習問題

```quiz
Q: $\int_0^1\big(\int_0^x dy\big)dx$ はいくつですか。
A: 0.5 | 1/2

Q: $\int_{[0, 1]^2}xy\,d\lambda^2$ はいくつですか。
A: 0.25 | 1/4

Q: $\int_0^\infty e^{-x^2}dx$ はいくつですか（小数第3位まで）。
A: 0.886 | √π/2

Q: 例 8-1 の $\int_0^1\big(\int_0^1 f(x, y)\,dy\big)dx$ はいくつですか（小数第3位まで）。
A: 0.785 | π/4

Q: $f \ge 0$ で $\mu(f > t) = e^{-2t}$（$t \ge 0$）のとき、$\int f\,d\mu$ はいくつですか。
A: 0.5 | 1/2
E: 系 8.6 で $\int_0^\infty e^{-2t}dt$。
```

```proof
Q: $\mu$ がσ有限、$0 < p < \infty$ なら $\displaystyle\int\lvert f\rvert^p\,d\mu = p\int_0^\infty t^{p-1}\mu(\lvert f\rvert > t)\,dt$ を示せ。
---
$\lvert f(x)\rvert^p = \int_0^{\lvert f(x)\rvert}pt^{p-1}dt = \int_0^\infty pt^{p-1}1_{\{t < \lvert f(x)\rvert\}}\,dt$。系 8.6 の証明と同じく $\{(x, t) \mid t < \lvert f(x)\rvert\}$ は可測で、被積分関数は 0 以上なので、トネリの定理で順番を変えて

$$\int\lvert f\rvert^p\,d\mu = \int_0^\infty pt^{p-1}\mu(\lvert f\rvert > t)\,dt$$
```

```proof
Q: $[0, 1]$ で $\lambda$ をルベーグ測度、$c$ を数え上げ測度、$D = \{(x, x)\}$ を対角線とする。$\int\big(\int 1_D\,dc(y)\big)d\lambda(x) \ne \int\big(\int 1_D\,d\lambda(x)\big)dc(y)$ を示し、トネリの定理のどの仮定が欠けているかを答えよ。
---
$D$ は閉集合なので $\mathcal{B} \otimes \mathcal{B}$ に入り、$\mathcal{B} \otimes 2^{[0,1]}$ にも入ります。$D_x = \{x\}$ なので $c(D_x) = 1$ で、左辺は $\int 1\,d\lambda = 1$。$D^y = \{y\}$ なので $\lambda(D^y) = 0$ で、右辺は $0$。$[0, 1]$ は非可算なので、$c$ はσ有限ではありません（測度有限の集合は有限集合で、その可算和は可算）。
```

```proof
Q: ボレル可測な $f, g \in L^1(\mathbb{R})$ について、$(f * g)(x) = \int f(x - y)g(y)\,dy$ が a.e. の $x$ で定義され、$\lVert f * g\rVert_1 \le \lVert f\rVert_1\lVert g\rVert_1$ となることを示せ。
---
$(x, y) \mapsto x - y$ は連続なので、$(x, y) \mapsto f(x - y)g(y)$ は $\mathcal{B}(\mathbb{R}^2)$ 可測。トネリの定理と平行移動の不変性（命題 4.3、定理 6.7）から

$$\int\!\!\int\lvert f(x - y)g(y)\rvert\,dx\,dy = \int\Big(\int\lvert f(x - y)\rvert\,dx\Big)\lvert g(y)\rvert\,dy = \lVert f\rVert_1\lVert g\rVert_1 < \infty$$

フビニの定理から、a.e. の $x$ で $y \mapsto f(x - y)g(y)$ は積分可能で、$\int\lvert f * g\rvert\,dx \le \int\!\!\int\lvert f(x - y)g(y)\rvert\,dy\,dx = \lVert f\rVert_1\lVert g\rVert_1$。
```
