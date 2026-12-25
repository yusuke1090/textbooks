# 付録A. 定理と公式のまとめ

## ベクトルと行列（1〜3章）

| 項目 | 式・性質 |
| --- | --- |
| コーシー・シュワルツ（定理 1.2） | $\lvert\boldsymbol{a} \cdot \boldsymbol{b}\rvert \le \lvert\boldsymbol{a}\rvert\lvert\boldsymbol{b}\rvert$ |
| 三角不等式（系 1.3） | $\lvert\boldsymbol{a} + \boldsymbol{b}\rvert \le \lvert\boldsymbol{a}\rvert + \lvert\boldsymbol{b}\rvert$ |
| 正射影（定理 1.4） | $\dfrac{\boldsymbol{a} \cdot \boldsymbol{b}}{\lvert\boldsymbol{a}\rvert^2}\boldsymbol{a}$ |
| 外積（定理 1.5） | $\lvert\boldsymbol{a} \times \boldsymbol{b}\rvert^2 = \lvert\boldsymbol{a}\rvert^2\lvert\boldsymbol{b}\rvert^2 - (\boldsymbol{a} \cdot \boldsymbol{b})^2$ |
| 積 | $(AB)_{ij} = \sum_k a_{ik}b_{kj}$、一般に $AB \ne BA$ |
| 転置（定理 2.3） | ${}^t(AB) = {}^tB\,{}^tA$、$(A\boldsymbol{x}) \cdot \boldsymbol{y} = \boldsymbol{x} \cdot ({}^tA\boldsymbol{y})$ |
| トレース（定理 2.4） | $\mathrm{tr}(AB) = \mathrm{tr}(BA)$ |
| 2次の逆行列（定理 3.2） | $\dfrac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$ |
| 積の逆行列（命題 3.3） | $(AB)^{-1} = B^{-1}A^{-1}$ |
| 回転（例題 3-6） | $R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$、$R(\beta)R(\alpha) = R(\alpha + \beta)$ |
| 面積（定理 3.6） | 平行四辺形の面積は $\lvert ad - bc\rvert$ |

## 連立方程式と行列式（4・5章）

| 項目 | 式・性質 |
| --- | --- |
| 解の存在（定理 4.3） | 解がある $\iff \mathrm{rank}\,A = \mathrm{rank}(A \mid \boldsymbol{b})$。自由な文字は $n - \mathrm{rank}\,A$ 個 |
| 系 4.4 | 式が未知数より少ない同次方程式は、$\boldsymbol{0}$ でない解を持つ |
| 逆行列（定理 4.5） | $(A \mid E) \to (E \mid A^{-1})$ |
| 置換の式（定理 5.3） | $\det A = \sum_\sigma\mathrm{sgn}(\sigma)\,a_{1\sigma(1)}\cdots a_{n\sigma(n)}$ |
| 性質（定理 5.4） | 行の入れかえで符号、$\det{}^tA = \det A$、$\det(AB) = \det A\det B$ |
| 余因子展開（定理 5.5） | $\det A = \sum_j a_{ij}\tilde{a}_{ij}$、$\tilde{a}_{ij} = (-1)^{i+j}D_{ij}$ |
| 逆行列（定理 5.6） | $A^{-1} = \dfrac{1}{\det A}\tilde{A}$ |
| クラメル（定理 5.7） | $x_j = \dfrac{\det A_j}{\det A}$ |

## ベクトル空間と線形写像（6・7章）

| 項目 | 式・性質 |
| --- | --- |
| 次元（系 6.5） | 基底の個数は一定で、それが $\dim V$ |
| 次元公式（定理 6.7） | $\dim(W_1 + W_2) = \dim W_1 + \dim W_2 - \dim(W_1 \cap W_2)$ |
| 表現行列（定理 7.1） | 基底の行き先の座標を列に並べる |
| 次元定理（定理 7.4） | $\dim\mathrm{Ker}\,f + \dim\mathrm{Im}\,f = \dim V$ |
| ランク（系 7.6） | 行ランク = 列ランク |
| 基底の取りかえ（定理 7.7） | $B = P^{-1}AP$ |

## 固有値と内積空間（8〜10章）

| 項目 | 式・性質 |
| --- | --- |
| 固有多項式（定理 8.2） | $\varphi_A(\lambda) = \det(\lambda E - A)$、固有値の和 $= \mathrm{tr}\,A$、積 $= \det A$ |
| 対角化（定理 8.3・8.6） | 固有ベクトルで基底が作れる $\iff$ 各固有値で幾何的重複度 = 代数的重複度 |
| ケーリー・ハミルトン（定理 8.7） | $\varphi_A(A) = O$ |
| 正規直交基底（命題 9.1） | $\boldsymbol{x} = \sum_i(\boldsymbol{x}, \boldsymbol{u}_i)\,\boldsymbol{u}_i$ |
| 正射影（定理 9.3） | $P_W\boldsymbol{x}$ は $W$ の中で $\boldsymbol{x}$ に一番近い |
| 直交行列（定理 9.4） | ${}^tPP = E$、内積を変えない、$\det P = \pm 1$ |
| スペクトル定理（定理 9.5） | 実対称行列は直交行列で対角化できる |
| 2次形式（定理 9.6） | $\lvert\boldsymbol{x}\rvert = 1$ で $\lambda_n \le {}^t\boldsymbol{x}A\boldsymbol{x} \le \lambda_1$ |
| 正規方程式（定理 10.2） | ${}^tXX\hat{\boldsymbol{\beta}} = {}^tX\boldsymbol{y}$ |
| 主成分（定理 10.3） | 分散 ${}^t\boldsymbol{w}C\boldsymbol{w}$ の最大は $\lambda_1$、全体の分散は $\mathrm{tr}\,C$ |
| 特異値分解（定理 10.4） | $A = U\Sigma\,{}^tV$、$\sigma_i^2$ は ${}^tAA$ の固有値 |

## 正方行列 $A$（$n$ 次）について、同じ意味の言いかえ

- $A$ は正則（逆行列を持つ）
- $\det A \ne 0$
- $\mathrm{rank}\,A = n$
- $A$ の列（行）ベクトルは1次独立
- $\mathrm{Ker}\,A = \{\boldsymbol{0}\}$
- どんな $\boldsymbol{b}$ にも、$A\boldsymbol{x} = \boldsymbol{b}$ の解がただ1つある
- 0 は $A$ の固有値ではない
