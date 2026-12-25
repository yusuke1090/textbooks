# 9. 条件付き期待値

「$\mathcal{G}$ の情報を知ったときの $X$ の予想」を、確率変数として定義します。条件にする事象の確率が $0$ でもよいように、ラドン・ニコディムの定理で作ります。

## 分割から定義へ

$\Omega$ の分割 $B_1, B_2, \dots$（$P(B_i) > 0$）が生成するσ加法族 $\mathcal{G}$ について

$$Y = \sum_i\frac{E[X; B_i]}{P(B_i)}1_{B_i}$$

は「どの $B_i$ に入ったか」を知ったときの $X$ の平均です。$Y$ は $\mathcal{G}$ 可測で、$A \in \mathcal{G}$（$B_i$ のいくつかの和）について $E[Y; A] = E[X; A]$。この2つの性質を定義にします。

> **定理 9.1** $X \in L^1(\Omega, \mathcal{F}, P)$、$\mathcal{G} \subset \mathcal{F}$ をσ加法族とする。$\mathcal{G}$ 可測で積分可能な $Y$ で
> $$E[Y; A] = E[X; A] \quad (\text{すべての } A \in \mathcal{G})$$
> となるものがあり、a.s. でただ1つ。$Y = E[X \mid \mathcal{G}]$ と書き、**条件付き期待値**という。

**証明** $\nu(A) = E[X; A]$ は $(\Omega, \mathcal{G})$ 上の有限な符号付き測度で、$P(A) = 0 \implies \nu(A) = 0$。測度論 系 10.5 を $(\Omega, \mathcal{G}, P|_\mathcal{G})$ に使うと、$\mathcal{G}$ 可測な $Y \in L^1$ で $\nu(A) = E[Y; A]$。一意性は、$Y$、$Y'$ がどちらも条件を満たせば $A = \{Y > Y'\} \in \mathcal{G}$ で $E[Y - Y'; A] = 0$、中身は $A$ で正なので $P(A) = 0$。逆も同じ。∎

## L² での見方

> **定理 9.2** $X \in L^2$ なら、$E[X \mid \mathcal{G}]$ は $X$ の閉部分空間 $L^2(\Omega, \mathcal{G}, P)$ への正射影。つまり $\mathcal{G}$ 可測な $Z \in L^2$ のうち $E[(X - Z)^2]$ を最小にするもの。

**証明** $L^2(\mathcal{G})$ は完備（測度論 定理 9.3）なので $L^2(\mathcal{F})$ の閉部分空間。射影 $Y$（測度論 定理 9.5）は $X - Y \perp L^2(\mathcal{G})$ なので、$1_A$（$A \in \mathcal{G}$）との内積から $E[X; A] = E[Y; A]$。$Y \in L^2 \subset L^1$ なので、一意性から $Y = E[X \mid \mathcal{G}]$。∎

**$\mathcal{G}$ の情報で作れる予想のうち、2乗誤差が最小のもの**が条件付き期待値です。ピタゴラスの定理から

$$E[X^2] = E\big[E[X \mid \mathcal{G}]^2\big] + E\big[(X - E[X \mid \mathcal{G}])^2\big]$$

で、両辺から $(E X)^2$ を引くと**分散の分解** $\mathrm{Var}\,X = \mathrm{Var}(E[X \mid \mathcal{G}]) + E[(X - E[X \mid \mathcal{G}])^2]$。

## 性質

> **定理 9.3** $X, Y \in L^1$、$a, b \in \mathbb{R}$ について（等式・不等式は a.s.）
> (1) $E[aX + bY \mid \mathcal{G}] = aE[X \mid \mathcal{G}] + bE[Y \mid \mathcal{G}]$
> (2) $X \le Y$ なら $E[X \mid \mathcal{G}] \le E[Y \mid \mathcal{G}]$
> (3) $E\big[E[X \mid \mathcal{G}]\big] = E X$
> (4) $X$ が $\mathcal{G}$ 可測なら $E[X \mid \mathcal{G}] = X$
> (5) $Z$ が $\mathcal{G}$ 可測で有界なら $E[ZX \mid \mathcal{G}] = ZE[X \mid \mathcal{G}]$
> (6) $\mathcal{H} \subset \mathcal{G}$ なら $E\big[E[X \mid \mathcal{G}] \mid \mathcal{H}\big] = E[X \mid \mathcal{H}]$
> (7) $X$ が $\mathcal{G}$ と独立なら $E[X \mid \mathcal{G}] = E X$

**証明** (1)(3)(4) は定義と一意性から。(2) $A = \{E[X \mid \mathcal{G}] > E[Y \mid \mathcal{G}]\} \in \mathcal{G}$ で $E[E[X \mid \mathcal{G}] - E[Y \mid \mathcal{G}]; A] = E[X - Y; A] \le 0$ なので $P(A) = 0$。(5) $Z = 1_B$（$B \in \mathcal{G}$）なら $A \in \mathcal{G}$ で

$$E[1_BE[X \mid \mathcal{G}]; A] = E[E[X \mid \mathcal{G}]; A \cap B] = E[X; A \cap B] = E[1_BX; A]$$

単関数は線形性、有界な $Z$ は単関数の一様な極限と優収束定理。(6) $A \in \mathcal{H} \subset \mathcal{G}$ なら $E[E[X \mid \mathcal{G}]; A] = E[X; A] = E[E[X \mid \mathcal{H}]; A]$。(7) $A \in \mathcal{G}$ なら定理 4.3 から $E[X; A] = E[X]P(A) = E[E X; A]$。∎

(6) は「粗い情報での予想は、細かい情報での予想をさらに粗く予想したもの」です。

> **定理 9.4**（条件付きイェンセン）$\varphi$ が凸で $\varphi(X) \in L^1$ なら $\varphi(E[X \mid \mathcal{G}]) \le E[\varphi(X) \mid \mathcal{G}]$。

**証明** 凸関数は、有理数の点での支持直線 $\ell_q(x) = a_qx + b_q$ の上限です。(2) から各 $q$ で $E[\varphi(X) \mid \mathcal{G}] \ge a_qE[X \mid \mathcal{G}] + b_q$ a.s.。$q$ は可算個なので同時に成り立ち、上限をとります。∎

特に $\lvert E[X \mid \mathcal{G}]\rvert \le E[\lvert X\rvert \mid \mathcal{G}]$、$\lVert E[X \mid \mathcal{G}]\rVert_p \le \lVert X\rVert_p$。

## 確率変数による条件付け

$E[X \mid Y] = E[X \mid \sigma(Y)]$ とします。$\sigma(Y)$ 可測なので、ドゥーブ・ディンキンの定理（測度論 定理 5.6）から、ボレル関数 $h$ で $E[X \mid Y] = h(Y)$。$h(y)$ を $E[X \mid Y = y]$ と書きます。

同時密度 $f(x, y)$ があれば、$f_Y(y) > 0$ で

$$h(y) = \frac{\int xf(x, y)\,dx}{f_Y(y)}$$

です。$B$ をボレル集合として、フビニの定理から $E[h(Y); Y \in B] = \int_B\int xf(x, y)\,dx\,dy = E[X; Y \in B]$。

### 例 9-1

$X$、$Y$ が独立同分布で積分可能なら、$E[X \mid X + Y] = \frac{X + Y}{2}$。$(X, X + Y)$ と $(Y, X + Y)$ は同じ分布なので $E[X; X + Y \in B] = E[Y; X + Y \in B]$、つまり $E[X \mid X + Y] = E[Y \mid X + Y]$。足すと (1)(4) から $X + Y$。

### 例 9-2

$X$、$Z$ が独立な標準正規、$Y = \rho X + \sqrt{1 - \rho^2}Z$ とすると、$(X, Y)$ は相関 $\rho$ の2次元正規分布で、(1)(4)(7) から

$$E[Y \mid X] = \rho X + \sqrt{1 - \rho^2}\,E[Z] = \rho X$$

回帰直線そのものです。

## 練習問題

```quiz
Q: サイコロの目 $X$、$\mathcal{G} = \sigma(\{\text{偶数}\})$ のとき、偶数の上での $E[X \mid \mathcal{G}]$ の値はいくつですか。
A: 4
E: $\frac{2 + 4 + 6}{3}$。

Q: $X$、$Y$ が独立同分布のとき、$X + Y = 6$ の上での $E[X \mid X + Y]$ の値はいくつですか。
A: 3

Q: $E X = 2.5$ のとき、$E\big[E[X \mid \mathcal{G}]\big]$ はいくつですか。
A: 2.5

Q: 例 9-2 で $\rho = 0.6$ のとき、$E[Y \mid X = 2]$ はいくつですか。
A: 1.2

Q: $\mathrm{Var}\,X = 5$、$E[(X - E[X \mid \mathcal{G}])^2] = 3$ のとき、$\mathrm{Var}(E[X \mid \mathcal{G}])$ はいくつですか。
A: 2
E: 分散の分解。
```

```proof
Q: $X \in L^2$、$Y = E[X \mid \mathcal{G}]$ で $E[X^2] = E[Y^2]$ なら、$X = Y$ a.s. を示せ。
---
ピタゴラスの定理から $E[(X - Y)^2] = E[X^2] - E[Y^2] = 0$。
```

```proof
Q: $X \ge 0$ が積分可能なら、a.s. で $\{X > 0\} \subset \{E[X \mid \mathcal{G}] > 0\}$ を示せ。
---
$A = \{E[X \mid \mathcal{G}] = 0\}$ とすると、(2) から $E[X \mid \mathcal{G}] \ge 0$ で、$A \in \mathcal{G}$。$E[X; A] = E[E[X \mid \mathcal{G}]; A] = 0$ で $X \ge 0$ なので、$A$ の上で $X = 0$ a.s.。
```

```proof
Q: $X$、$Y$ が独立、$g$ が有界ボレル関数、$h(x) = E[g(x, Y)]$ なら $E[g(X, Y) \mid X] = h(X)$ を示せ。これを使って、$X$、$Y$ が $(0, 1)$ の一様分布で独立なとき $E[\max(X, Y) \mid X]$ を求めよ。
---
$h$ はフビニの定理でボレル可測。系 4.2 から $P_{(X, Y)} = P_X \times P_Y$ なので、ボレル集合 $B$ について

$$E[g(X, Y); X \in B] = \int_B\Big(\int g(x, y)\,dP_Y(y)\Big)dP_X(x) = E[h(X); X \in B]$$

$\max(x, Y)$ では $h(x) = x \cdot x + \int_x^1 y\,dy = \frac{1 + x^2}{2}$ なので、$E[\max(X, Y) \mid X] = \frac{1 + X^2}{2}$。
```
