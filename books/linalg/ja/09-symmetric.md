# 9. 内積空間と対称行列の対角化

## 内積空間

**定義** 実ベクトル空間 $V$ の2つの元に実数 $(\boldsymbol{u}, \boldsymbol{v})$ を対応させる規則で、命題 1.1 の3つ

1. $(\boldsymbol{u}, \boldsymbol{v}) = (\boldsymbol{v}, \boldsymbol{u})$
2. $(a\boldsymbol{u} + b\boldsymbol{u}', \boldsymbol{v}) = a(\boldsymbol{u}, \boldsymbol{v}) + b(\boldsymbol{u}', \boldsymbol{v})$
3. $(\boldsymbol{v}, \boldsymbol{v}) \ge 0$、等号は $\boldsymbol{v} = \boldsymbol{0}$ のときだけ

を満たすものを**内積**といい、内積の決まったベクトル空間を**内積空間**（計量空間）といいます。$\lVert\boldsymbol{v}\rVert = \sqrt{(\boldsymbol{v}, \boldsymbol{v})}$ を**ノルム**といいます。

- $\mathbb{R}^n$ の標準内積 $(\boldsymbol{a}, \boldsymbol{b}) = {}^t\boldsymbol{a}\,\boldsymbol{b}$
- 区間 $[a, b]$ 上の連続関数の空間で $(f, g) = \int_a^b f(x)g(x)\,dx$

1章の定理 1.2（コーシー・シュワルツ）・系 1.3（三角不等式）・定理 1.4（正射影）の証明は、この3つしか使っていないので、どの内積空間でも成り立ちます。例えば関数では $\left(\int fg\right)^2 \le \int f^2\int g^2$。

複素ベクトル空間では 1 を $(\boldsymbol{u}, \boldsymbol{v}) = \overline{(\boldsymbol{v}, \boldsymbol{u})}$ に替えます（$\mathbb{C}^n$ の標準内積は $\sum u_i\overline{v_i}$）。$(\boldsymbol{v}, \boldsymbol{v}) = \sum\lvert v_i\rvert^2$ が実数で 0 以上になるためです。

## 正規直交基底

$(\boldsymbol{u}_i, \boldsymbol{u}_j) = \delta_{ij}$ を満たす基底を**正規直交基底**といいます。

> **命題 9.1** $\boldsymbol{u}_1, \dots, \boldsymbol{u}_n$ が正規直交基底なら、$\boldsymbol{x} = \sum_i(\boldsymbol{x}, \boldsymbol{u}_i)\,\boldsymbol{u}_i$、$\lVert\boldsymbol{x}\rVert^2 = \sum_i(\boldsymbol{x}, \boldsymbol{u}_i)^2$。

**証明** $\boldsymbol{x} = \sum_j c_j\boldsymbol{u}_j$ と $\boldsymbol{u}_i$ の内積をとると $(\boldsymbol{x}, \boldsymbol{u}_i) = \sum_j c_j(\boldsymbol{u}_j, \boldsymbol{u}_i) = c_i$。後半は $(\boldsymbol{x}, \boldsymbol{x}) = \sum_{i,j}c_ic_j\delta_{ij} = \sum c_i^2$。∎

座標が内積だけで求まります（6章の例題 6-4 のように連立方程式を解かなくてよい）。正規直交なベクトルは1次独立です（$\sum c_j\boldsymbol{u}_j = \boldsymbol{0}$ と $\boldsymbol{u}_i$ の内積で $c_i = 0$）。

## グラム・シュミットの直交化

> **定理 9.2** 1次独立な $\boldsymbol{a}_1, \dots, \boldsymbol{a}_k$ から、次の手順で正規直交な $\boldsymbol{u}_1, \dots, \boldsymbol{u}_k$ ができ、各 $j$ で $\langle\boldsymbol{u}_1, \dots, \boldsymbol{u}_j\rangle = \langle\boldsymbol{a}_1, \dots, \boldsymbol{a}_j\rangle$。
> $$\boldsymbol{a}_j' = \boldsymbol{a}_j - \sum_{i<j}(\boldsymbol{a}_j, \boldsymbol{u}_i)\,\boldsymbol{u}_i, \qquad \boldsymbol{u}_j = \frac{\boldsymbol{a}_j'}{\lVert\boldsymbol{a}_j'\rVert}$$
> 特に、有限次元の内積空間には正規直交基底がある。

**証明** $j$ についての帰納法。$\boldsymbol{u}_1, \dots, \boldsymbol{u}_{j-1}$ が正規直交なら、$l < j$ で

$$(\boldsymbol{a}_j', \boldsymbol{u}_l) = (\boldsymbol{a}_j, \boldsymbol{u}_l) - \sum_{i<j}(\boldsymbol{a}_j, \boldsymbol{u}_i)(\boldsymbol{u}_i, \boldsymbol{u}_l) = (\boldsymbol{a}_j, \boldsymbol{u}_l) - (\boldsymbol{a}_j, \boldsymbol{u}_l) = 0$$

$\boldsymbol{a}_j' = \boldsymbol{0}$ なら $\boldsymbol{a}_j \in \langle\boldsymbol{u}_1, \dots, \boldsymbol{u}_{j-1}\rangle = \langle\boldsymbol{a}_1, \dots, \boldsymbol{a}_{j-1}\rangle$ となり1次独立に反するので、割れます。生成する空間が同じことは、$\boldsymbol{a}_j$ と $\boldsymbol{u}_j$ が互いに他の1次結合で書けることから。∎

各段階は「すでにある方向の正射影を引く」（1章の定理 1.4）ことです。

### 例題 9-1

$\boldsymbol{a}_1 = (1, 1, 0)$、$\boldsymbol{a}_2 = (1, 0, 1)$、$\boldsymbol{a}_3 = (0, 1, 1)$ を直交化せよ。

**解答** $\boldsymbol{u}_1 = \frac{1}{\sqrt{2}}(1, 1, 0)$。$(\boldsymbol{a}_2, \boldsymbol{u}_1) = \frac{1}{\sqrt{2}}$ なので

$$\boldsymbol{a}_2' = (1, 0, 1) - \tfrac{1}{2}(1, 1, 0) = \tfrac{1}{2}(1, -1, 2), \qquad \boldsymbol{u}_2 = \tfrac{1}{\sqrt{6}}(1, -1, 2)$$

$(\boldsymbol{a}_3, \boldsymbol{u}_1) = \frac{1}{\sqrt{2}}$、$(\boldsymbol{a}_3, \boldsymbol{u}_2) = \frac{1}{\sqrt{6}}$ なので

$$\boldsymbol{a}_3' = (0, 1, 1) - \tfrac{1}{2}(1, 1, 0) - \tfrac{1}{6}(1, -1, 2) = \tfrac{2}{3}(-1, 1, 1), \qquad \boldsymbol{u}_3 = \tfrac{1}{\sqrt{3}}(-1, 1, 1)$$

## 直交補空間と正射影

部分空間 $W$ に対して $W^\perp = \{\boldsymbol{x} \mid \text{すべての } \boldsymbol{w} \in W \text{ で } (\boldsymbol{x}, \boldsymbol{w}) = 0\}$ を**直交補空間**といいます。

> **定理 9.3** $W$ の正規直交基底を $\boldsymbol{u}_1, \dots, \boldsymbol{u}_k$ とし、$P_W\boldsymbol{x} = \sum_{i=1}^{k}(\boldsymbol{x}, \boldsymbol{u}_i)\,\boldsymbol{u}_i$ とおく。
> (1) $\boldsymbol{x} - P_W\boldsymbol{x} \in W^\perp$。よって $\boldsymbol{x} = P_W\boldsymbol{x} + (\boldsymbol{x} - P_W\boldsymbol{x})$ と、$W$ と $W^\perp$ の和にただ1通りに分かれる
> (2) $P_W\boldsymbol{x}$ は $W$ の中で $\boldsymbol{x}$ に一番近い: すべての $\boldsymbol{w} \in W$ で $\lVert\boldsymbol{x} - \boldsymbol{w}\rVert \ge \lVert\boldsymbol{x} - P_W\boldsymbol{x}\rVert$
> (3) $\dim W + \dim W^\perp = \dim V$

**証明** (1) $(\boldsymbol{x} - P_W\boldsymbol{x}, \boldsymbol{u}_j) = (\boldsymbol{x}, \boldsymbol{u}_j) - (\boldsymbol{x}, \boldsymbol{u}_j) = 0$ で、$W$ の元は $\boldsymbol{u}_j$ の1次結合。分け方が1通りなのは、$W \cap W^\perp$ の元 $\boldsymbol{y}$ は $(\boldsymbol{y}, \boldsymbol{y}) = 0$ で $\boldsymbol{0}$ だから。
(2) $\boldsymbol{x} - \boldsymbol{w} = (\boldsymbol{x} - P_W\boldsymbol{x}) + (P_W\boldsymbol{x} - \boldsymbol{w})$ の前は $W^\perp$、後は $W$ の元で直交するので、三平方の定理から

$$\lVert\boldsymbol{x} - \boldsymbol{w}\rVert^2 = \lVert\boldsymbol{x} - P_W\boldsymbol{x}\rVert^2 + \lVert P_W\boldsymbol{x} - \boldsymbol{w}\rVert^2 \ge \lVert\boldsymbol{x} - P_W\boldsymbol{x}\rVert^2$$

(3) $P_W: V \to V$ は線形で、像は $W$、核は $W^\perp$（(1) から $P_W\boldsymbol{x} = \boldsymbol{0} \iff \boldsymbol{x} \in W^\perp$）。次元定理。∎

$P_W$ を $W$ への**正射影**といいます。10章の最小二乗法は、(2) そのものです。

## 直交行列

**定義** ${}^tPP = E$ を満たす実正方行列 $P$ を**直交行列**といいます（系 4.6 から $P^{-1} = {}^tP$、$P\,{}^tP = E$ でもある）。

> **定理 9.4** 実正方行列 $P$ について、次は同値。(a) $P$ は直交行列　(b) $P$ の列は正規直交基底　(c) すべての $\boldsymbol{a}$、$\boldsymbol{b}$ で $(P\boldsymbol{a}) \cdot (P\boldsymbol{b}) = \boldsymbol{a} \cdot \boldsymbol{b}$。また、直交行列の $\det P = \pm 1$。

**証明** (a)⇔(b): ${}^tPP$ の $(i, j)$ 成分は、第 $i$ 列と第 $j$ 列の内積 $\boldsymbol{p}_i \cdot \boldsymbol{p}_j$。これが $\delta_{ij}$ ということ。(a)⇒(c): $(P\boldsymbol{a}) \cdot (P\boldsymbol{b}) = {}^t\boldsymbol{a}\,{}^tPP\boldsymbol{b} = {}^t\boldsymbol{a}\,\boldsymbol{b}$（定理 2.3）。(c)⇒(b): $\boldsymbol{a} = \boldsymbol{e}_i$、$\boldsymbol{b} = \boldsymbol{e}_j$ とおくと $\boldsymbol{p}_i \cdot \boldsymbol{p}_j = \delta_{ij}$。最後に $\det({}^tP)\det P = (\det P)^2 = 1$。∎

内積を変えないので、**長さも角度も変えません**。$\det P = 1$ は回転、$-1$ は鏡映を含みます。3章の $R(\theta)$ が代表例です。

## 実対称行列の対角化

> **定理 9.5** 実対称行列 $A$（${}^tA = A$）について
> (1) 固有値はすべて実数で、固有ベクトルは実ベクトルにとれる
> (2) ちがう固有値の固有ベクトルは直交する
> (3)（**スペクトル定理**）直交行列 $P$ で ${}^tPAP = P^{-1}AP$ を対角行列にできる

**証明** (1) $A\boldsymbol{x} = \lambda\boldsymbol{x}$、$\boldsymbol{x} \in \mathbb{C}^n$、$\boldsymbol{x} \ne \boldsymbol{0}$ とし、$s = {}^t\overline{\boldsymbol{x}}A\boldsymbol{x} = \lambda\,{}^t\overline{\boldsymbol{x}}\boldsymbol{x} = \lambda\sum\lvert x_i\rvert^2$ とおきます。$A$ が実で対称なので

$$\overline{s} = {}^t\boldsymbol{x}A\overline{\boldsymbol{x}} = {}^t\big({}^t\boldsymbol{x}A\overline{\boldsymbol{x}}\big) = {}^t\overline{\boldsymbol{x}}\,{}^tA\,\boldsymbol{x} = s$$

（$1 \times 1$ 行列は転置しても同じ）。$s$ と $\sum\lvert x_i\rvert^2 > 0$ が実数なので $\lambda$ も実数。$A - \lambda E$ が実行列なので、掃き出しは実数の中ででき、実の解 $\boldsymbol{x} \ne \boldsymbol{0}$ がとれます。
(2) $A\boldsymbol{p} = \lambda\boldsymbol{p}$、$A\boldsymbol{q} = \mu\boldsymbol{q}$ なら、定理 2.3 (3) と ${}^tA = A$ から

$$\lambda(\boldsymbol{p} \cdot \boldsymbol{q}) = (A\boldsymbol{p}) \cdot \boldsymbol{q} = \boldsymbol{p} \cdot (A\boldsymbol{q}) = \mu(\boldsymbol{p} \cdot \boldsymbol{q})$$

$(\lambda - \mu)(\boldsymbol{p} \cdot \boldsymbol{q}) = 0$ で $\lambda \ne \mu$ なので $\boldsymbol{p} \cdot \boldsymbol{q} = 0$。
(3) $n$ についての帰納法。(1) で実の固有値 $\lambda_1$ と単位固有ベクトル $\boldsymbol{u}_1$ をとり、定理 6.6・9.2 で正規直交基底 $\boldsymbol{u}_1, \dots, \boldsymbol{u}_n$ に延ばして $Q = (\boldsymbol{u}_1\ \cdots\ \boldsymbol{u}_n)$ とします。$A\boldsymbol{u}_1 = \lambda_1\boldsymbol{u}_1$ なので ${}^tQAQ$ の第1列は $(\lambda_1, 0, \dots, 0)$。${}^tQAQ$ は対称（${}^t({}^tQAQ) = {}^tQ\,{}^tA\,Q$）なので第1行も同じで

$${}^tQAQ = \begin{pmatrix} \lambda_1 & {}^t\boldsymbol{0} \\ \boldsymbol{0} & A' \end{pmatrix}$$

$A'$ は $n - 1$ 次の実対称行列なので、帰納法の仮定で直交行列 $Q'$ により対角化できます。$P = Q\begin{pmatrix} 1 & {}^t\boldsymbol{0} \\ \boldsymbol{0} & Q' \end{pmatrix}$ は直交行列の積で直交行列、${}^tPAP$ は対角行列。∎

8章では対角化できない行列もありましたが、対称行列にその心配はありません。

> **手順** (1) 固有値を求める　(2) 各固有空間の基底を求める　(3) 同じ固有空間の中でグラム・シュミット（ちがう固有空間どうしは (2) で自動的に直交）　(4) 全部を列に並べて $P$

### 例題 9-2

$A = \begin{pmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}$ を直交行列で対角化せよ。

**解答** 第1行に第2行と第3行を足すと、第1行が $(\lambda - 4)(1, 1, 1)$ になります。くくり出して、第2行・第3行から第1行を引くと

$$\varphi_A(\lambda) = (\lambda - 4)\begin{vmatrix} 1 & 1 & 1 \\ -1 & \lambda - 2 & -1 \\ -1 & -1 & \lambda - 2 \end{vmatrix} = (\lambda - 4)\begin{vmatrix} 1 & 1 & 1 \\ 0 & \lambda - 1 & 0 \\ 0 & 0 & \lambda - 1 \end{vmatrix} = (\lambda - 4)(\lambda - 1)^2$$

（2つめの変形は、第2行・第3行に第1行を**足す**）。

- $\lambda = 4$: $A - 4E$ を掃き出すと $x = y = z$。$\boldsymbol{u}_1 = \frac{1}{\sqrt{3}}(1, 1, 1)$
- $\lambda = 1$: $A - E$ の行はすべて $(1, 1, 1)$ で $x + y + z = 0$（2次元）。その中で直交する2つ $(1, -1, 0)$、$(1, 1, -2)$ を選ぶ

$$P = \begin{pmatrix} \frac{1}{\sqrt{3}} & \frac{1}{\sqrt{2}} & \frac{1}{\sqrt{6}} \\ \frac{1}{\sqrt{3}} & -\frac{1}{\sqrt{2}} & \frac{1}{\sqrt{6}} \\ \frac{1}{\sqrt{3}} & 0 & -\frac{2}{\sqrt{6}} \end{pmatrix}, \qquad {}^tPAP = \mathrm{diag}(4, 1, 1)$$

## 2次形式

$ax^2 + 2bxy + cy^2 = {}^t\boldsymbol{x}A\boldsymbol{x}$、$A = \begin{pmatrix} a & b \\ b & c \end{pmatrix}$ のような式を**2次形式**といいます（$n$ 変数でも、係数を半分ずつ分けて対称行列で書ける）。

> **定理 9.6** $A$ を実対称、固有値を $\lambda_1 \ge \cdots \ge \lambda_n$、${}^tPAP = \mathrm{diag}(\lambda_1, \dots, \lambda_n)$ とする。
> (1) $\boldsymbol{x} = P\boldsymbol{X}$ とおくと ${}^t\boldsymbol{x}A\boldsymbol{x} = \lambda_1X_1^2 + \cdots + \lambda_nX_n^2$（**標準形**）
> (2) $\lvert\boldsymbol{x}\rvert = 1$ のとき $\lambda_n \le {}^t\boldsymbol{x}A\boldsymbol{x} \le \lambda_1$。最大値 $\lambda_1$ は $\lambda_1$ の単位固有ベクトルでとる
> (3) すべての $\boldsymbol{x} \ne \boldsymbol{0}$ で ${}^t\boldsymbol{x}A\boldsymbol{x} > 0$（**正定値**）$\iff$ 固有値がすべて正

**証明** (1) ${}^t\boldsymbol{x}A\boldsymbol{x} = {}^t\boldsymbol{X}\,({}^tPAP)\,\boldsymbol{X}$。(2) $P$ は長さを変えないので $\lvert\boldsymbol{X}\rvert = 1$、つまり $\sum X_i^2 = 1$。

$$\lambda_n = \lambda_n\sum X_i^2 \le \sum\lambda_iX_i^2 \le \lambda_1\sum X_i^2 = \lambda_1$$

右の等号は $\boldsymbol{X} = \boldsymbol{e}_1$、つまり $\boldsymbol{x} = P\boldsymbol{e}_1$（$P$ の第1列、$\lambda_1$ の固有ベクトル）のとき。(3) ⇐ は (1)。⇒ は $\boldsymbol{x}$ を $\lambda_i$ の固有ベクトルにすると ${}^t\boldsymbol{x}A\boldsymbol{x} = \lambda_i\lvert\boldsymbol{x}\rvert^2 > 0$。∎

(2) は10章の主成分分析の中心です。

### 例題 9-3

曲線 $5x^2 - 4xy + 2y^2 = 6$ はどんな図形か。

**解答** $A = \begin{pmatrix} 5 & -2 \\ -2 & 2 \end{pmatrix}$、$\varphi_A = \lambda^2 - 7\lambda + 6 = (\lambda - 1)(\lambda - 6)$。

- $\lambda = 1$: $4x - 2y = 0$ より $\frac{1}{\sqrt{5}}(1, 2)$
- $\lambda = 6$: $-x - 2y = 0$ より $\frac{1}{\sqrt{5}}(-2, 1)$

この2つを新しい $X$ 軸・$Y$ 軸にとると $X^2 + 6Y^2 = 6$、つまり $\frac{X^2}{6} + Y^2 = 1$。$(1, 2)$ の方向に半径 $\sqrt{6}$、$(-2, 1)$ の方向に半径 1 の斜めの楕円です。

![5x² − 4xy + 2y² = 6 は、固有ベクトルの向きを軸にした楕円](images/ellipse.svg)

## 練習問題

1. $\begin{pmatrix} \frac{3}{5} & -\frac{4}{5} \\ \frac{4}{5} & \frac{3}{5} \end{pmatrix}$ が直交行列であることを確かめよ。
2. $A = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ を直交行列で対角化せよ。
3. $x^2 + 4xy + y^2 = 3$ はどんな図形か。
4. （証明）直交行列の実の固有値は $\pm 1$ であることを示せ。
5. （証明）どんな実行列 $A$ でも、${}^tAA$ は対称で、固有値はすべて 0 以上であることを示せ。
6. （証明）$\lvert\boldsymbol{x}\rvert = 1$ の範囲で $3x^2 + 2xy + 3y^2$ の最大値と最小値を求めよ。

## 練習問題の答え

1. 列どうしの内積 $-\frac{12}{25} + \frac{12}{25} = 0$、長さ $\sqrt{\frac{9}{25} + \frac{16}{25}} = 1$。正規直交（定理 9.4）。$\det = 1$ で回転
2. 固有値 $3, -1$、固有ベクトル $(1, 1)$、$(1, -1)$。$P = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$、${}^tPAP = \mathrm{diag}(3, -1)$
3. 2の行列で $3X^2 - Y^2 = 3$、つまり $X^2 - \frac{Y^2}{3} = 1$。$(1, 1)$ の方向を軸とする双曲線（固有値に負があるので楕円ではない）
4. $P\boldsymbol{x} = \lambda\boldsymbol{x}$（$\boldsymbol{x}$ は実、$\ne \boldsymbol{0}$）なら、定理 9.4 (c) で $\lvert\boldsymbol{x}\rvert = \lvert P\boldsymbol{x}\rvert = \lvert\lambda\rvert\lvert\boldsymbol{x}\rvert$。よって $\lvert\lambda\rvert = 1$
5. ${}^t({}^tAA) = {}^tAA$。$\lambda$ を固有値、$\boldsymbol{x}$ を実の固有ベクトル（定理 9.5 (1)）とすると $\lambda\lvert\boldsymbol{x}\rvert^2 = {}^t\boldsymbol{x}\,{}^tAA\boldsymbol{x} = \lvert A\boldsymbol{x}\rvert^2 \ge 0$
6. $A = \begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$、$\varphi_A = (\lambda - 3)^2 - 1 = (\lambda - 2)(\lambda - 4)$。定理 9.6 (2) で最大値 4（$\boldsymbol{x} = \pm\frac{1}{\sqrt{2}}(1, 1)$）、最小値 2（$\pm\frac{1}{\sqrt{2}}(1, -1)$）
