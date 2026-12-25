# 10. マルチンゲール

「公平な賭け」を数学にしたものがマルチンゲールです。独立性がなくても、条件付き期待値だけで、停止・不等式・収束の定理が導けます。

## 定義と例

**定義** σ加法族の増加列 $\mathcal{F}_0 \subset \mathcal{F}_1 \subset \cdots \subset \mathcal{F}$ を**フィルトレーション**（時刻 $n$ までの情報）といいます。各 $X_n$ が $\mathcal{F}_n$ 可測で積分可能で

$$E[X_{n+1} \mid \mathcal{F}_n] = X_n$$

のとき $(X_n)$ を**マルチンゲール**、$\le$ なら**優マルチンゲール**、$\ge$ なら**劣マルチンゲール**といいます。定理 9.3 (6) から $m > n$ でも $E[X_m \mid \mathcal{F}_n] = X_n$ で、特に $E X_n = E X_0$。

- $\xi_k$ が独立で $E\xi_k = 0$、$S_n = \xi_1 + \cdots + \xi_n$、$\mathcal{F}_n = \sigma(\xi_1, \dots, \xi_n)$: $S_n$ はマルチンゲール（定理 9.3 (4)(7)）
- さらに $E\xi_k^2 = \sigma^2$ なら $S_n^2 - n\sigma^2$ もマルチンゲール: $E[S_{n+1}^2 \mid \mathcal{F}_n] = S_n^2 + 2S_nE[\xi_{n+1}] + \sigma^2$
- $Z \in L^1$ なら $X_n = E[Z \mid \mathcal{F}_n]$ はマルチンゲール（ドゥーブのマルチンゲール）
- $X_n$ がマルチンゲール、$\varphi$ が凸で $\varphi(X_n) \in L^1$ なら、$\varphi(X_n)$ は劣マルチンゲール（定理 9.4）

**賭けの戦略** $H_n$ が $\mathcal{F}_{n-1}$ 可測（**可予測**、時刻 $n$ の賭け金を直前までの情報で決める）で有界なら

$$(H \cdot X)_n = \sum_{k=1}^{n}H_k(X_k - X_{k-1})$$

もマルチンゲールです。$E[H_{n+1}(X_{n+1} - X_n) \mid \mathcal{F}_n] = H_{n+1}E[X_{n+1} - X_n \mid \mathcal{F}_n] = 0$（定理 9.3 (5)）。**どう賭け方を工夫しても、公平な賭けは公平なまま**です。$H \ge 0$ なら、優マルチンゲールは優マルチンゲールのまま。

## 停止時刻

**定義** $\tau: \Omega \to \{0, 1, \dots, \infty\}$ が**停止時刻**とは、すべての $n$ で $\{\tau \le n\} \in \mathcal{F}_n$（止めるかどうかを、その時までの情報で決める）。

「初めて $a$ に達する時刻」は停止時刻ですが、「最後に $a$ にいる時刻」は先を見ないと決まらないので停止時刻ではありません。

> **定理 10.1** $X$ がマルチンゲール、$\tau$ が停止時刻なら、$X_{\tau \wedge n}$ もマルチンゲール。

**証明** $H_k = 1_{\{\tau \ge k\}}$ は $\{\tau \ge k\} = \{\tau \le k - 1\}^c \in \mathcal{F}_{k-1}$ から可予測で、$X_{\tau \wedge n} = X_0 + (H \cdot X)_n$。∎

> **定理 10.2**（任意停止定理）$X$ がマルチンゲール、$\tau$ が停止時刻で、次のどれかが成り立つなら $E X_\tau = E X_0$。
> (a) $\tau \le N$（定数）
> (b) $\tau < \infty$ a.s. で、すべての $n$ で $\lvert X_{\tau \wedge n}\rvert \le K$
> (c) $E\tau < \infty$ で、$\lvert X_n - X_{n-1}\rvert \le K$

**証明** 定理 10.1 から $E X_{\tau \wedge n} = E X_0$。(a) $n = N$。(b) $X_{\tau \wedge n} \to X_\tau$ a.s. に有界収束定理。(c) $\lvert X_{\tau \wedge n} - X_0\rvert \le \sum_{k=1}^{\tau}\lvert X_k - X_{k-1}\rvert \le K\tau$ は積分可能なので、優収束定理。∎

### 例 10-1（破産の問題）

$S_n$ を $0$ から出発する単純ランダムウォーク（$\xi_k = \pm 1$ が確率 $\frac{1}{2}$ ずつ）とし、$a, b > 0$ を整数、$\tau = \min\{n \mid S_n = -a \text{ または } b\}$ とします。

長さ $a + b$ の区間ごとに、全部 $+1$ なら必ず抜けるので、$P(\tau > k(a + b)) \le (1 - 2^{-(a+b)})^k$。よって $\tau < \infty$ a.s.、$E\tau < \infty$。$\lvert S_{\tau \wedge n}\rvert \le \max(a, b)$ なので (b) から

$$0 = E S_\tau = bP(S_\tau = b) - a(1 - P(S_\tau = b)) \implies P(S_\tau = b) = \frac{a}{a + b}$$

次に $S_n^2 - n$ に定理 10.1 を使うと $E[S_{\tau \wedge n}^2] = E[\tau \wedge n]$。左辺は有界収束定理、右辺は単調収束定理で $n \to \infty$ とすると

$$E\tau = E[S_\tau^2] = b^2\frac{a}{a + b} + a^2\frac{b}{a + b} = ab$$

## ドゥーブの不等式

> **定理 10.3**（ドゥーブの最大不等式）$X$ が 0 以上の劣マルチンゲールなら、$\lambda > 0$ で
> $$\lambda P\Big(\max_{k \le n}X_k \ge \lambda\Big) \le E\Big[X_n; \max_{k \le n}X_k \ge \lambda\Big] \le E X_n$$

**証明** $A_k = \{X_k \ge \lambda,\ X_j < \lambda\ (j < k)\} \in \mathcal{F}_k$ は互いに素で、和は左辺の事象。劣マルチンゲールなので $E[X_n \mid \mathcal{F}_k] \ge X_k$ で

$$\lambda P(A_k) \le E[X_k; A_k] \le E[X_n; A_k]$$

$k$ について足します。∎

コルモゴロフの最大不等式（定理 6.3）は、$X_k = S_k^2$ の場合です。

> **補題 10.4**（上向き横断の不等式）$X$ を劣マルチンゲール、$a < b$、$U_n$ を $X_0, \dots, X_n$ が $[a, b]$ を下から上へ横切る回数とすると
> $$(b - a)E U_n \le E(X_n - a)^+ - E(X_0 - a)^+$$

**証明** $Y_n = (X_n - a)^+$ は劣マルチンゲール（$x \mapsto (x - a)^+$ は凸で非減少）で、$X$ の $[a, b]$ の横断は $Y$ の $[0, b - a]$ の横断です。$\sigma_1 = \min\{k \mid X_k \le a\}$、$\tau_1 = \min\{k > \sigma_1 \mid X_k \ge b\}$、$\sigma_{j+1} = \min\{k > \tau_j \mid X_k \le a\}$、… とし、$H_k = 1$（ある $j$ で $\sigma_j < k \le \tau_j$）、それ以外 $0$ とすると

$$\{\sigma_j < k \le \tau_j\} = \{\sigma_j \le k - 1\} \cap \{\tau_j \le k - 1\}^c \in \mathcal{F}_{k-1}$$

なので可予測。完了した横断はそれぞれ $b - a$ 以上を稼ぎ、最後の途中の分は $Y \ge 0$ から $0$ 以上なので $(H \cdot Y)_n \ge (b - a)U_n$。$K = 1 - H \ge 0$ なので $(K \cdot Y)$ は劣マルチンゲールで $E(K \cdot Y)_n \ge 0$。$Y_n - Y_0 = (H \cdot Y)_n + (K \cdot Y)_n$ から

$$(b - a)E U_n \le E(H \cdot Y)_n \le E Y_n - E Y_0$$

∎

## 収束定理

> **定理 10.5**（マルチンゲール収束定理）$X$ が劣マルチンゲールで $\sup_n E X_n^+ < \infty$ なら、$X_n$ は a.s. で積分可能な $X_\infty$ に収束する。

**証明** $E(X_n - a)^+ \le E X_n^+ + \lvert a\rvert$ なので、補題 10.4 と単調収束定理から横断の総数 $U_\infty$ は $E U_\infty < \infty$、よって $U_\infty < \infty$ a.s.。$\{\liminf X_n < a < b < \limsup X_n\} \subset \{U_\infty = \infty\}$ は零集合で、有理数 $a < b$ について和をとると $\liminf X_n = \limsup X_n$ a.s.。$E\lvert X_n\rvert = 2E X_n^+ - E X_n \le 2\sup E X_n^+ - E X_0$ とファトゥの補題で $E\lvert X_\infty\rvert < \infty$（特に有限）。∎

0 以上の優マルチンゲールは、$-X$ に使えば必ず a.s. で収束します。

### 例 10-2（ポリアの壺）

赤1個・黒1個から始め、1個取り出して色を見て、同じ色を1個足して戻します。$n$ 回後の赤の割合を $M_n$（玉は $n + 2$ 個、赤 $R = M_n(n + 2)$ 個）とすると

$$E[M_{n+1} \mid \mathcal{F}_n] = M_n\frac{R + 1}{n + 3} + (1 - M_n)\frac{R}{n + 3} = \frac{R(R + 1) + (n + 2 - R)R}{(n + 2)(n + 3)} = M_n$$

$0 \le M_n \le 1$ なので a.s. で収束します。極限は $(0, 1)$ の一様分布です（練習問題）。

## 一様可積分なマルチンゲール

a.s. で収束しても、期待値まで収束するとは限りません。$\xi_k$ が独立で $0$ か $2$（確率 $\frac{1}{2}$ ずつ）なら $X_n = \xi_1\cdots\xi_n$ はマルチンゲールで $E X_n = 1$ ですが、$X_n \to 0$ a.s.。

> **定理 10.6** マルチンゲール $X$ について、次は同値。(1) 一様可積分 (2) $L^1$ で収束 (3) ある $Z \in L^1$ で $X_n = E[Z \mid \mathcal{F}_n]$

**証明** (1)⇒(2): 一様可積分なら $L^1$ で有界なので、定理 10.5 で a.s. 収束し、定理 5.6 で $L^1$ 収束。(2)⇒(3): $m > n$ で $E[X_m \mid \mathcal{F}_n] = X_n$。$E\lvert E[X_m \mid \mathcal{F}_n] - E[X_\infty \mid \mathcal{F}_n]\rvert \le E\lvert X_m - X_\infty\rvert \to 0$ なので $X_n = E[X_\infty \mid \mathcal{F}_n]$。(3)⇒(1): $Y = E[Z \mid \mathcal{G}]$ について $\lvert Y\rvert \le E[\lvert Z\rvert \mid \mathcal{G}]$ で $\{\lvert Y\rvert > M\} \in \mathcal{G}$ なので

$$E[\lvert Y\rvert; \lvert Y\rvert > M] \le E[\lvert Z\rvert; \lvert Y\rvert > M], \qquad P(\lvert Y\rvert > M) \le \frac{E\lvert Z\rvert}{M}$$

1つの積分可能な $\lvert Z\rvert$ について「$P(A) < \delta \implies E[\lvert Z\rvert; A] < \varepsilon$」（測度論 10章の練習問題）なので、$M > \frac{E\lvert Z\rvert}{\delta}$ なら $\mathcal{G}$ によらず $\varepsilon$ 未満。∎

> **定理 10.7**（レヴィの上向き定理）$Z \in L^1$、$\mathcal{F}_\infty = \sigma(\bigcup_n\mathcal{F}_n)$ なら、$E[Z \mid \mathcal{F}_n] \to E[Z \mid \mathcal{F}_\infty]$（a.s. かつ $L^1$）。

**証明** 定理 10.6 から $X_n = E[Z \mid \mathcal{F}_n]$ は a.s. かつ $L^1$ で $X_\infty$（$\mathcal{F}_\infty$ 可測）に収束。$A \in \mathcal{F}_n$ なら $m \ge n$ で $E[X_m; A] = E[Z; A]$ なので、$L^1$ 収束から $E[X_\infty; A] = E[Z; A]$。$E[X_\infty; A] = E[Z; A]$ となる $A$ の全体はλ系（増加列は優収束定理）で、π系 $\bigcup_n\mathcal{F}_n$ を含むので、π-λ定理から $\mathcal{F}_\infty$ を含みます。よって $X_\infty = E[Z \mid \mathcal{F}_\infty]$。∎

コルモゴロフの0-1法則（定理 4.6）もここから出ます。末尾事象 $A$ は $\mathcal{F}_n = \sigma(X_1, \dots, X_n)$ と独立なので $P(A) = P(A \mid \mathcal{F}_n) \to 1_A$ a.s.、よって $P(A) \in \{0, 1\}$。

## 練習問題

```quiz
Q: 例 10-1 で $a = 3$、$b = 7$ のとき、先に $7$ に達する確率はいくつですか。
A: 0.3 | 3/10

Q: 同じ設定で $E\tau$ はいくつですか。
A: 21

Q: 例 10-2 のポリアの壺で、$E[M_{10}]$ はいくつですか。
A: 0.5 | 1/2
E: $E M_n = E M_0 = \frac{1}{2}$。

Q: 0 以上のマルチンゲールで $E X_n = 1$ のとき、ドゥーブの不等式で $P(\max_{k \le n}X_k \ge 4)$ の上限はいくつですか。
A: 0.25 | 1/4

Q: 本文の $X_n = \xi_1\cdots\xi_n$（$\xi_k$ は $0$ か $2$）の a.s. での極限はいくつですか。
A: 0
E: $P(X_n \ne 0) = 2^{-n} \to 0$ で、一度 $0$ になれば $0$ のまま。
```

```proof
Q:（ドゥーブの $L^2$ 不等式）$X$ が 0 以上の劣マルチンゲールで $E[X_n^2] < \infty$ なら $E[\max_{k \le n}X_k^2] \le 4E[X_n^2]$ を示せ。
---
$M = \max_{k \le n}X_k$ とします。$M^2 \le \sum_k X_k^2$ なので $E M^2 < \infty$（劣マルチンゲールでは $E X_k^2 \le E X_n^2$）。測度論 8章の練習問題（$p = 2$）、定理 10.3、トネリの定理、コーシー・シュワルツから

$$E M^2 = \int_0^\infty 2\lambda P(M \ge \lambda)\,d\lambda \le \int_0^\infty 2E[X_n; M \ge \lambda]\,d\lambda = 2E[X_nM] \le 2\sqrt{E X_n^2}\sqrt{E M^2}$$

$\sqrt{E M^2}$（$0$ なら明らか）で割って2乗します。
```

```proof
Q: 例 10-2 で、$n$ 回後の赤の個数 $R_n$ は $\{1, \dots, n + 1\}$ の一様分布であることを示し、$M_\infty$ が $(0, 1)$ の一様分布であることを導け。
---
$n$ についての帰納法。$R_0 = 1$。$P(R_n = j) = \frac{1}{n + 1}$ とすると

$$P(R_{n+1} = k) = P(R_n = k - 1)\frac{k - 1}{n + 2} + P(R_n = k)\frac{n + 2 - k}{n + 2} = \frac{1}{n + 1} \cdot \frac{n + 1}{n + 2} = \frac{1}{n + 2}$$

よって $M_n = \frac{R_n}{n + 2}$ は $\{\frac{1}{n + 2}, \dots, \frac{n + 1}{n + 2}\}$ の一様分布で、$(0, 1)$ の一様分布に分布収束します。a.s. 収束は分布収束を導くので、$M_\infty$ は一様分布。
```

```proof
Q: 確率 $p \ne \frac{1}{2}$ で $+1$、$q = 1 - p$ で $-1$ のランダムウォーク $S_n$（$S_0 = 0$）で、$r = \frac{q}{p}$ とする。$r^{S_n}$ がマルチンゲールであることを示し、$-a$ より先に $b$ に達する確率を求めよ。
---
$E[r^{\xi}] = p\frac{q}{p} + q\frac{p}{q} = 1$ なので、$E[r^{S_{n+1}} \mid \mathcal{F}_n] = r^{S_n}E[r^{\xi_{n+1}}] = r^{S_n}$。例 10-1 と同じく $\tau < \infty$ a.s. で、$r^{S_{\tau \wedge n}}$ は有界なので任意停止定理 (b) から、$P_b = P(S_\tau = b)$ として

$$1 = P_br^b + (1 - P_b)r^{-a} \implies P_b = \frac{1 - r^{-a}}{r^b - r^{-a}}$$
```
