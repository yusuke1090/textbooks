# 5. 可測関数

積分したい関数は、「値が $a$ より大きい所」などの集合が測れるものです。

## 可測関数

$\overline{\mathbb{R}} = [-\infty, \infty]$ とします。

**定義** $(X, \mathcal{F})$ 上の $f: X \to \overline{\mathbb{R}}$ が、すべての $a \in \mathbb{R}$ で $\{f > a\} = \{x \mid f(x) > a\} \in \mathcal{F}$ を満たすとき、**$\mathcal{F}$-可測**（可測関数）といいます。$X = \mathbb{R}$、$\mathcal{F} = \mathcal{B}(\mathbb{R})$ のときは**ボレル可測**といいます。

> **命題 5.1** 次は同値: (a) すべての $a$ で $\{f > a\} \in \mathcal{F}$　(b) $\{f \ge a\} \in \mathcal{F}$　(c) $\{f < a\} \in \mathcal{F}$　(d) $\{f \le a\} \in \mathcal{F}$

**証明** (a)⇒(b): $\{f \ge a\} = \bigcap_n\{f > a - \frac{1}{n}\}$。(b)⇒(c): 補集合。(c)⇒(d): $\{f \le a\} = \bigcap_n\{f < a + \frac{1}{n}\}$。(d)⇒(a): 補集合。∎

> **命題 5.2** 実数値の $f$ が可測 $\iff$ すべてのボレル集合 $B$ で $f^{-1}(B) \in \mathcal{F}$。特に、連続関数 $g: \mathbb{R} \to \mathbb{R}$ はボレル可測で、$f$ が可測なら $g \circ f$ も可測。

**証明** ⇐ は $B = (a, \infty)$。⇒: $\mathcal{G} = \{B \subset \mathbb{R} \mid f^{-1}(B) \in \mathcal{F}\}$ は、逆像が補集合・和と入れかわる（$f^{-1}(B^c) = f^{-1}(B)^c$、$f^{-1}(\bigcup B_n) = \bigcup f^{-1}(B_n)$）のでσ加法族です。$(a, \infty) \in \mathcal{G}$ なので、命題 1.3 と同じく $\mathcal{G} \supset \mathcal{B}(\mathbb{R})$（**良い集合の原理**）。連続な $g$ では $\{g > a\}$ が開集合。$(g \circ f)^{-1}(B) = f^{-1}(g^{-1}(B))$。∎

一般に、可測空間の間の写像 $T: (X, \mathcal{F}) \to (Y, \mathcal{G})$ で、すべての $B \in \mathcal{G}$ について $T^{-1}(B) \in \mathcal{F}$ となるものを**可測写像**といいます。$\mathcal{G} = \sigma(\mathcal{C})$ なら、$\mathcal{C}$ の元の逆像だけを確かめれば十分です（同じ証明）。

- $1_A$ が可測 $\iff$ $A \in \mathcal{F}$（$\{1_A > a\}$ は $\emptyset$、$A$、$X$ のどれか）
- 単調な関数 $\mathbb{R} \to \mathbb{R}$ はボレル可測（$\{f > a\}$ は区間）

## 演算と極限

> **定理 5.3** $f$、$g$ が実数値の可測関数なら、$f + g$、$fg$、$cf$、$\max(f, g)$、$\min(f, g)$、$\lvert f\rvert$ も可測。

**証明** $f(x) + g(x) > a$ なら $f(x) > r > a - g(x)$ となる有理数 $r$ があるので

$$\{f + g > a\} = \bigcup_{r \in \mathbb{Q}}\big(\{f > r\} \cap \{g > a - r\}\big)$$

可算個の和なので可測。$f^2$ は命題 5.2（$x^2$ は連続）。$fg = \frac{1}{4}\big((f + g)^2 - (f - g)^2\big)$。$\{\max(f, g) > a\} = \{f > a\} \cup \{g > a\}$、$\min$ は共通部分、$\lvert f\rvert = \max(f, -f)$。∎

> **定理 5.4** $f_n$ が可測なら、$\sup_n f_n$、$\inf_n f_n$、$\limsup_n f_n$、$\liminf_n f_n$ は可測。特に、各点で $\lim f_n$ があれば可測。

**証明** $\{\sup_n f_n > a\} = \bigcup_n\{f_n > a\}$（$\sup$ が $a$ を超える $\iff$ どれかが $a$ を超える）。$\inf_n f_n = -\sup_n(-f_n)$。$\limsup_n f_n = \inf_n\sup_{k \ge n}f_k$。∎

リーマン積分では、連続関数の各点極限が連続とは限らず困りました。**可測関数は各点極限で閉じている**ので、極限をとってもこの範囲から出ません。

## 単関数による近似

有限個の値しかとらない可測関数 $\varphi = \sum_{i=1}^{m}a_i 1_{A_i}$（$A_i \in \mathcal{F}$）を**単関数**といいます。

> **定理 5.5** $f \ge 0$ が可測なら、単関数の列 $0 \le \varphi_1 \le \varphi_2 \le \cdots$ で、各点で $\varphi_n \to f$ となるものがある。$f$ が有界なら一様に収束する。

**証明** 値の軸を $2^{-n}$ 刻みに切ります。

$$\varphi_n = \sum_{k=1}^{n2^n}\frac{k-1}{2^n}\,1_{\{\frac{k-1}{2^n} \le f < \frac{k}{2^n}\}} + n\,1_{\{f \ge n\}}$$

つまり $\varphi_n(x)$ は、$f(x) < n$ なら $f(x)$ を $2^{-n}$ の倍数に切り下げた値、$f(x) \ge n$ なら $n$。

- **増加**: 刻みを半分にしても、切り下げた値は小さくならない
- **収束**: $f(x) < \infty$ なら、$n > f(x)$ で $0 \le f(x) - \varphi_n(x) < 2^{-n}$。$f(x) = \infty$ なら $\varphi_n(x) = n \to \infty$
- **一様**: $f \le M$ なら、$n > M$ で全部の $x$ について誤差 $< 2^{-n}$。∎

リーマン積分は**定義域**を細かく切りますが、ルベーグ積分はこの近似で**値域**を細かく切ります。6章の積分の定義は、この $\varphi_n$ の積分の極限です。

## ほとんどいたるところ

$\mu$ を測度とします。$\mu(\{f \ne g\}) = 0$ のとき、$f = g$ **a.e.** と書きます。$\mu$ が完備なら、$f = g$ a.e. で $g$ が可測なら $f$ も可測です（$\{f > a\}$ と $\{g > a\}$ のちがいは零集合の部分集合）。

## 関数が生成するσ加法族

$f: X \to \mathbb{R}$ について、$\sigma(f) = \{f^{-1}(B) \mid B \in \mathcal{B}(\mathbb{R})\}$ は（命題 5.2 の証明から）σ加法族で、$f$ を可測にする一番小さいσ加法族です。「$f$ の値を見てわかる事象の全体」と読めます。

> **定理 5.6**（ドゥーブ・ディンキン）$g: X \to \mathbb{R}$ が $\sigma(f)$-可測 $\iff$ あるボレル可測な $h: \mathbb{R} \to \mathbb{R}$ で $g = h \circ f$。

**証明** ⇐ は命題 5.2。⇒: $g = 1_A$（$A \in \sigma(f)$）なら $A = f^{-1}(B)$ で $g = 1_B \circ f$。単関数は、その1次結合。一般の $g$ は、定理 5.5 を $g^+ = \max(g, 0)$、$g^- = \max(-g, 0)$ に使って、各点で $\varphi_n \to g$ となる $\sigma(f)$-可測な単関数 $\varphi_n = h_n \circ f$ をとります。

$$h(y) = \begin{cases} \lim_n h_n(y) & \text{極限が実数で存在するとき} \\ 0 & \text{そのほか} \end{cases}$$

は可測です（極限が存在する所は、5章の練習問題の形の集合）。$y = f(x)$ では $h_n(y) = \varphi_n(x) \to g(x)$ なので $h(f(x)) = g(x)$。∎

「確率論の教科書」では、$X$ で条件をつけた期待値が $h(X)$ の形に書ける根拠になります。

## 練習問題

```quiz
Q: $1_{\mathbb{Q}}$ はボレル可測ですか（はい／いいえ）。
A: はい
E: $\mathbb{Q}$ は可算個の点の和で、ボレル集合です。

Q: 定理 5.5 の $\varphi_n$ で、$f(x) = 0.8$ のとき $\varphi_2(x)$ はいくつですか。
A: 0.75 | 3/4
E: $0.8$ を $\frac{1}{4}$ の倍数に切り下げます。

Q: 定理 5.5 の $\varphi_n$ で、$f(x) = 5$ のとき $\varphi_2(x)$ はいくつですか。
A: 2
E: $f(x) \ge n = 2$ なので $\varphi_2(x) = n$。

Q: $X = \{1, 2, 3\}$、$\mathcal{F} = \{\emptyset, \{1\}, \{2, 3\}, X\}$ で、$f(1) = 0$、$f(2) = 1$、$f(3) = a$ が $\mathcal{F}$-可測になる $a$ はいくつですか。
A: 1
E: 可測な関数は、分けられない集合 $\{2, 3\}$ の上で一定です。

Q: $A \ne \emptyset, X$ のとき、$\sigma(1_A)$ の元はいくつありますか。
A: 4
E: $\{\emptyset, A, A^c, X\}$。
```

```proof
Q: 実数値の可測関数の列 $f_n$ について、極限 $\lim f_n(x)$ が（実数で）存在する $x$ の全体は可測であることを示せ。
---
実数の列が収束する $\iff$ コーシー列なので

$$\{x \mid \lim f_n(x) \text{ が存在}\} = \bigcap_{k=1}^{\infty}\bigcup_{N=1}^{\infty}\bigcap_{m, n \ge N}\Big\{\lvert f_m - f_n\rvert < \frac{1}{k}\Big\}$$

$\lvert f_m - f_n\rvert$ は定理 5.3 で可測なので、中の集合は可測で、可算個の和と共通部分も可測です。
```

```proof
Q: $f$ が可測なら $\lvert f\rvert$ も可測だが、逆は成り立たないことを示せ。
---
前半は定理 5.3。逆の反例: 定理 4.5 の可測でない $V \subset [0, 1]$ について $f = 1_V - 1_{V^c}$ とすると、$\lvert f\rvert = 1$ は可測ですが、$\{f > 0\} = V$ は可測でないので $f$ は可測ではありません。
```

```proof
Q: 可測関数 $f$ の逆像について、$\{f = a\}$ と $\{f = \infty\}$ が可測であることを示せ。
---
$\{f = a\} = \{f \ge a\} \cap \{f \le a\}$ は命題 5.1 で可測。$\{f = \infty\} = \bigcap_n\{f > n\}$ は可算個の共通部分なので可測です。
```
