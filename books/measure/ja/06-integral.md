# 6. ルベーグ積分と単調収束定理

測度空間 $(X, \mathcal{F}, \mu)$ で積分を作ります。順番は **単関数 → 0 以上の可測関数（上限）→ 一般の関数（正と負に分ける）** です。

## 単関数の積分

0 以上の単関数 $\varphi$ の値を $a_1, \dots, a_m$（互いにちがう）、$A_i = \{\varphi = a_i\}$ として

$$\int \varphi\,d\mu = \sum_{i=1}^{m}a_i\,\mu(A_i) \qquad (0 \cdot \infty = 0)$$

と決めます。「高さ × 底の測度」の和です。

> **補題 6.1** 0 以上の単関数 $\varphi$、$\psi$ について
> (1) $\varphi = \sum_j b_j 1_{B_j}$（$b_j \ge 0$、$B_j$ は互いに素）とどう書いても $\int\varphi = \sum_j b_j\mu(B_j)$
> (2) $a, b \ge 0$ なら $\int(a\varphi + b\psi) = a\int\varphi + b\int\psi$
> (3) $\varphi \le \psi$ なら $\int\varphi \le \int\psi$

**証明** (1) $A_i$ は値が $a_i$ になる $B_j$ の和なので、有限加法性から $a_i\mu(A_i) = \sum_{b_j = a_i}b_j\mu(B_j)$。(2) $\varphi$ の $A_i$ と $\psi$ の $B_j$ の共通部分 $A_i \cap B_j$（互いに素）で書くと、$a\varphi + b\psi$ はそこで $aa_i + bb_j$。(1) から

$$\int(a\varphi + b\psi) = \sum_{i,j}(aa_i + bb_j)\mu(A_i \cap B_j) = a\sum_i a_i\mu(A_i) + b\sum_j b_j\mu(B_j)$$

(3) 同じ分け方で、各 $A_i \cap B_j$（空でないもの）の上で $a_i \le b_j$。∎

## 0 以上の可測関数の積分

**定義** 可測な $f: X \to [0, \infty]$ について

$$\int f\,d\mu = \sup\Big\{\int\varphi\,d\mu \ \Big|\ \varphi \text{ は単関数}、0 \le \varphi \le f\Big\}$$

$A \in \mathcal{F}$ について $\int_A f\,d\mu = \int f1_A\,d\mu$ とします。補題 6.1 (3) から、単関数ではこの定義と前の定義が一致し、$f \le g$ なら $\int f \le \int g$ です。

> **定理 6.2**（単調収束定理）可測な $0 \le f_1 \le f_2 \le \cdots$ が各点で $f$ に収束するなら
> $$\int f_n\,d\mu \uparrow \int f\,d\mu$$

**証明** $f$ は可測（定理 5.4）。$\int f_n$ は増加で、$f_n \le f$ から極限 $L \le \int f$。逆を示します。単関数 $0 \le \varphi = \sum a_i 1_{A_i} \le f$ と $0 < c < 1$ をとり、

$$E_n = \{f_n \ge c\varphi\}$$

とおきます。$E_n$ は増加し、$E_n \uparrow X$ です（$\varphi(x) = 0$ ならはじめから入り、$\varphi(x) > 0$ なら $f(x) \ge \varphi(x) > c\varphi(x)$ で $f_n(x) \to f(x)$ なので、いつか $f_n(x) \ge c\varphi(x)$）。よって

$$\int f_n \ge \int_{E_n}f_n \ge c\int_{E_n}\varphi = c\sum_i a_i\,\mu(A_i \cap E_n) \xrightarrow{n \to \infty} c\sum_i a_i\,\mu(A_i) = c\int\varphi$$

（測度の下からの連続性）。$L \ge c\int\varphi$ で、$c \uparrow 1$、$\varphi$ について上限をとれば $L \ge \int f$。∎

**極限と積分を入れかえてよい**、が最初に手に入りました。一様収束は要りません。定理 5.5 の $\varphi_n \uparrow f$ を使えば、$\int f = \lim\int\varphi_n$ と計算できます。

> **系 6.3** 0 以上の可測関数について (1) $\int(af + bg) = a\int f + b\int g$（$a, b \ge 0$）　(2) $\int\sum_n f_n = \sum_n\int f_n$

**証明** (1) 定理 5.5 で $\varphi_n \uparrow f$、$\psi_n \uparrow g$ をとると $a\varphi_n + b\psi_n \uparrow af + bg$。補題 6.1 (2) の式で $n \to \infty$（定理 6.2）。(2) 部分和に (1) を使い、部分和 $\uparrow \sum f_n$ に定理 6.2。∎

> **命題 6.4** 可測な $f \ge 0$ について
> (1)（マルコフの不等式）$t > 0$ なら $\mu(f \ge t) \le \frac{1}{t}\int f\,d\mu$
> (2) $\int f = 0 \iff f = 0$ a.e.　(3) $\int f < \infty \implies f < \infty$ a.e.

**証明** (1) $t\,1_{\{f \ge t\}} \le f$ を積分。(2) ⇒: $\mu(f > \frac{1}{n}) \le n\int f = 0$ で、$\{f > 0\} = \bigcup_n\{f > \frac{1}{n}\}$。⇐: $f \le \infty \cdot 1_{\{f > 0\}}$ で、$\infty \cdot 1_N$ の積分は $\infty \cdot 0 = 0$（$n1_N \uparrow \infty \cdot 1_N$ に定理 6.2）。(3) $\mu(f = \infty) \le \mu(f \ge t) \le \frac{1}{t}\int f \to 0$。∎

(2) から、**零集合の上で値を変えても積分は変わりません**。

## 積分可能な関数

**定義** 可測な $f$ で $\int\lvert f\rvert\,d\mu < \infty$ のものを**積分可能**といい、その全体を $L^1(\mu)$ と書きます。$f^+ = \max(f, 0)$、$f^- = \max(-f, 0)$（$f = f^+ - f^-$、$\lvert f\rvert = f^+ + f^-$）として

$$\int f\,d\mu = \int f^+\,d\mu - \int f^-\,d\mu$$

> **定理 6.5** $f, g \in L^1$、$a, b \in \mathbb{R}$ なら $af + bg \in L^1$ で $\int(af + bg) = a\int f + b\int g$。また $\left\lvert\int f\right\rvert \le \int\lvert f\rvert$。

**証明** $\lvert af + bg\rvert \le \lvert a\rvert\lvert f\rvert + \lvert b\rvert\lvert g\rvert$ と系 6.3 で積分可能。$a \ge 0$ のときの $\int af = a\int f$ は定義から、$\int(-f) = -\int f$ は $(-f)^\pm = f^\mp$ から。和は、$h = f + g$ について

$$h^+ - h^- = f^+ - f^- + g^+ - g^- \implies h^+ + f^- + g^- = h^- + f^+ + g^+$$

両辺は 0 以上なので系 6.3 で積分でき、すべて有限なので移項して $\int h = \int f + \int g$。最後は $\left\lvert\int f\right\rvert = \left\lvert\int f^+ - \int f^-\right\rvert \le \int f^+ + \int f^-$。∎

- 数え上げ測度（$\mathbb{N}$）: $\int f\,d\mu = \sum_n f(n)$（絶対収束する級数）
- ディラック測度: $\int f\,d\delta_x = f(x)$
- ルベーグ測度: $\int 1_{\mathbb{Q}}\,d\lambda = 1 \cdot \lambda(\mathbb{Q}) = 0$。リーマン積分できなかった関数も積分できる

## リーマン積分との関係

> **定理 6.6** 有界な $f$ が $[a, b]$ でリーマン積分可能なら、（完備化した）ルベーグ測度で積分可能で、2つの積分は等しい。

**証明** $[a, b]$ の分割 $P_n$ を、細かくなる（前の分点を含む）ように、幅 $\to 0$ でとります。各小区間で $f$ の下限・上限をとる階段関数を $\ell_n$、$u_n$ とすると、$\ell_n \uparrow$、$u_n \downarrow$、$\ell_n \le f \le u_n$ で

$$\int\ell_n\,d\lambda = L(P_n) \to I, \qquad \int u_n\,d\lambda = U(P_n) \to I$$

（$L$、$U$ は下・上の和、$I$ はリーマン積分。端点は測度 0 なので階段関数の積分は下・上の和）。$\ell = \lim\ell_n$、$u = \lim u_n$ はボレル可測で $\ell \le f \le u$。$\lvert f\rvert \le M$ として、$\ell_n + M \uparrow \ell + M$、$M - u_n \uparrow M - u$ に定理 6.2 を使うと $\int\ell = \int u = I$。$u - \ell \ge 0$ の積分が 0 なので、命題 6.4 (2) で $\ell = u$ a.e.、よって $f = \ell$ a.e.（$f$ は完備化で可測）で $\int f\,d\lambda = I$。∎

以後、$\int_a^b f(x)\,dx$ はルベーグ積分の意味で使います。広義積分も、$f \ge 0$ なら単調収束定理で $\int_0^\infty f\,dx = \lim_{N}\int_0^N f\,dx$ です。

## 像測度と密度

> **定理 6.7**（変数変換）$T: (X, \mathcal{F}) \to (Y, \mathcal{G})$ を可測写像、$\nu = \mu \circ T^{-1}$（$\nu(B) = \mu(T^{-1}(B))$、**像測度**）とする。可測な $g \ge 0$、または $g \circ T \in L^1(\mu)$ なら
> $$\int_Y g\,d\nu = \int_X g \circ T\,d\mu$$

**証明** $g = 1_B$ なら両辺 $\mu(T^{-1}(B))$。単関数は1次結合（補題 6.1）。$g \ge 0$ は単関数 $\varphi_n \uparrow g$ をとると $\varphi_n \circ T \uparrow g \circ T$ で、両辺に定理 6.2。一般の $g$ は $g^\pm$ に分ける。∎

確率論では $E[g(X)] = \int g\,dP_X$ で、**期待値は値の分布だけで決まる**ことになります。

> **定理 6.8** 可測な $f \ge 0$ について $\nu(A) = \int_A f\,d\mu$ は測度で、可測な $g \ge 0$ について $\int g\,d\nu = \int gf\,d\mu$。

**証明** 互いに素な $A_n$ について $1_{\bigcup A_n}f = \sum_n 1_{A_n}f$ なので、系 6.3 (2) から可算加法性。後半は $g = 1_A$ で定義そのもの、単関数は1次結合、一般には定理 6.2。∎

$f$ を $\nu$ の $\mu$ に関する**密度**といいます。密度を持つ確率分布の $P(X \in A) = \int_A f(x)\,dx$ がこれです。

## 練習問題

```quiz
Q: $\varphi = 2 \cdot 1_{[0, 3]} + 5 \cdot 1_{[1, 2]}$ のとき、$\int\varphi\,d\lambda$ はいくつですか。
A: 11
E: 補題 6.1 (2) で $2 \cdot 3 + 5 \cdot 1$。

Q: $\mathbb{N} = \{1, 2, \dots\}$ の数え上げ測度で、$f(n) = 2^{-n}$ の積分はいくつですか。
A: 1

Q: $\mu = \delta_1 + \delta_2$ のとき、$\int x^2\,d\mu(x)$ はいくつですか。
A: 5

Q: $\int_{[0, 1]}1_{\mathbb{Q}^c}\,d\lambda$ はいくつですか。
A: 1
E: $1_{\mathbb{Q}^c} = 1$ a.e. です。

Q: $f \ge 0$、$\int f\,d\mu = 3$ のとき、マルコフの不等式で $\mu(f \ge 6)$ の上限はいくつですか。
A: 0.5 | 1/2
```

```proof
Q: 単調収束定理は減少列では成り立たないことを、$f_n = 1_{[n, \infty)}$（ルベーグ測度）で示せ。また、$f_1 \ge f_2 \ge \cdots \ge 0$ で $\int f_1 < \infty$ なら $\int f_n \to \int\lim f_n$ であることを示せ。
---
$f_n \downarrow 0$ ですが $\int f_n = \infty$ で、$0$ に収束しません。後半: $f = \lim f_n$ として、$f_1 - f_n \uparrow f_1 - f$（$\int f_1 < \infty$ なので $f_1 < \infty$ a.e.、その外は 0 に置きかえる）。単調収束定理と定理 6.5 から

$$\int f_1 - \int f_n = \int(f_1 - f_n) \to \int(f_1 - f) = \int f_1 - \int f$$

$\int f_1$ が有限なので引けて、$\int f_n \to \int f$。
```

```proof
Q: $\int_0^1 \frac{1}{\sqrt{x}}\,dx$ を、単調収束定理を使って求めよ。
---
$f_n = x^{-1/2}1_{[1/n, 1]} \uparrow x^{-1/2}1_{(0, 1]}$ で、$\{0\}$ は測度 0。$f_n$ は $[\frac{1}{n}, 1]$ で連続なので、定理 6.6 からリーマン積分で計算できて

$$\int f_n\,d\lambda = \Big[2\sqrt{x}\Big]_{1/n}^{1} = 2 - \frac{2}{\sqrt{n}} \to 2$$

単調収束定理から $\int_0^1 x^{-1/2}\,dx = 2$。
```

```proof
Q: 可測な $f_n \ge 0$ について $\sum_n\int f_n\,d\mu < \infty$ なら、$\sum_n f_n(x)$ は a.e. で収束し、$f_n \to 0$ a.e. であることを示せ。
---
系 6.3 (2) から $\int\sum_n f_n = \sum_n\int f_n < \infty$。命題 6.4 (3) から $\sum_n f_n < \infty$ a.e.。収束する級数の項は 0 に収束するので $f_n \to 0$ a.e.。
```
