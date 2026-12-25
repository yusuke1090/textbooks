# 6. 大数の法則

$S_n = X_1 + \cdots + X_n$ とします。「平均 $\frac{S_n}{n}$ は期待値に近づく」を、弱い形（確率収束）から強い形（概収束）まで順に導きます。

## 弱法則

> **定理 6.1**（$L^2$ 弱法則）$X_n$ が無相関で $E X_n = \mu$、$\mathrm{Var}\,X_n \le C$ なら、$\frac{S_n}{n} \to \mu$ が $L^2$ 収束、よって確率収束。

**証明** 無相関なので分散は足し算で

$$E\Big[\Big(\frac{S_n}{n} - \mu\Big)^2\Big] = \frac{\mathrm{Var}\,S_n}{n^2} = \frac{1}{n^2}\sum_{k=1}^{n}\mathrm{Var}\,X_k \le \frac{C}{n} \to 0$$

∎

### 例 6-1（ワイエルシュトラスの近似定理）

$[0, 1]$ 上の連続関数 $f$ は多項式で一様に近似できます。$S_n$ を成功確率 $x$ の二項分布として、**バーンスタイン多項式**

$$B_n(x) = E\Big[f\Big(\frac{S_n}{n}\Big)\Big] = \sum_{k=0}^{n}f\Big(\frac{k}{n}\Big)\binom{n}{k}x^k(1 - x)^{n-k}$$

を考えます。$\varepsilon > 0$ に対し、一様連続性から $\lvert s - x\rvert < \delta \implies \lvert f(s) - f(x)\rvert < \varepsilon$ となる $\delta$ をとると、チェビシェフの不等式から

$$\lvert B_n(x) - f(x)\rvert \le \varepsilon + 2\lVert f\rVert_\infty P\Big(\Big\lvert\frac{S_n}{n} - x\Big\rvert \ge \delta\Big) \le \varepsilon + 2\lVert f\rVert_\infty\frac{x(1 - x)}{n\delta^2} \le \varepsilon + \frac{\lVert f\rVert_\infty}{2n\delta^2}$$

右辺は $x$ によらないので、一様に $B_n \to f$。

## 4次の積率による強法則

> **定理 6.2** $X_n$ が独立同分布で $E[X_1^4] < \infty$ なら、$\frac{S_n}{n} \to E X_1$ a.s.

**証明** $E X_1 = 0$ としてよい。$E[S_n^4] = \sum E[X_iX_jX_kX_l]$ で、独立性から1つの添字だけ1回出る項は $0$。残るのは $E[X_i^4]$ の $n$ 項と、2つの添字が2回ずつの $3n(n - 1)$ 項なので

$$E[S_n^4] = nE[X_1^4] + 3n(n - 1)(E[X_1^2])^2 \le Cn^2$$

マルコフの不等式から $P(\lvert\frac{S_n}{n}\rvert > \varepsilon) \le \frac{Cn^2}{n^4\varepsilon^4}$ は和が有限なので、ボレル・カンテリ I から a.s. で十分大きい $n$ では $\lvert\frac{S_n}{n}\rvert \le \varepsilon$。$\varepsilon = \frac{1}{m}$（可算個）で結論。∎

## コルモゴロフの強法則

積率の条件を $E\lvert X_1\rvert < \infty$ まで弱めます。道具は、ランダムな級数の収束です。

> **定理 6.3**（コルモゴロフの最大不等式）$X_k$ が独立で $E X_k = 0$、$E[X_k^2] < \infty$ なら
> $$P\Big(\max_{k \le n}\lvert S_k\rvert \ge t\Big) \le \frac{\mathrm{Var}\,S_n}{t^2}$$

**証明** $A_k = \{\lvert S_k\rvert \ge t,\ \lvert S_j\rvert < t\ (j < k)\}$ は互いに素で、和が左辺の事象。$S_k1_{A_k}$ は $X_1, \dots, X_k$ の関数で $S_n - S_k$ と独立なので、定理 4.3 から $E[S_k(S_n - S_k); A_k] = 0$。よって

$$E[S_n^2] \ge \sum_k E[S_n^2; A_k] \ge \sum_k E[S_k^2 + 2S_k(S_n - S_k); A_k] = \sum_k E[S_k^2; A_k] \ge t^2\sum_k P(A_k)$$

∎

チェビシェフの不等式と同じ右辺で、**最大値**が抑えられるのが要点です。

> **定理 6.4** $X_n$ が独立で $E X_n = 0$、$\sum_n\mathrm{Var}\,X_n < \infty$ なら、$\sum_n X_n$ は a.s. で収束する。

**証明** 最大不等式で $N \to \infty$ とすると

$$P\Big(\sup_{k > m}\lvert S_k - S_m\rvert > \varepsilon\Big) \le \frac{1}{\varepsilon^2}\sum_{k > m}\mathrm{Var}\,X_k \xrightarrow{m \to \infty} 0$$

$W_m = \sup_{j, k \ge m}\lvert S_j - S_k\rvert \le 2\sup_{k > m}\lvert S_k - S_m\rvert$ は $m$ について減少し、極限 $W$ は $P(W > 2\varepsilon) \le P(W_m > 2\varepsilon) \to 0$ を満たすので $W = 0$ a.s.。つまり $(S_n)$ は a.s. でコーシー列。∎

たとえば、公平な符号 $\pm 1$ をつけた調和級数 $\sum\frac{\pm 1}{n}$ は a.s. で収束します。

> **補題 6.5**（クロネッカーの補題）$0 < a_n \uparrow \infty$、$\sum_n\frac{x_n}{a_n}$ が収束するなら、$\frac{1}{a_n}\sum_{k=1}^{n}x_k \to 0$。

**証明** $b_n = \sum_{k \le n}\frac{x_k}{a_k} \to b$、$b_0 = 0$ とします。アーベルの総和法で

$$\sum_{k=1}^{n}x_k = \sum_{k=1}^{n}a_k(b_k - b_{k-1}) = a_nb_n - \sum_{k=1}^{n-1}(a_{k+1} - a_k)b_k$$

$a_n$ で割ると、2項目は重み $a_{k+1} - a_k \ge 0$（和は $a_n - a_1$）での $b_k$ の平均なので $b$ に収束し、全体は $b - b = 0$ に収束します。∎

> **定理 6.6**（コルモゴロフの強法則）$X_n$ が独立同分布で $E\lvert X_1\rvert < \infty$ なら、$\frac{S_n}{n} \to E X_1$ a.s.

**証明** 打ち切り $Y_k = X_k1_{\{\lvert X_k\rvert \le k\}}$ を使います。

(1) 命題 3.1 から $\sum_k P(X_k \ne Y_k) = \sum_k P(\lvert X_1\rvert > k) \le E\lvert X_1\rvert < \infty$。ボレル・カンテリ I から、a.s. で有限個の $k$ を除き $X_k = Y_k$ なので、$Y_k$ について示せば十分です。

(2) 優収束定理で $E Y_k = E[X_1; \lvert X_1\rvert \le k] \to E X_1$、よってその平均も $\frac{1}{n}\sum_{k \le n}E Y_k \to E X_1$。

(3) $\sum_{k \ge \max(1, \lvert x\rvert)}\frac{1}{k^2} \le \frac{2}{\max(1, \lvert x\rvert)}$ とトネリの定理（和と期待値の交換）から

$$\sum_k\frac{\mathrm{Var}\,Y_k}{k^2} \le \sum_k\frac{E[X_1^2; \lvert X_1\rvert \le k]}{k^2} = E\Big[X_1^2\sum_{k \ge \lvert X_1\rvert}\frac{1}{k^2}\Big] \le 2E\lvert X_1\rvert < \infty$$

定理 6.4 から $\sum_k\frac{Y_k - E Y_k}{k}$ は a.s. で収束し、補題 6.5（$a_k = k$）で $\frac{1}{n}\sum_{k \le n}(Y_k - E Y_k) \to 0$ a.s.。(2) と合わせて結論。∎

$E\lvert X_1\rvert = \infty$ なら $\frac{S_n}{n}$ は収束しません（練習問題）。積分可能性はちょうど必要十分です。

## 練習問題

```quiz
Q: 公平なコインを $n = 100$ 回投げ、表の割合を $\frac{S_n}{n}$ とする。チェビシェフの不等式で $P(\lvert\frac{S_n}{n} - \frac{1}{2}\rvert \ge 0.1)$ の上限はいくつですか。
A: 0.25 | 1/4
E: $\frac{1/4}{100 \times 0.01}$。

Q: $X_n$ が $(0, 1)$ の一様分布で独立同分布のとき、$\frac{S_n}{n}$ の a.s. での極限はいくつですか。
A: 0.5 | 1/2

Q: 同じ $X_n$ で、$\frac{1}{n}\sum_{k \le n}X_k^2$ の a.s. での極限はいくつですか（小数第3位まで）。
A: 0.333 | 1/3

Q: $X_i = \pm 1$（確率 $\frac{1}{2}$ ずつ）が独立のとき、$E[S_2^4]$ はいくつですか。
A: 8
E: $nE[X^4] + 3n(n - 1) = 2 + 6$。

Q: $X_n$ が $(0, 1)$ の一様分布で独立同分布のとき、$(X_1X_2\cdots X_n)^{1/n}$ の a.s. での極限はいくつですか（小数第3位まで）。
A: 0.368 | 1/e
E: 対数をとると $\frac{1}{n}\sum\log X_k \to E[\log X_1] = -1$。
```

```proof
Q: $X_n$ が独立同分布で $E\lvert X_1\rvert = \infty$ なら、$\frac{S_n}{n}$ は a.s. で（有限の値に）収束しないことを示せ。
---
命題 3.1 から $\sum_n P(\lvert X_1\rvert \ge n) \ge E\lvert X_1\rvert - 1 = \infty$。独立なので定理 4.5 から、a.s. で $\lvert X_n\rvert \ge n$ が無限回起こります。一方 $\frac{S_n}{n} \to L$（有限）なら

$$\frac{X_n}{n} = \frac{S_n}{n} - \frac{n - 1}{n}\cdot\frac{S_{n-1}}{n - 1} \to L - L = 0$$

となり矛盾。
```

```proof
Q: $X_i > 0$ が独立同分布で $E X_1 = \mu \in (0, \infty)$、$N_t = \max\{n \mid S_n \le t\}$ とすると、$\frac{N_t}{t} \to \frac{1}{\mu}$ a.s.（$t \to \infty$）を示せ。
---
$S_n < \infty$ なので $N_t \to \infty$（$t \to \infty$）。定義から $S_{N_t} \le t < S_{N_t + 1}$ なので

$$\frac{S_{N_t}}{N_t} \le \frac{t}{N_t} < \frac{S_{N_t + 1}}{N_t + 1}\cdot\frac{N_t + 1}{N_t}$$

強法則から両端は a.s. で $\mu$ に収束するので、$\frac{t}{N_t} \to \mu$。
```

```proof
Q: $X_n$ が独立同分布で $E X_1 = 0$、$E[X_1^2] = 1$ なら、$a > \frac{1}{2}$ で $\sum_n\frac{X_n}{n^a}$ が a.s. で収束することを示せ。また $\frac{S_n}{n^a} \to 0$ a.s. を示せ。
---
$\sum_n\mathrm{Var}\frac{X_n}{n^a} = \sum_n n^{-2a} < \infty$ なので定理 6.4。後半は補題 6.5 を $a_n = n^a$ に使います。
```
