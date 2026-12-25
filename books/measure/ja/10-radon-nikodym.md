# 10. 符号付き測度とラドン・ニコディムの定理

定理 6.8 では、密度 $f$ から測度 $\nu(A) = \int_A f\,d\mu$ を作りました。この章ではその逆、**測度 $\nu$ が密度を持つのはいつか**を考えます。答えは「$\mu$ の零集合で $\nu$ も 0 になる」ときで、確率論の条件付き期待値はこの定理の上に建ちます。

## 絶対連続と特異

**定義** $\mathcal{F}$ 上の測度 $\mu$、$\nu$ について
- $\mu(A) = 0 \implies \nu(A) = 0$ のとき、$\nu$ は $\mu$ に関して**絶対連続**といい、$\nu \ll \mu$ と書く
- $\mu(S) = 0$、$\nu(S^c) = 0$ となる $S$ があるとき、$\nu$ と $\mu$ は**特異**といい、$\nu \perp \mu$ と書く

$\nu(A) = \int_A f\,d\mu$ なら $\nu \ll \mu$ です。$\delta_0 \perp \lambda$（$S = \{0\}$）、カントール集合に乗る分布（4章）も $\lambda$ と特異です。

> **定理 10.1**（ラドン・ニコディムの定理）$\mu$、$\nu$ をσ有限な測度、$\nu \ll \mu$ とすると、可測な $f \ge 0$ で
> $$\nu(A) = \int_A f\,d\mu \quad (\text{すべての } A \in \mathcal{F})$$
> となるものがあり、$\mu$-a.e. でただ1つ。$f = \frac{d\nu}{d\mu}$ と書き、**ラドン・ニコディム導関数**という。

> **定理 10.2**（ルベーグ分解）$\mu$、$\nu$ がσ有限なら、$\nu = \nu_a + \nu_s$、$\nu_a \ll \mu$、$\nu_s \perp \mu$ と、ただ1通りに分けられる。

## フォン・ノイマンの証明

2つの定理を同時に、$L^2$ の射影（定理 9.6）で示します。

**証明** まず $\mu$、$\nu$ が有限のとき。$\rho = \mu + \nu$ とおき、$L^2(\rho)$ 上の線形写像 $\varphi(h) = \int h\,d\nu$ を考えます。コーシー・シュワルツから

$$\lvert\varphi(h)\rvert \le \int\lvert h\rvert\,d\rho \le \rho(X)^{1/2}\lVert h\rVert_{L^2(\rho)}$$

なので連続です（$\nu \le \rho$ なので、$\rho$-a.e. で等しい関数は $\nu$ での積分も等しく、$\varphi$ は $L^2(\rho)$ の上で決まる）。定理 9.6 から $g \in L^2(\rho)$ があって

$$\int h\,d\nu = \int hg\,d\rho \quad (h \in L^2(\rho)) \qquad (*)$$

$h = 1_A$ とすると $0 \le \nu(A) = \int_A g\,d\rho \le \rho(A)$ なので、$0 \le g \le 1$ $\rho$-a.e.。変更して、どこでも $0 \le g \le 1$ とします。$(*)$ は

$$\int h(1 - g)\,d\nu = \int hg\,d\mu \qquad (**)$$

と書けて、有界な $h$ で成り立ち、$h \wedge n \uparrow h$ と単調収束定理から、可測な $h \ge 0$ すべてで成り立ちます。

$S = \{g = 1\}$ とおき、$h = 1_S$ を入れると $0 = \mu(S)$。$\nu_s(A) = \nu(A \cap S)$、$\nu_a(A) = \nu(A \setminus S)$ とすると $\nu_s \perp \mu$。次に $h = 1_{A \setminus S}(1 + g + \cdots + g^{n-1})$ を入れると

$$\int_{A \setminus S}(1 - g^n)\,d\nu = \int_{A \setminus S}g(1 + g + \cdots + g^{n-1})\,d\mu$$

$S^c$ では $0 \le g < 1$ なので $g^n \downarrow 0$。両辺に単調収束定理を使うと、$f = \frac{g}{1 - g}1_{S^c}$ として

$$\nu_a(A) = \nu(A \setminus S) = \int_A f\,d\mu$$

よって $\nu_a \ll \mu$ で、ルベーグ分解ができました。$\nu \ll \mu$ なら $\mu(S) = 0$ から $\nu(S) = 0$、つまり $\nu = \nu_a$ でラドン・ニコディムの定理です。

**一意性** $f$、$f'$ がどちらも密度なら、$A = \{f > f'\}$ で $\int_A(f - f')\,d\mu = 0$（$\nu$ 有限なので引ける）。被積分関数は $A$ の上で正なので $\mu(A) = 0$（命題 6.4）。逆も同じ。分解は、$\nu_a + \nu_s = \nu_a' + \nu_s'$ で $\nu_s$、$\nu_s'$ の集合を $S$、$S'$、$N = S \cup S'$ とすると $\mu(N) = 0$ なので

$$\nu_s(A) = \nu_s(A \cap N) = \nu(A \cap N) = \nu_s'(A \cap N) = \nu_s'(A)$$

（$\nu_a$、$\nu_a'$ は $N$ の上で 0）。$\nu$ が有限なので $\nu_a = \nu_a'$ も出ます。

**σ有限** $X$ を、$\mu$、$\nu$ の両方で測度有限な互いに素な $X_m$ に分け（2つの列の共通部分をとる）、各 $X_m$ で上の結果を使って $f = \sum_m f_m1_{X_m}$ とします。∎

σ有限は外せません（練習問題）。

### 例 10-1

$[0, 1]$ で $\nu = \lambda + \delta_{1/2}$ とすると、$\lambda$ に関するルベーグ分解は $\nu_a = \lambda$、$\nu_s = \delta_{1/2}$（$S = \{\frac{1}{2}\}$）。$\nu(A) = \int_A 2x\,dx$ なら $\frac{d\nu}{d\lambda} = 2x$。数え上げ測度 $c$ に関しては、$\mathbb{N}$ 上のどの測度も $\nu \ll c$ で、$\frac{d\nu}{dc}(n) = \nu(\{n\})$ です。

## 符号付き測度

**定義** $\nu: \mathcal{F} \to \mathbb{R}$ が $\nu(\varnothing) = 0$ で可算加法的（互いに素な $A_n$ で $\nu(\bigcup A_n) = \sum\nu(A_n)$）のとき、**有限な符号付き測度**といいます。和は並べかえによらないので、絶対収束します。

$\nu(B) \ge 0$（$B \subset P$、$B \in \mathcal{F}$ すべて）となる $P$ を**正集合**、$\le 0$ となるものを**負集合**といいます。

> **補題 10.3** $\nu(A) < 0$ なら、$A$ は $\nu(N) \le \nu(A)$ となる負集合 $N$ を含む。

**証明** $A$ から正の部分を貪欲に取り除きます。$A_0 = A$、$t_k = \sup\{\nu(B) \mid B \subset A_{k-1}\} \ge 0$ とし、$B_k \subset A_{k-1}$ を $\nu(B_k) \ge \min(\frac{t_k}{2}, 1)$ ととって $A_k = A_{k-1} \setminus B_k$。$B_k$ は互いに素なので $\sum\nu(B_k) = \nu(\bigcup B_k)$ は有限、よって $\nu(B_k) \to 0$、$t_k \to 0$。$N = \bigcap_k A_k$ の部分集合 $B$ はすべての $A_{k-1}$ に入るので $\nu(B) \le t_k \to 0$。$N$ は負集合で、$\nu(N) = \nu(A) - \sum\nu(B_k) \le \nu(A)$。∎

> **定理 10.4**（ハーンの分解定理）有限な符号付き測度 $\nu$ について、$X = P \cup N$（互いに素）、$P$ は正集合、$N$ は負集合、と分けられる。

**証明** $m = \inf\{\nu(N) \mid N \text{ は負集合}\}$ とし、負集合 $N_k$ を $\nu(N_k) \to m$ ととります。$N = \bigcup N_k$ は負集合で（部分集合を $N_k \setminus \bigcup_{j<k}N_j$ ごとに分ける）、$\nu(N) = \nu(N_k) + \nu(N \setminus N_k) \le \nu(N_k)$ なので $\nu(N) = m$。$P = N^c$ が正集合でないなら、$B \subset P$ で $\nu(B) < 0$ があり、補題 10.3 で負集合 $N' \subset B$、$\nu(N') < 0$。$N \cup N'$ は負集合で $\nu(N \cup N') = m + \nu(N') < m$。矛盾。∎

**ジョルダン分解** $\nu^+(A) = \nu(A \cap P)$、$\nu^-(A) = -\nu(A \cap N)$ とすると、$\nu^\pm$ は有限な測度で

$$\nu = \nu^+ - \nu^-, \qquad \nu^+ \perp \nu^-$$

$\lvert\nu\rvert = \nu^+ + \nu^-$ を**全変動**といいます。$\nu(A) = \int_A f\,d\mu$（$f \in L^1$）なら $P = \{f \ge 0\}$、$\nu^\pm(A) = \int_A f^\pm\,d\mu$ です。

> **系 10.5** $\mu$ をσ有限、$\nu$ を有限な符号付き測度で、$\mu(A) = 0 \implies \nu(A) = 0$ とする。このとき $f \in L^1(\mu)$ があって $\nu(A) = \int_A f\,d\mu$（すべての $A$）、$f$ は $\mu$-a.e. でただ1つ。

**証明** ハーン分解で $\mu(A) = 0$ なら $\mu(A \cap P) = 0$ なので $\nu^+(A) = 0$。つまり $\nu^\pm \ll \mu$。それぞれに定理 10.1 を使い、$f = \frac{d\nu^+}{d\mu} - \frac{d\nu^-}{d\mu}$。$\nu^\pm$ が有限なので $f \in L^1$。一意性は定理 10.1 と同じ。∎

確率論の教科書の9章で、条件付き期待値をこの系から作ります。

## 練習問題

```quiz
Q: $[0, 1]$ で $\nu(A) = 2\lambda(A \cap [0, \frac{1}{2}])$ のとき、$x = \frac{1}{4}$ での $\frac{d\nu}{d\lambda}$ の値はいくつですか。
A: 2

Q: $\{0, 1, 2\}$ で $\mu = \delta_0 + \delta_1 + \delta_2$、$\nu = 3\delta_1 + \delta_2$ のとき、$\frac{d\nu}{d\mu}(1)$ はいくつですか。
A: 3

Q: $\delta_0$ はルベーグ測度 $\lambda$ に関して絶対連続ですか（はい／いいえ）。
A: いいえ
E: $\lambda(\{0\}) = 0$ ですが $\delta_0(\{0\}) = 1$。

Q: $\mathbb{R}$ で $\nu = \lambda + \delta_0$ を $\lambda$ に関してルベーグ分解するとき、$\nu_s((0, 1])$ はいくつですか。
A: 0
E: $\nu_s = \delta_0$ です。

Q: $[-1, 1]$ で $\nu(A) = \int_A x\,dx$ のとき、$\nu^-([-1, 1])$ はいくつですか。
A: 0.5 | 1/2
E: $N = [-1, 0)$ で $\int_{-1}^0\lvert x\rvert\,dx$。
```

```proof
Q:（連鎖律）σ有限な測度で $\lambda \ll \nu \ll \mu$ なら、$\frac{d\lambda}{d\mu} = \frac{d\lambda}{d\nu}\frac{d\nu}{d\mu}$（$\mu$-a.e.）を示せ。
---
$\lambda \ll \mu$ は明らか。定理 6.8 の後半（$\int g\,d\nu = \int g\frac{d\nu}{d\mu}\,d\mu$）を $g = 1_A\frac{d\lambda}{d\nu}$ に使うと

$$\lambda(A) = \int_A\frac{d\lambda}{d\nu}\,d\nu = \int_A\frac{d\lambda}{d\nu}\frac{d\nu}{d\mu}\,d\mu$$

定理 10.1 の一意性から結論。
```

```proof
Q: $\nu$ を有限な測度とする。$\nu \ll \mu$ と、「どの $\varepsilon > 0$ にも $\delta > 0$ があって $\mu(A) < \delta \implies \nu(A) < \varepsilon$」が同値であることを示せ。
---
後者から前者は、$\mu(A) = 0$ ならどの $\varepsilon$ でも $\nu(A) < \varepsilon$。前者から後者を背理法で示します。ある $\varepsilon$ について $\mu(A_n) < 2^{-n}$、$\nu(A_n) \ge \varepsilon$ となる $A_n$ があるとし、$B = \limsup A_n$ とおきます。$\sum\mu(A_n) < \infty$ なのでボレル・カンテリ（定理 2.2）から $\mu(B) = 0$。一方 $\nu$ は有限なので上からの連続性が使えて

$$\nu(B) = \lim_k\nu\Big(\bigcup_{n \ge k}A_n\Big) \ge \varepsilon$$

$\nu \ll \mu$ に矛盾。
```

```proof
Q: $[0, 1]$ で $\lambda$ をルベーグ測度、$c$ を数え上げ測度とすると、$\lambda \ll c$ だが $\lambda(A) = \int_A f\,dc$ となる $f$ はないことを示せ。
---
$c(A) = 0$ なら $A = \varnothing$ なので $\lambda \ll c$。$f$ があれば、$A = \{x\}$ で $0 = \lambda(\{x\}) = \int_{\{x\}}f\,dc = f(x)$。よって $f = 0$ で $\lambda([0, 1]) = 0$ となり矛盾。$c$ がσ有限でないので、定理 10.1 が使えません。
```
