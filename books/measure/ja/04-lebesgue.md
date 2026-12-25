# 4. ルベーグ測度

区間の長さを、3章の拡張定理で $\mathcal{B}(\mathbb{R})$ 全体に広げます。少し一般に、単調な関数 $F$ で「区間 $(a, b]$ の重さ $= F(b) - F(a)$」とする測度を作ります。$F(x) = x$ がルベーグ測度、確率論では $F$ が分布関数です。

## 区間の有限加法族

$F: \mathbb{R} \to \mathbb{R}$ を単調非減少で右連続とし、$F(\pm\infty) = \lim_{x \to \pm\infty}F(x)$（$\pm\infty$ でもよい）とします。1章の有限加法族 $\mathcal{A}_0$（$(a, b]$ 型の区間の有限個の互いに素な和。$-\infty \le a < b \le \infty$、$(a, \infty]$ は $(a, \infty)$ と読む）の上で

$$\mu_0\Big(\bigcup_{i=1}^{m}(a_i, b_i]\Big) = \sum_{i=1}^{m}\big(F(b_i) - F(a_i)\big)$$

と決めます。1つの区間を有限個に分けると、端点を並べて $a = c_0 < c_1 < \cdots < c_k = b$ とすれば和は $F(b) - F(a)$ に縮む（望遠鏡和）ので、2つの書き方を共通の細分で比べれば、$\mu_0$ は書き方によらず決まり、有限加法的です。有限加法性から、$\mathcal{A}_0$ の上で単調・有限劣加法的でもあります（定理 2.1 の証明と同じ）。

> **補題 4.1** $\mu_0$ は $\mathcal{A}_0$ 上の前測度。

**証明** $A = \bigcup_n A_n$（互いに素、すべて $\mathcal{A}_0$）なら、$A$ と $A_n$ を区間に分け、区間どうしの共通部分（また $(a, b]$ 型）に分ければ、**1つの区間 $(a, b] = \bigcup_n (a_n, b_n]$（互いに素）の場合**に帰着します。

**$\ge$**: どの $N$ でも $(a_1, b_1], \dots, (a_N, b_N]$ は $(a, b]$ の中の互いに素な区間なので、有限加法性と単調性で $\sum_{n \le N}(F(b_n) - F(a_n)) \le F(b) - F(a)$。

**$\le$**: まず $a$、$b$ が有限のとき。$\varepsilon > 0$ とします。$F$ の右連続性から

$$F(a + \delta) < F(a) + \varepsilon, \qquad F(b_n + \delta_n) < F(b_n) + \varepsilon 2^{-n}$$

となる $\delta > 0$（$a + \delta < b$）、$\delta_n > 0$ がとれます。**コンパクト集合** $[a + \delta, b]$ は開区間 $(a_n, b_n + \delta_n)$ で覆われるので、有限個 $n \le N$ で覆えます。すると $(a + \delta, b] \subset \bigcup_{n \le N}(a_n, b_n + \delta_n]$ で、有限劣加法性から

$$F(b) - F(a + \delta) \le \sum_{n \le N}\big(F(b_n + \delta_n) - F(a_n)\big) \le \sum_{n=1}^{\infty}\big(F(b_n) - F(a_n)\big) + \varepsilon$$

よって $F(b) - F(a) \le \sum_n(F(b_n) - F(a_n)) + 2\varepsilon$。$a = -\infty$ や $b = \infty$ のときは、$(a, b] \cap (-M, M]$ に今の結果を使い（右辺は小さくなるだけ）、$M \to \infty$。∎

**コンパクト性（ハイネ・ボレル）で無限個を有限個に減らす**ところが、この補題の核心です。

> **定理 4.2** 単調非減少で右連続な $F$ について、$\mathcal{B}(\mathbb{R})$ 上の測度 $\mu_F$ で、すべての $a < b$ について $\mu_F((a, b]) = F(b) - F(a)$ となるものが、ただ1つある。

**証明** 補題 4.1 と拡張定理（定理 3.2）で存在。$\mu_0((-n, n]) < \infty$ でσ有限なので一意。∎

$\mu_F$ を**ルベーグ・スティルチェス測度**、$F(x) = x$ のときの $\lambda$ を**ルベーグ測度**、定理 3.1 の $\mathcal{M}$ の元を**ルベーグ可測集合**といいます。上からの連続性（$(x - \frac{1}{n}, x] \downarrow \{x\}$）から

$$\mu_F(\{x\}) = F(x) - F(x-)$$

で、$F$ のとびが点の重さです。逆に、有界な区間で有限な $\mathcal{B}(\mathbb{R})$ 上の測度 $\mu$ は、$F(x) = \mu((0, x])$（$x \ge 0$）、$-\mu((x, 0])$（$x < 0$）とおけば $\mu = \mu_F$ です（定理 2.3）。

## ルベーグ測度の性質

> **命題 4.3** (1) $\lambda(\{x\}) = 0$。可算集合の測度は 0。特に $\lambda(\mathbb{Q}) = 0$
> (2) $A \in \mathcal{B}(\mathbb{R})$、$t \in \mathbb{R}$ なら $\lambda(A + t) = \lambda(A)$（平行移動で変わらない）
> (3) $c \ne 0$ なら $\lambda(cA) = \lvert c\rvert\lambda(A)$

**証明** (1) $\lambda(\{x\}) = x - x = 0$。可算集合は可算加法性。(2) $x \mapsto x + t$ は同相写像なので開集合を開集合に移し、ボレル集合をボレル集合に移します。$\nu(A) = \lambda(A + t)$ は測度で、$\nu((a, b]) = (b + t) - (a + t) = b - a$。定理 4.2 の一意性で $\nu = \lambda$。(3) $\nu(A) = \lambda(cA)/\lvert c\rvert$ について、$c > 0$ なら $c(a, b] = (ca, cb]$、$c < 0$ なら $[cb, ca)$ で、(1) から長さはどちらも $\lvert c\rvert(b - a)$。同じく一意性。∎

外測度 $\lambda^*$ も被覆をずらせば平行移動で変わらないので、ルベーグ可測集合の全体 $\mathcal{M}$ も、その上の $\lambda$ も平行移動で変わりません。

### 例 4-1（カントール集合）

$C_0 = [0, 1]$ から真ん中の $\frac{1}{3}$ の開区間を取り除いて $C_1 = [0, \frac{1}{3}] \cup [\frac{2}{3}, 1]$、各区間で同じことをくり返して $C_n$（長さ $3^{-n}$ の区間 $2^n$ 個）とし、$C = \bigcap_n C_n$ とします。

$$\lambda(C) \le \lambda(C_n) = \Big(\frac{2}{3}\Big)^n \to 0$$

なので $\lambda(C) = 0$。一方 $C$ は、3進展開で 0 と 2 だけを使う数の全体で、$0, 2$ の列と2進の $0, 1$ の列の対応から $[0, 1]$ と同じ濃度（非可算）です。**非可算でも測度 0** の集合があります。

## 正則性

> **定理 4.4** ルベーグ可測集合 $A$ について
> $$\lambda(A) = \inf\{\lambda(U) \mid U \supset A,\ U \text{ は開集合}\} = \sup\{\lambda(K) \mid K \subset A,\ K \text{ はコンパクト}\}$$

**証明** **外から**: $\lambda(A) < \infty$ としてよい。$\lambda(A) = \lambda^*(A)$ なので、区間の被覆 $A \subset \bigcup(a_n, b_n]$ で $\sum(b_n - a_n) \le \lambda(A) + \varepsilon$ となるものがあります。$U = \bigcup(a_n, b_n + \varepsilon 2^{-n})$ は $A$ を含む開集合で、$\lambda(U) \le \lambda(A) + 2\varepsilon$。

**内から**: まず $A \subset [-M, M]$ のとき。$[-M, M] \setminus A$ に「外から」を使い、開集合 $U \supset [-M, M] \setminus A$、$\lambda(U) \le \lambda([-M, M] \setminus A) + \varepsilon$ をとります。$K = [-M, M] \setminus U$ は有界閉集合でコンパクト、$K \subset A$ で

$$\lambda(K) \ge 2M - \lambda(U) \ge 2M - \lambda([-M, M] \setminus A) - \varepsilon = \lambda(A) - \varepsilon$$

一般の $A$ は、$A \cap [-M, M] \uparrow A$ と下からの連続性。∎

## 可測でない集合

> **定理 4.5**（ヴィタリ）$[0, 1]$ には、ルベーグ可測でない部分集合がある。

**証明** $x \sim y \iff x - y \in \mathbb{Q}$ は $[0, 1]$ の同値関係です。各同値類から1つずつ選んだ集合を $V$ とします（**選択公理**）。$Q = \mathbb{Q} \cap [-1, 1]$ とおくと

- $q \ne q'$（$\in Q$）なら $(V + q) \cap (V + q') = \emptyset$: $v + q = v' + q'$ なら $v - v' \in \mathbb{Q}$ で同じ類なので $v = v'$、すると $q = q'$
- $[0, 1] \subset \bigcup_{q \in Q}(V + q) \subset [-1, 2]$: $x \in [0, 1]$ の類の代表 $v$ について $x - v \in Q$

$V$ が可測なら、平行移動で変わらないので $\lambda(V + q) = \lambda(V)$。$Q$ は可算なので可算加法性から

$$1 \le \sum_{q \in Q}\lambda(V) \le 3$$

$\lambda(V) = 0$ なら左が成り立たず、$\lambda(V) > 0$ なら和が $\infty$ で右が成り立たない。矛盾。∎

だから測度は、すべての部分集合ではなく、σ加法族の上で考えます。

## 練習問題

```quiz
Q: $\lambda(\mathbb{Q} \cap [0, 1])$ はいくつですか。
A: 0

Q: $\lambda\left(\bigcup_{n \ge 1}(n, n + 2^{-n})\right)$ はいくつですか。
A: 1
E: 互いに素なので $\sum 2^{-n} = 1$。

Q: カントール集合を作るときに $[0, 1]$ から取り除く開区間の長さの合計はいくつですか。
A: 1
E: $\frac{1}{3} + \frac{2}{9} + \frac{4}{27} + \cdots = \frac{1/3}{1 - 2/3} = 1$。

Q: $F(x) = x + 1_{[0, \infty)}(x)$ のとき、$\mu_F([0, 1])$ はいくつですか。
A: 2
E: $\mu_F = \lambda + \delta_0$ です。$\mu_F(\{0\}) = F(0) - F(0-) = 1$ と長さ 1。

Q: $F(x) = \lfloor x\rfloor$（$x$ 以下の最大の整数）のとき、$\mu_F((0, 3.5])$ はいくつですか。
A: 3
E: $F(3.5) - F(0) = 3$。$\mu_F$ は整数の点に重さ 1 を置いた測度です。
```

```proof
Q: 有限測度 $\mu$ について、$F(x) = \mu((-\infty, x])$ は右連続で、$\mu(\{x\}) = F(x) - F(x-)$ であることを示せ。
---
$x_n \downarrow x$ なら $(-\infty, x_n] \downarrow (-\infty, x]$ で、$\mu$ は有限なので上からの連続性から $F(x_n) \to F(x)$。$F$ は単調なので、これで右連続です。$x_n \uparrow x$（$x_n < x$）なら $(-\infty, x_n] \uparrow (-\infty, x)$ で、下からの連続性から $F(x-) = \mu((-\infty, x))$。よって $\mu(\{x\}) = \mu((-\infty, x]) - \mu((-\infty, x)) = F(x) - F(x-)$。
```

```proof
Q: 可算集合 $\{x_1, x_2, \dots\}$ のルベーグ外測度が 0 であることを、区間の被覆で直接示せ。
---
$\varepsilon > 0$ について、$x_n \in (x_n - \varepsilon 2^{-n-1}, x_n + \varepsilon 2^{-n-1}]$ なので

$$\lambda^*(\{x_1, x_2, \dots\}) \le \sum_n \varepsilon 2^{-n} = \varepsilon$$

$\varepsilon$ は任意なので 0。カントール集合（例 4-1）から、逆（測度 0 なら可算）は成り立ちません。
```

```proof
Q: ルベーグ可測集合 $A$ について、$f(x) = \lambda(A \cap (-\infty, x])$（$\lambda(A) < \infty$）は $\lvert f(x) - f(y)\rvert \le \lvert x - y\rvert$ を満たすことを示せ。
---
$x < y$ なら、$(-\infty, y] = (-\infty, x] \cup (x, y]$ で

$$0 \le f(y) - f(x) = \lambda(A \cap (x, y]) \le \lambda((x, y]) = y - x$$

特に $f$ は連続で、中間値の定理から、$0 \le c \le \lambda(A)$ のどの $c$ にも $\lambda(B) = c$ となる可測な $B \subset A$ があります。
```
