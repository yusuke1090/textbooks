# 10. 統計・機械学習とのつながり

「統計の教科書」の回帰分析と、「機械学習の教科書」の主成分分析・特異値分解は、9章までの定理でできています。この章では、それを導きます。

## 最小二乗法

データ $(x_k, y_k)$（$k = 1, \dots, n$）に直線 $y = \beta_0 + \beta_1x$ を当てはめるには

$$X = \begin{pmatrix} 1 & x_1 \\ \vdots & \vdots \\ 1 & x_n \end{pmatrix}, \qquad \boldsymbol{y} = \begin{pmatrix} y_1 \\ \vdots \\ y_n \end{pmatrix}, \qquad \boldsymbol{\beta} = \begin{pmatrix} \beta_0 \\ \beta_1 \end{pmatrix}$$

として $X\boldsymbol{\beta} = \boldsymbol{y}$ を解きたいのですが、$n > 2$ ではふつう解がありません（定理 4.3）。そこで**残差の2乗和** $\lvert\boldsymbol{y} - X\boldsymbol{\beta}\rvert^2$ を最小にします。説明変数が増えても、$X$ を $n \times p$ にするだけです。

> **補題 10.1** 実行列 $X$ について $\mathrm{Ker}\,{}^tXX = \mathrm{Ker}\,X$。特に、$X$ の列が1次独立なら ${}^tXX$ は正則。

**証明** $X\boldsymbol{v} = \boldsymbol{0}$ なら ${}^tXX\boldsymbol{v} = \boldsymbol{0}$。逆に ${}^tXX\boldsymbol{v} = \boldsymbol{0}$ なら

$$0 = {}^t\boldsymbol{v}\,{}^tXX\boldsymbol{v} = {}^t(X\boldsymbol{v})(X\boldsymbol{v}) = \lvert X\boldsymbol{v}\rvert^2$$

で $X\boldsymbol{v} = \boldsymbol{0}$。列が1次独立なら $\mathrm{Ker}\,X = \{\boldsymbol{0}\}$ なので、${}^tXX$ は正則（定理 4.5）。∎

> **定理 10.2** $X$ を $n \times p$、列が1次独立とする。$\lvert\boldsymbol{y} - X\boldsymbol{\beta}\rvert^2$ を最小にする $\boldsymbol{\beta}$ はただ1つで、**正規方程式** ${}^tXX\boldsymbol{\beta} = {}^tX\boldsymbol{y}$ の解
> $$\hat{\boldsymbol{\beta}} = ({}^tXX)^{-1}\,{}^tX\boldsymbol{y}$$

**証明** $\boldsymbol{r} = \boldsymbol{y} - X\hat{\boldsymbol{\beta}}$ とおくと、${}^tX\boldsymbol{r} = {}^tX\boldsymbol{y} - {}^tXX\hat{\boldsymbol{\beta}} = \boldsymbol{0}$。これは $\boldsymbol{r}$ が $X$ のどの列とも直交する、つまり $\boldsymbol{r} \in (\mathrm{Im}\,X)^\perp$ ということです。任意の $\boldsymbol{\beta}$ で

$$\boldsymbol{y} - X\boldsymbol{\beta} = \boldsymbol{r} + X(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})$$

の後の項は $\mathrm{Im}\,X$ の元なので、三平方の定理から

$$\lvert\boldsymbol{y} - X\boldsymbol{\beta}\rvert^2 = \lvert\boldsymbol{r}\rvert^2 + \lvert X(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta})\rvert^2 \ge \lvert\boldsymbol{r}\rvert^2$$

等号は $X(\hat{\boldsymbol{\beta}} - \boldsymbol{\beta}) = \boldsymbol{0}$、列が1次独立なので $\boldsymbol{\beta} = \hat{\boldsymbol{\beta}}$ のときだけ。∎

$X\hat{\boldsymbol{\beta}}$ は $\boldsymbol{y}$ の $\mathrm{Im}\,X$ への正射影で、定理 9.3 (2) そのものです。正射影の行列は $H = X({}^tXX)^{-1}\,{}^tX$ になります。

### 例題 10-1

データ $(1, 2)$、$(2, 3)$、$(3, 5)$、$(4, 6)$ に直線を当てはめよ。

**解答**

$${}^tXX = \begin{pmatrix} 4 & 10 \\ 10 & 30 \end{pmatrix}, \qquad {}^tX\boldsymbol{y} = \begin{pmatrix} 16 \\ 47 \end{pmatrix}, \qquad \hat{\boldsymbol{\beta}} = \frac{1}{20}\begin{pmatrix} 30 & -10 \\ -10 & 4 \end{pmatrix}\begin{pmatrix} 16 \\ 47 \end{pmatrix} = \begin{pmatrix} 0.5 \\ 1.4 \end{pmatrix}$$

直線は $y = 0.5 + 1.4x$。当てはめた値は $1.9, 3.3, 4.7, 6.1$ で、残差は

$$\boldsymbol{r} = (0.1, -0.3, 0.3, -0.1), \qquad {}^tX\boldsymbol{r} = \begin{pmatrix} 0.1 - 0.3 + 0.3 - 0.1 \\ 0.1 - 0.6 + 0.9 - 0.4 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}$$

と、たしかに $X$ の列と直交しています。

![最小二乗法。残差（赤い点線）の2乗の合計がいちばん小さい直線](images/least-squares.svg)

### 多重共線性

説明変数 $x$、$z$ を平均 0・分散 1 にそろえ、相関係数を $\rho$ とすると（切片は除く）

$${}^tXX = n\begin{pmatrix} 1 & \rho \\ \rho & 1 \end{pmatrix}, \qquad ({}^tXX)^{-1} = \frac{1}{n(1 - \rho^2)}\begin{pmatrix} 1 & -\rho \\ -\rho & 1 \end{pmatrix}$$

「統計の教科書」8章の $V[\hat{\boldsymbol{\beta}}] = \sigma^2({}^tXX)^{-1}$ から、$V[\hat{\beta}_x] = \frac{\sigma^2}{n} \cdot \frac{1}{1 - \rho^2}$。この $\frac{1}{1 - \rho^2}$ が **VIF** です。$\lvert\rho\rvert \to 1$ で、$\frac{1}{n}{}^tXX$ の固有値 $1 \pm \rho$ の小さいほうが 0 に近づき、${}^tXX$ は正則でなくなりかけ、$\hat{\boldsymbol{\beta}}$ がぶれます。

## 主成分分析

$p$ 項目のデータ $\boldsymbol{y}_1, \dots, \boldsymbol{y}_n \in \mathbb{R}^p$ から平均を引いておき（$\sum_k\boldsymbol{y}_k = \boldsymbol{0}$）、これを行に並べた $n \times p$ 行列を $Y$ とします。

$$C = \frac{1}{n}\,{}^tYY, \qquad C_{ij} = \frac{1}{n}\sum_k y_{ki}\,y_{kj}$$

が**分散共分散行列**です（$\frac{1}{n - 1}$ で割っても、固有値が定数倍になるだけ）。$C$ は対称で、固有値は 0 以上（9章の練習問題 5）。固有値を $\lambda_1 \ge \cdots \ge \lambda_p \ge 0$、正規直交な固有ベクトルを $\boldsymbol{u}_1, \dots, \boldsymbol{u}_p$ とします。

> **定理 10.3** 単位ベクトル $\boldsymbol{w}$ の方向へ射影した値 $\boldsymbol{w} \cdot \boldsymbol{y}_k$ の分散は ${}^t\boldsymbol{w}C\boldsymbol{w}$。
> (1) これを最大にする $\boldsymbol{w}$ は $\boldsymbol{u}_1$ で、最大値は $\lambda_1$
> (2) $\boldsymbol{w} \perp \boldsymbol{u}_1, \dots, \boldsymbol{u}_{j-1}$ の中での最大は $\boldsymbol{w} = \boldsymbol{u}_j$、最大値は $\lambda_j$
> (3) 全体の分散 $\frac{1}{n}\sum_k\lvert\boldsymbol{y}_k\rvert^2 = \mathrm{tr}\,C = \lambda_1 + \cdots + \lambda_p$

**証明** 平均が 0 なので射影の平均も 0、分散は

$$\frac{1}{n}\sum_k(\boldsymbol{w} \cdot \boldsymbol{y}_k)^2 = \frac{1}{n}\sum_k{}^t\boldsymbol{w}\,\boldsymbol{y}_k\,{}^t\boldsymbol{y}_k\,\boldsymbol{w} = {}^t\boldsymbol{w}\Big(\frac{1}{n}\sum_k\boldsymbol{y}_k\,{}^t\boldsymbol{y}_k\Big)\boldsymbol{w} = {}^t\boldsymbol{w}C\boldsymbol{w}$$

（$\sum_k\boldsymbol{y}_k\,{}^t\boldsymbol{y}_k = {}^tYY$）。(1) は定理 9.6 (2)。(2) $\boldsymbol{w} = \sum_i c_i\boldsymbol{u}_i$ と書くと、条件は $c_1 = \cdots = c_{j-1} = 0$ で、$\sum c_i^2 = 1$ なので

$${}^t\boldsymbol{w}C\boldsymbol{w} = \sum_{i \ge j}\lambda_ic_i^2 \le \lambda_j\sum_{i \ge j}c_i^2 = \lambda_j$$

(3) 1つめの等号は $C$ の対角成分の和そのもの、2つめは定理 8.2。∎

$\boldsymbol{u}_j$ を**第 $j$ 主成分**の軸、$\lambda_j / \mathrm{tr}\,C$ を**寄与率**といいます。なお三平方の定理で

$$\sum_k\lvert\boldsymbol{y}_k - (\boldsymbol{w} \cdot \boldsymbol{y}_k)\boldsymbol{w}\rvert^2 = \sum_k\lvert\boldsymbol{y}_k\rvert^2 - \sum_k(\boldsymbol{w} \cdot \boldsymbol{y}_k)^2$$

なので、分散を最大にする直線は、点からの距離の2乗和を最小にする直線でもあります。

### 例題 10-2

平均を引いたデータ $(-4, -2)$、$(-2, 0)$、$(2, 2)$、$(4, 0)$ の主成分を求めよ。

**解答**

$$C = \frac{1}{4}\begin{pmatrix} 16 + 4 + 4 + 16 & 8 + 0 + 4 + 0 \\ 8 + 0 + 4 + 0 & 4 + 0 + 4 + 0 \end{pmatrix} = \begin{pmatrix} 10 & 3 \\ 3 & 2 \end{pmatrix}$$

$\varphi_C = \lambda^2 - 12\lambda + 11 = (\lambda - 11)(\lambda - 1)$。

- $\lambda_1 = 11$: $-x + 3y = 0$ より $\boldsymbol{u}_1 = \frac{1}{\sqrt{10}}(3, 1)$
- $\lambda_2 = 1$: $\boldsymbol{u}_2 = \frac{1}{\sqrt{10}}(1, -3)$

寄与率は $\frac{11}{12} \approx 0.92$。第1主成分の値 $\boldsymbol{u}_1 \cdot \boldsymbol{y}_k$ は $\frac{1}{\sqrt{10}}(-14, -6, 8, 12)$ で、その分散は $\frac{196 + 36 + 64 + 144}{4 \cdot 10} = 11 = \lambda_1$。2次元のデータを、1つの数でばらつきの 92% まで表せます。

## 特異値分解

> **定理 10.4** $A$ を $m \times n$ の実行列、$\mathrm{rank}\,A = r$ とする。直交行列 $U$（$m$ 次）、$V$（$n$ 次）と $\sigma_1 \ge \cdots \ge \sigma_r > 0$ があって
> $$A = U\Sigma\,{}^tV = \sum_{i=1}^{r}\sigma_i\,\boldsymbol{u}_i\,{}^t\boldsymbol{v}_i$$
> $\Sigma$ は $(i, i)$ 成分が $\sigma_i$（$i \le r$）で他は 0 の $m \times n$ 行列。$\sigma_i$ を**特異値**という。

**証明** ${}^tAA$ は $n$ 次の対称行列で、固有値は 0 以上（9章の練習問題 5）。正規直交な固有ベクトル $\boldsymbol{v}_1, \dots, \boldsymbol{v}_n$ を、固有値の大きい順にとります。補題 10.1 から $\mathrm{rank}\,{}^tAA = \mathrm{rank}\,A = r$ なので、正の固有値はちょうど $r$ 個で、$\sigma_1^2 \ge \cdots \ge \sigma_r^2 > 0$ と書けます。

$i > r$ では $\lvert A\boldsymbol{v}_i\rvert^2 = {}^t\boldsymbol{v}_i\,{}^tAA\boldsymbol{v}_i = 0$ で $A\boldsymbol{v}_i = \boldsymbol{0}$。$i \le r$ で $\boldsymbol{u}_i = \frac{1}{\sigma_i}A\boldsymbol{v}_i$ とおくと

$$\boldsymbol{u}_i \cdot \boldsymbol{u}_j = \frac{{}^t\boldsymbol{v}_i\,{}^tAA\boldsymbol{v}_j}{\sigma_i\sigma_j} = \frac{\sigma_j^2\,\delta_{ij}}{\sigma_i\sigma_j} = \delta_{ij}$$

で正規直交。これを $\mathbb{R}^m$ の正規直交基底 $\boldsymbol{u}_1, \dots, \boldsymbol{u}_m$ に延ばし（定理 9.2）、$U$、$V$ を列に並べると、$AV = (\sigma_1\boldsymbol{u}_1\ \cdots\ \sigma_r\boldsymbol{u}_r\ \boldsymbol{0}\ \cdots\ \boldsymbol{0}) = U\Sigma$。右から ${}^tV$ をかけます。∎

意味は「$\boldsymbol{v}_i$ の方向を $\boldsymbol{u}_i$ の方向へ、$\sigma_i$ 倍して移す」です。対角化とちがい、正方でない行列にも、対角化できない行列にも使えます。大きい $\sigma_i$ の項だけを残すと、少ない数で $A$ を近似できます（画像の圧縮・推薦・ノイズ除去）。平均を引いたデータ $Y$ の特異値分解の $V$ が主成分の軸で、$\lambda_i = \sigma_i^2 / n$ です。

### 例題 10-3

$A = \begin{pmatrix} 3 & 0 \\ 4 & 5 \end{pmatrix}$ を特異値分解せよ。

**解答** ${}^tAA = \begin{pmatrix} 25 & 20 \\ 20 & 25 \end{pmatrix}$、固有値 $45$、$5$、固有ベクトル $\boldsymbol{v}_1 = \frac{1}{\sqrt{2}}(1, 1)$、$\boldsymbol{v}_2 = \frac{1}{\sqrt{2}}(1, -1)$。$\sigma_1 = 3\sqrt{5}$、$\sigma_2 = \sqrt{5}$。

$$\boldsymbol{u}_1 = \frac{A\boldsymbol{v}_1}{\sigma_1} = \frac{(3, 9)}{\sqrt{2} \cdot 3\sqrt{5}} = \frac{1}{\sqrt{10}}(1, 3), \qquad \boldsymbol{u}_2 = \frac{A\boldsymbol{v}_2}{\sigma_2} = \frac{(3, -1)}{\sqrt{2} \cdot \sqrt{5}} = \frac{1}{\sqrt{10}}(3, -1)$$

$$A = \frac{1}{\sqrt{10}}\begin{pmatrix} 1 & 3 \\ 3 & -1 \end{pmatrix}\begin{pmatrix} 3\sqrt{5} & 0 \\ 0 & \sqrt{5} \end{pmatrix}\frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$$

## 練習問題

1. データ $(0, 1)$、$(1, 1)$、$(2, 3)$ に直線 $y = \beta_0 + \beta_1x$ を当てはめ、残差が $X$ の列と直交することを確かめよ。
2. （証明）$H = X({}^tXX)^{-1}\,{}^tX$ について、${}^tH = H$、$H^2 = H$、$\mathrm{tr}\,H = p$ を示せ。
3. （証明）切片のある直線の当てはめでは、残差の和が 0 で、直線は点 $(\bar{x}, \bar{y})$ を通ることを示せ。
4. 平均を引いたデータ $(-4, -4)$、$(0, 2)$、$(2, 0)$、$(2, 2)$ の分散共分散行列、第1主成分の軸、寄与率を求めよ。
5. （証明）$\max_{\lvert\boldsymbol{x}\rvert = 1}\lvert A\boldsymbol{x}\rvert = \sigma_1$ を示せ。
6. $A = \begin{pmatrix} 2 & 2 \\ 1 & 1 \end{pmatrix}$ を特異値分解せよ。

## 練習問題の答え

1. ${}^tXX = \begin{pmatrix} 3 & 3 \\ 3 & 5 \end{pmatrix}$、${}^tX\boldsymbol{y} = (5, 7)$、$\hat{\boldsymbol{\beta}} = \frac{1}{6}\begin{pmatrix} 5 & -3 \\ -3 & 3 \end{pmatrix}\begin{pmatrix} 5 \\ 7 \end{pmatrix} = (\frac{2}{3}, 1)$。$y = \frac{2}{3} + x$。残差 $\frac{1}{3}(1, -2, 1)$ で、和 $0$、$x$ との内積 $\frac{1}{3}(0 - 2 + 2) = 0$
2. $({}^tXX)^{-1}$ は対称（対称行列の逆行列）なので ${}^tH = H$。$H^2 = X({}^tXX)^{-1}({}^tXX)({}^tXX)^{-1}\,{}^tX = H$。$\mathrm{tr}\,H = \mathrm{tr}\big(({}^tXX)^{-1}\,{}^tXX\big) = \mathrm{tr}\,E_p = p$（定理 2.4）。$n - p$ が「統計の教科書」の残差の自由度です
3. $X$ の第1列は $(1, \dots, 1)$ なので、${}^tX\boldsymbol{r} = \boldsymbol{0}$ の第1成分が $\sum r_k = 0$。$\sum(y_k - \hat{\beta}_0 - \hat{\beta}_1x_k) = 0$ を $n$ で割ると $\bar{y} = \hat{\beta}_0 + \hat{\beta}_1\bar{x}$
4. $C = \begin{pmatrix} 6 & 5 \\ 5 & 6 \end{pmatrix}$、固有値 $11$、$1$。軸 $\frac{1}{\sqrt{2}}(1, 1)$、寄与率 $\frac{11}{12}$
5. $\lvert A\boldsymbol{x}\rvert^2 = {}^t\boldsymbol{x}\,{}^tAA\boldsymbol{x}$。${}^tAA$ の最大の固有値は $\sigma_1^2$ なので、定理 9.6 (2) で最大値 $\sigma_1^2$（$\boldsymbol{x} = \boldsymbol{v}_1$）
6. ${}^tAA = \begin{pmatrix} 5 & 5 \\ 5 & 5 \end{pmatrix}$、固有値 $10$、$0$。$\sigma_1 = \sqrt{10}$、$\boldsymbol{v}_1 = \frac{1}{\sqrt{2}}(1, 1)$、$\boldsymbol{u}_1 = \frac{A\boldsymbol{v}_1}{\sqrt{10}} = \frac{1}{\sqrt{5}}(2, 1)$。$A = \sqrt{10}\,\boldsymbol{u}_1\,{}^t\boldsymbol{v}_1$（rank 1）。$U$ は $\boldsymbol{u}_2 = \frac{1}{\sqrt{5}}(1, -2)$、$V$ は $\boldsymbol{v}_2 = \frac{1}{\sqrt{2}}(1, -1)$ で補う

## この先に学ぶこと

- **ジョルダン標準形**: 一般の $n$ 次で、対角化できない行列の標準形（8章の定理 8.8 の一般化）
- **行列の指数関数** $e^{At} = \sum\frac{(At)^k}{k!}$: 連立の線形微分方程式 $\boldsymbol{x}' = A\boldsymbol{x}$ の解
- **無限次元の内積空間**: 関数の空間 $L^2$（「測度論の教科書」）。フーリエ級数は、正規直交基底による展開（命題 9.1）の無限次元版
