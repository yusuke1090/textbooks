# 1. ベクトル

この教科書は、大学の数学科で学ぶ線形代数を、**定義 → 定理 → 証明**の順に進めます。証明は前に出た結果だけを使い、式の変形で追えるように書きました。計算は例題で確かめます。高校の数学と、集合・写像の言葉がわかれば読めます。各章の終わりに練習問題と答えがあります。

## 数ベクトル空間 $\mathbb{R}^n$

実数を $n$ 個縦に並べたものを **$n$ 次元の数ベクトル**といい、その全体を $\mathbb{R}^n$ と書きます。

$$\boldsymbol{a} = \begin{pmatrix} a_1 \\ \vdots \\ a_n \end{pmatrix} \in \mathbb{R}^n$$

紙面では横に $\boldsymbol{a} = (a_1, \dots, a_n)$ とも書きます。

和と実数倍（**スカラー倍**）は成分ごとに決めます。

$$\boldsymbol{a} + \boldsymbol{b} = \begin{pmatrix} a_1 + b_1 \\ \vdots \\ a_n + b_n \end{pmatrix}, \qquad k\boldsymbol{a} = \begin{pmatrix} k a_1 \\ \vdots \\ k a_n \end{pmatrix}$$

成分ごとの計算なので、実数の計算の規則がそのまま成り立ちます（交換法則 $\boldsymbol{a} + \boldsymbol{b} = \boldsymbol{b} + \boldsymbol{a}$、分配法則 $k(\boldsymbol{a} + \boldsymbol{b}) = k\boldsymbol{a} + k\boldsymbol{b}$ など）。6章では、この規則だけを取り出して「ベクトル空間」を定義します。

$n = 2, 3$ のときは、原点から点 $(a_1, a_2)$ への矢印と考えられます。和は平行四辺形の対角線、$k$ 倍は同じ向きに $k$ 倍（$k < 0$ なら逆向き）です。

![ベクトルの和。a と b でできる平行四辺形の対角線が a + b](images/vectors.svg)

### 例題 1-1

$\boldsymbol{a} = (2, 1)$、$\boldsymbol{b} = (1, 3)$ のとき、$\boldsymbol{a} + \boldsymbol{b}$ と $2\boldsymbol{a} - \boldsymbol{b}$ を求めよ。

**解答** $\boldsymbol{a} + \boldsymbol{b} = (3, 4)$、$2\boldsymbol{a} - \boldsymbol{b} = (4 - 1,\ 2 - 3) = (3, -1)$。

## 内積とノルム

**定義**（標準内積）$\boldsymbol{a}, \boldsymbol{b} \in \mathbb{R}^n$ の**内積**を次で決めます。答えは数（スカラー）です。

$$\boldsymbol{a} \cdot \boldsymbol{b} = a_1 b_1 + a_2 b_2 + \cdots + a_n b_n = \sum_{i=1}^{n} a_i b_i$$

> **命題 1.1**（内積の性質）$\boldsymbol{a}, \boldsymbol{b}, \boldsymbol{c} \in \mathbb{R}^n$、$k \in \mathbb{R}$ について
> (1) $\boldsymbol{a} \cdot \boldsymbol{b} = \boldsymbol{b} \cdot \boldsymbol{a}$　(2) $(\boldsymbol{a} + \boldsymbol{b}) \cdot \boldsymbol{c} = \boldsymbol{a} \cdot \boldsymbol{c} + \boldsymbol{b} \cdot \boldsymbol{c}$、$(k\boldsymbol{a}) \cdot \boldsymbol{b} = k(\boldsymbol{a} \cdot \boldsymbol{b})$　(3) $\boldsymbol{a} \cdot \boldsymbol{a} \ge 0$、等号は $\boldsymbol{a} = \boldsymbol{0}$ のときだけ

**証明** (1)(2) は $\sum a_i b_i = \sum b_i a_i$、$\sum (a_i + b_i)c_i = \sum a_i c_i + \sum b_i c_i$ から。(3) は $\boldsymbol{a} \cdot \boldsymbol{a} = \sum a_i^2 \ge 0$ で、0 になるのは全部の $a_i = 0$ のとき。∎

この3つ（対称・線形・正定値）だけを使って証明した結果は、9章の一般の内積でもそのまま成り立ちます。以下の証明は、なるべくこの3つだけを使います。

**定義**（ノルム）$\lvert\boldsymbol{a}\rvert = \sqrt{\boldsymbol{a} \cdot \boldsymbol{a}} = \sqrt{a_1^2 + \cdots + a_n^2}$。$n = 2, 3$ では三平方の定理による矢印の長さです。$\lvert\boldsymbol{a}\rvert = 1$ のものを**単位ベクトル**といい、$\boldsymbol{a} \ne \boldsymbol{0}$ なら $\boldsymbol{a}/\lvert\boldsymbol{a}\rvert$ は単位ベクトルです（$\lvert k\boldsymbol{a}\rvert = \lvert k\rvert\lvert\boldsymbol{a}\rvert$ から）。

### 例題 1-2

$\boldsymbol{a} = (3, 4)$ の大きさと、同じ向きの単位ベクトルを求めよ。

**解答** $\lvert\boldsymbol{a}\rvert = \sqrt{9 + 16} = 5$。単位ベクトルは $\frac{1}{5}(3, 4) = \left(\frac{3}{5}, \frac{4}{5}\right)$。

## コーシー・シュワルツの不等式

> **定理 1.2**（コーシー・シュワルツの不等式）$\boldsymbol{a}, \boldsymbol{b} \in \mathbb{R}^n$ について
> $$\lvert\boldsymbol{a} \cdot \boldsymbol{b}\rvert \le \lvert\boldsymbol{a}\rvert\,\lvert\boldsymbol{b}\rvert$$
> 等号が成り立つのは、一方がもう一方の実数倍のとき（平行なとき）だけ。

**証明** $\boldsymbol{a} = \boldsymbol{0}$ なら両辺 0。$\boldsymbol{a} \ne \boldsymbol{0}$ とします。どんな実数 $t$ でも、命題 1.1 から

$$0 \le \lvert t\boldsymbol{a} + \boldsymbol{b}\rvert^2 = (t\boldsymbol{a} + \boldsymbol{b}) \cdot (t\boldsymbol{a} + \boldsymbol{b}) = \lvert\boldsymbol{a}\rvert^2 t^2 + 2(\boldsymbol{a} \cdot \boldsymbol{b})\,t + \lvert\boldsymbol{b}\rvert^2$$

$t$ の2次式がいつも 0 以上なので、判別式は 0 以下です。

$$\frac{D}{4} = (\boldsymbol{a} \cdot \boldsymbol{b})^2 - \lvert\boldsymbol{a}\rvert^2\lvert\boldsymbol{b}\rvert^2 \le 0$$

等号は、2次式が 0 になる $t_0$ があるとき、つまり $t_0\boldsymbol{a} + \boldsymbol{b} = \boldsymbol{0}$（$\boldsymbol{b} = -t_0\boldsymbol{a}$）のときです。∎

> **系 1.3**（三角不等式）$\lvert\boldsymbol{a} + \boldsymbol{b}\rvert \le \lvert\boldsymbol{a}\rvert + \lvert\boldsymbol{b}\rvert$

**証明** $\lvert\boldsymbol{a} + \boldsymbol{b}\rvert^2 = \lvert\boldsymbol{a}\rvert^2 + 2\,\boldsymbol{a} \cdot \boldsymbol{b} + \lvert\boldsymbol{b}\rvert^2 \le \lvert\boldsymbol{a}\rvert^2 + 2\lvert\boldsymbol{a}\rvert\lvert\boldsymbol{b}\rvert + \lvert\boldsymbol{b}\rvert^2 = (\lvert\boldsymbol{a}\rvert + \lvert\boldsymbol{b}\rvert)^2$。∎

## なす角と直交

定理 1.2 から、$\boldsymbol{a}, \boldsymbol{b} \ne \boldsymbol{0}$ なら $-1 \le \dfrac{\boldsymbol{a} \cdot \boldsymbol{b}}{\lvert\boldsymbol{a}\rvert\lvert\boldsymbol{b}\rvert} \le 1$。そこで $\mathbb{R}^n$ の**なす角** $\theta \in [0, \pi]$ を次で定義します。

$$\cos\theta = \frac{\boldsymbol{a} \cdot \boldsymbol{b}}{\lvert\boldsymbol{a}\rvert\,\lvert\boldsymbol{b}\rvert}, \qquad\text{つまり}\qquad \boldsymbol{a} \cdot \boldsymbol{b} = \lvert\boldsymbol{a}\rvert\lvert\boldsymbol{b}\rvert\cos\theta$$

**平面の角と一致すること** $n = 2, 3$ で、$\boldsymbol{a}, \boldsymbol{b}$ を2辺とする三角形の3つめの辺は $\boldsymbol{b} - \boldsymbol{a}$ です。余弦定理と、内積での展開を並べます。

$$\lvert\boldsymbol{b} - \boldsymbol{a}\rvert^2 = \lvert\boldsymbol{a}\rvert^2 + \lvert\boldsymbol{b}\rvert^2 - 2\lvert\boldsymbol{a}\rvert\lvert\boldsymbol{b}\rvert\cos\theta \qquad \lvert\boldsymbol{b} - \boldsymbol{a}\rvert^2 = \lvert\boldsymbol{a}\rvert^2 + \lvert\boldsymbol{b}\rvert^2 - 2\,\boldsymbol{a} \cdot \boldsymbol{b}$$

比べると $\boldsymbol{a} \cdot \boldsymbol{b} = \lvert\boldsymbol{a}\rvert\lvert\boldsymbol{b}\rvert\cos\theta$。図で測る角と、上の定義は同じです。

**定義** $\boldsymbol{a} \cdot \boldsymbol{b} = 0$ のとき、$\boldsymbol{a}$ と $\boldsymbol{b}$ は**直交する**といい、$\boldsymbol{a} \perp \boldsymbol{b}$ と書きます（$\boldsymbol{0}$ はすべてと直交するとします）。直交するとき $\lvert\boldsymbol{a} + \boldsymbol{b}\rvert^2 = \lvert\boldsymbol{a}\rvert^2 + \lvert\boldsymbol{b}\rvert^2$（**三平方の定理**）。

### 例題 1-3

$\boldsymbol{a} = (2, 1)$、$\boldsymbol{b} = (1, 3)$ のなす角 $\theta$ を求めよ。

**解答** $\boldsymbol{a} \cdot \boldsymbol{b} = 5$、$\lvert\boldsymbol{a}\rvert = \sqrt{5}$、$\lvert\boldsymbol{b}\rvert = \sqrt{10}$ なので

$$\cos\theta = \frac{5}{\sqrt{5}\sqrt{10}} = \frac{5}{5\sqrt{2}} = \frac{1}{\sqrt{2}}, \qquad \theta = \frac{\pi}{4}$$

### 例題 1-4

$\boldsymbol{a} = (1, 2, 2)$ と $\boldsymbol{b} = (2, 1, -2)$ は直交することを示せ。

**解答** $\boldsymbol{a} \cdot \boldsymbol{b} = 2 + 2 - 4 = 0$。

## 正射影

> **定理 1.4**（直交分解）$\boldsymbol{a} \ne \boldsymbol{0}$ とする。どんな $\boldsymbol{b}$ も、$\boldsymbol{a}$ の実数倍と $\boldsymbol{a}$ に直交するベクトルの和に、ただ1通りに書ける。
> $$\boldsymbol{b} = t\boldsymbol{a} + \boldsymbol{c}, \quad \boldsymbol{c} \perp \boldsymbol{a} \qquad\Longleftrightarrow\qquad t = \frac{\boldsymbol{a} \cdot \boldsymbol{b}}{\lvert\boldsymbol{a}\rvert^2}$$
> さらに、$t\boldsymbol{a}$ は直線 $\{s\boldsymbol{a}\}$ の上で $\boldsymbol{b}$ に一番近い点。

**証明** $\boldsymbol{c} = \boldsymbol{b} - t\boldsymbol{a}$ が $\boldsymbol{a}$ と直交する条件は

$$(\boldsymbol{b} - t\boldsymbol{a}) \cdot \boldsymbol{a} = \boldsymbol{a} \cdot \boldsymbol{b} - t\lvert\boldsymbol{a}\rvert^2 = 0 \iff t = \frac{\boldsymbol{a} \cdot \boldsymbol{b}}{\lvert\boldsymbol{a}\rvert^2}$$

で、$t$ はこれ1つに決まります。ほかの $s$ では、$\boldsymbol{b} - s\boldsymbol{a} = \boldsymbol{c} + (t - s)\boldsymbol{a}$ の2つは直交するので、三平方の定理から

$$\lvert\boldsymbol{b} - s\boldsymbol{a}\rvert^2 = \lvert\boldsymbol{c}\rvert^2 + (t - s)^2\lvert\boldsymbol{a}\rvert^2 \ge \lvert\boldsymbol{c}\rvert^2 = \lvert\boldsymbol{b} - t\boldsymbol{a}\rvert^2 \qquad \blacksquare$$

$t\boldsymbol{a}$ を $\boldsymbol{b}$ の $\boldsymbol{a}$ への**正射影**といい、$\mathrm{proj}_{\boldsymbol{a}}\boldsymbol{b}$ と書きます。

$$\mathrm{proj}_{\boldsymbol{a}}\,\boldsymbol{b} = \frac{\boldsymbol{a} \cdot \boldsymbol{b}}{\lvert\boldsymbol{a}\rvert^2}\,\boldsymbol{a}$$

![b の a への正射影。残りの部分（赤い点線）は a と直交する](images/projection.svg)

「直交する残りを作ると、一番近い点になる」という形は、9章のグラム・シュミットの直交化と、10章の最小二乗法でそのまま使います。

### 例題 1-5

$\boldsymbol{a} = (2, 1)$、$\boldsymbol{b} = (1, 3)$ のとき、$\boldsymbol{b}$ の $\boldsymbol{a}$ への正射影を求め、残りが $\boldsymbol{a}$ と直交することを確かめよ。

**解答** $\boldsymbol{a} \cdot \boldsymbol{b} = 5$、$\lvert\boldsymbol{a}\rvert^2 = 5$ なので $\mathrm{proj}_{\boldsymbol{a}}\boldsymbol{b} = (2, 1)$。残り $(1, 3) - (2, 1) = (-1, 2)$ と $\boldsymbol{a}$ の内積は $-2 + 2 = 0$。

## 外積（$\mathbb{R}^3$）

**定義** $\boldsymbol{a} = (a_1, a_2, a_3)$、$\boldsymbol{b} = (b_1, b_2, b_3)$ の**外積**は

$$\boldsymbol{a} \times \boldsymbol{b} = (a_2 b_3 - a_3 b_2,\ a_3 b_1 - a_1 b_3,\ a_1 b_2 - a_2 b_1)$$

> **定理 1.5** (1) $\boldsymbol{a} \cdot (\boldsymbol{a} \times \boldsymbol{b}) = \boldsymbol{b} \cdot (\boldsymbol{a} \times \boldsymbol{b}) = 0$　(2) $\lvert\boldsymbol{a} \times \boldsymbol{b}\rvert^2 = \lvert\boldsymbol{a}\rvert^2\lvert\boldsymbol{b}\rvert^2 - (\boldsymbol{a} \cdot \boldsymbol{b})^2$（ラグランジュの恒等式）。よって $\lvert\boldsymbol{a} \times \boldsymbol{b}\rvert = \lvert\boldsymbol{a}\rvert\lvert\boldsymbol{b}\rvert\sin\theta$ は、$\boldsymbol{a}, \boldsymbol{b}$ でできる平行四辺形の面積　(3) $\boldsymbol{b} \times \boldsymbol{a} = -\boldsymbol{a} \times \boldsymbol{b}$

**証明** (1) 展開すると、項がすべて打ち消し合います。

$$\boldsymbol{a} \cdot (\boldsymbol{a} \times \boldsymbol{b}) = a_1(a_2b_3 - a_3b_2) + a_2(a_3b_1 - a_1b_3) + a_3(a_1b_2 - a_2b_1) = 0$$

$\boldsymbol{b}$ も同じです。(2) 外積の3つの成分は、$i < j$ の組についての $\pm(a_ib_j - a_jb_i)$ です。一方、

$$\lvert\boldsymbol{a}\rvert^2\lvert\boldsymbol{b}\rvert^2 - (\boldsymbol{a} \cdot \boldsymbol{b})^2 = \sum_{i,j} a_i^2 b_j^2 - \sum_{i,j} a_ib_i\,a_jb_j = \sum_{i<j}\big(a_i^2b_j^2 + a_j^2b_i^2 - 2a_ib_ja_jb_i\big) = \sum_{i<j}(a_ib_j - a_jb_i)^2$$

（$i = j$ の項は打ち消し合う）。右辺は $\lvert\boldsymbol{a} \times \boldsymbol{b}\rvert^2$ です。さらに $\lvert\boldsymbol{a}\rvert^2\lvert\boldsymbol{b}\rvert^2(1 - \cos^2\theta) = (\lvert\boldsymbol{a}\rvert\lvert\boldsymbol{b}\rvert\sin\theta)^2$ で、これは底辺 $\lvert\boldsymbol{a}\rvert$・高さ $\lvert\boldsymbol{b}\rvert\sin\theta$ の平行四辺形の面積の2乗。(3) 各成分で $a$ と $b$ を入れかえると符号が変わる。∎

向きは、$\boldsymbol{a}$ から $\boldsymbol{b}$ へ右ねじを回したときに進む向きです（$\boldsymbol{e}_1 \times \boldsymbol{e}_2 = \boldsymbol{e}_3$）。外積の成分は、5章の行列式（余因子）としてもう一度出てきます。

### 例題 1-6

$\boldsymbol{a} = (1, 2, 0)$、$\boldsymbol{b} = (0, 1, 3)$ の外積と、2つでできる平行四辺形の面積を求めよ。

**解答**

$$\boldsymbol{a} \times \boldsymbol{b} = (2 \cdot 3 - 0 \cdot 1,\ 0 \cdot 0 - 1 \cdot 3,\ 1 \cdot 1 - 2 \cdot 0) = (6, -3, 1)$$

確かめ: $\boldsymbol{a} \cdot (6, -3, 1) = 0$、$\boldsymbol{b} \cdot (6, -3, 1) = 0$。面積は $\sqrt{36 + 9 + 1} = \sqrt{46}$。ラグランジュの恒等式でも $\lvert\boldsymbol{a}\rvert^2\lvert\boldsymbol{b}\rvert^2 - (\boldsymbol{a} \cdot \boldsymbol{b})^2 = 5 \cdot 10 - 2^2 = 46$。

## 練習問題

1. $\boldsymbol{a} = (1, -2)$、$\boldsymbol{b} = (3, 1)$ のとき、$3\boldsymbol{a} + 2\boldsymbol{b}$ と $\lvert\boldsymbol{a} - \boldsymbol{b}\rvert$ を求めよ。
2. $\boldsymbol{a} = (1, 1, 0)$、$\boldsymbol{b} = (1, 0, 1)$ のなす角を求めよ。
3. $(1, k, 2)$ と $(3, 1, -1)$ が直交するように $k$ を定めよ。
4. $\boldsymbol{a} = (1, 1, 1)$、$\boldsymbol{b} = (1, 2, 3)$ の両方に直交する単位ベクトルを求めよ。
5. （証明）**中線定理** $\lvert\boldsymbol{a} + \boldsymbol{b}\rvert^2 + \lvert\boldsymbol{a} - \boldsymbol{b}\rvert^2 = 2(\lvert\boldsymbol{a}\rvert^2 + \lvert\boldsymbol{b}\rvert^2)$ を示せ。
6. （証明）実数 $x_1, \dots, x_n$ について $(x_1 + \cdots + x_n)^2 \le n(x_1^2 + \cdots + x_n^2)$ を示し、等号の条件を答えよ。

## 練習問題の答え

1. $3\boldsymbol{a} + 2\boldsymbol{b} = (9, -4)$。$\boldsymbol{a} - \boldsymbol{b} = (-2, -3)$ なので $\lvert\boldsymbol{a} - \boldsymbol{b}\rvert = \sqrt{13}$
2. $\boldsymbol{a} \cdot \boldsymbol{b} = 1$、$\lvert\boldsymbol{a}\rvert = \lvert\boldsymbol{b}\rvert = \sqrt{2}$ なので $\cos\theta = \frac{1}{2}$、$\theta = \frac{\pi}{3}$
3. $3 + k - 2 = 0$ より $k = -1$
4. $\boldsymbol{a} \times \boldsymbol{b} = (3 - 2,\ 1 - 3,\ 2 - 1) = (1, -2, 1)$（定理 1.5 (1) で両方に直交）。長さ $\sqrt{6}$ で割って $\pm\frac{1}{\sqrt{6}}(1, -2, 1)$
5. $\lvert\boldsymbol{a} \pm \boldsymbol{b}\rvert^2 = \lvert\boldsymbol{a}\rvert^2 \pm 2\,\boldsymbol{a} \cdot \boldsymbol{b} + \lvert\boldsymbol{b}\rvert^2$ を足すと、$\pm 2\,\boldsymbol{a} \cdot \boldsymbol{b}$ が消えて $2(\lvert\boldsymbol{a}\rvert^2 + \lvert\boldsymbol{b}\rvert^2)$
6. $\boldsymbol{a} = (1, \dots, 1)$、$\boldsymbol{x} = (x_1, \dots, x_n)$ にコーシー・シュワルツを使うと $(\boldsymbol{a} \cdot \boldsymbol{x})^2 \le \lvert\boldsymbol{a}\rvert^2\lvert\boldsymbol{x}\rvert^2 = n\sum x_i^2$。等号は $\boldsymbol{x}$ が $\boldsymbol{a}$ の実数倍、つまり $x_1 = \cdots = x_n$ のとき
