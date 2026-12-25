# 1. 集合族とσ加法族

この教科書は、ルベーグ積分を中心とする測度論を、数学科で学ぶレベルで、**定義 → 定理 → 証明**の順に進めます。前提は、集合と写像、実数の上限・下限、$\varepsilon$-$\delta$ 論法、$\mathbb{R}$ の開集合です。「確率論の教科書」は、この本の上に建てます。

## なぜ測度論か

リーマン積分には2つの弱点があります。

- $1_{\mathbb{Q}}$（有理数で 1、無理数で 0）は $[0, 1]$ でリーマン積分できない。どの小区間にも有理数と無理数があるので、上の和はいつも 1、下の和はいつも 0
- $\lim\int f_n = \int\lim f_n$ を言うには、ふつう一様収束が要る

そこで、区間の長さを広げて、たくさんの集合 $A$ に「大きさ」$\mu(A)$ を決め、それで積分を作りなおします。大きさには**可算加法性**

$$A_1, A_2, \dots \text{ が互いに素} \implies \mu\Big(\bigcup_{n} A_n\Big) = \sum_{n} \mu(A_n)$$

を求めます。ところが、$\mathbb{R}$ のすべての部分集合に、平行移動で変わらない可算加法的な「長さ」を決めることはできません（4章の定理 4.5）。そこで、大きさを測る集合の範囲を先に決めておきます。それが σ加法族です。

## 集合の演算

全体集合 $X$ を決め、$A^c = X \setminus A$ と書きます。**ド・モルガンの法則** $\left(\bigcup_n A_n\right)^c = \bigcap_n A_n^c$、$\left(\bigcap_n A_n\right)^c = \bigcup_n A_n^c$ は、添字が非可算でも成り立ちます。

**定義** 集合の列 $A_1, A_2, \dots$ について

$$\limsup_{n\to\infty} A_n = \bigcap_{n=1}^{\infty}\bigcup_{k=n}^{\infty} A_k, \qquad \liminf_{n\to\infty} A_n = \bigcup_{n=1}^{\infty}\bigcap_{k=n}^{\infty} A_k$$

式を読むと、$x \in \limsup A_n$ は「どの $n$ より先にも $x \in A_k$ となる $k$ がある」、つまり **$x$ は無限個の $A_k$ に入る**ことです。$x \in \liminf A_n$ は「ある $n$ から先はずっと $x \in A_k$」、つまり **有限個を除くすべての $A_k$ に入る**ことです。よって $\liminf A_n \subset \limsup A_n$。指示関数 $1_A$（$A$ で 1、外で 0）で書くと

$$1_{\limsup A_n} = \limsup_{n} 1_{A_n}, \qquad 1_{\liminf A_n} = \liminf_{n} 1_{A_n}$$

$A_1 \subset A_2 \subset \cdots$ で $A = \bigcup A_n$ のとき $A_n \uparrow A$、$A_1 \supset A_2 \supset \cdots$ で $A = \bigcap A_n$ のとき $A_n \downarrow A$ と書きます。

### 例 1-1

$A_n = [0, 1]$（$n$ が奇数）、$A_n = [1, 2]$（$n$ が偶数）なら、$\limsup A_n = [0, 2]$、$\liminf A_n = \{1\}$。

## σ加法族

**定義** $X$ の部分集合の族 $\mathcal{F}$ が次を満たすとき、**σ加法族**（σ代数）といい、$(X, \mathcal{F})$ を**可測空間**、$\mathcal{F}$ の元を**可測集合**といいます。

1. $X \in \mathcal{F}$
2. $A \in \mathcal{F} \implies A^c \in \mathcal{F}$
3. $A_1, A_2, \dots \in \mathcal{F} \implies \bigcup_{n} A_n \in \mathcal{F}$

3 を有限個の和だけにしたものを**有限加法族**（代数）といいます。

> **命題 1.1** σ加法族 $\mathcal{F}$ について、(1) $\emptyset \in \mathcal{F}$　(2) 可算個の共通部分、有限個の和・共通部分、差 $A \setminus B$ も $\mathcal{F}$ に入る　(3) $A_n \in \mathcal{F}$ なら $\limsup A_n$、$\liminf A_n \in \mathcal{F}$

**証明** (1) $\emptyset = X^c$。(2) ド・モルガンで $\bigcap A_n = (\bigcup A_n^c)^c$。有限個は $A_{k} = \emptyset$（和）、$A_k = X$（共通部分）を続けて可算個にする。$A \setminus B = A \cap B^c$。(3) 定義の式が可算個の和と共通部分だけでできている。∎

- $\{\emptyset, X\}$（一番小さい）、$2^X$（すべての部分集合。一番大きい）
- $A \subset X$ について $\{\emptyset, A, A^c, X\}$
- $\{A \subset X \mid A \text{ か } A^c \text{ が可算}\}$（**可算・補可算 σ加法族**）

$\mathbb{R}$ で、$(a, b]$ 型の区間の有限個の互いに素な和の全体 $\mathcal{A}_0$（$(a, \infty)$、$(-\infty, b]$、$\emptyset$、$\mathbb{R}$ も入れる）は有限加法族ですが、σ加法族ではありません。$\bigcup_n (0, 1 - \frac{1}{n}] = (0, 1)$ は、$\mathcal{A}_0$ の元で書けないからです（$(0, 1) = \bigcup_{i \le m}(a_i, b_i]$ なら、最大の $b_i$ が $(0, 1)$ に入り $b_i < 1$、すると $b_i$ と 1 の間が抜ける）。

## 生成されるσ加法族

> **命題 1.2** σ加法族の族 $\{\mathcal{F}_\lambda\}_{\lambda \in \Lambda}$（非可算でもよい）の共通部分 $\bigcap_\lambda \mathcal{F}_\lambda$ はσ加法族。

**証明** 1〜3 は、どの $\mathcal{F}_\lambda$ でも成り立つので、共通部分でも成り立つ。∎

部分集合の族 $\mathcal{C}$ を含むσ加法族（$2^X$ がある）の共通部分を $\sigma(\mathcal{C})$ と書き、$\mathcal{C}$ が**生成するσ加法族**といいます。$\mathcal{C}$ を含む一番小さいσ加法族です。

**定義** 位相空間 $X$ の開集合全体が生成するσ加法族を**ボレル集合族** $\mathcal{B}(X)$、その元を**ボレル集合**といいます。

> **命題 1.3** $\mathcal{B}(\mathbb{R}) = \sigma(\{(a, b] \mid a < b\}) = \sigma(\{(-\infty, a] \mid a \in \mathbb{R}\})$。

**証明** 3つを $\mathcal{B}$、$\mathcal{B}_1$、$\mathcal{B}_2$ とします。$\sigma(\mathcal{C}) \subset \mathcal{G}$ を言うには、**$\mathcal{C} \subset \mathcal{G}$ を言えば十分**です（$\mathcal{G}$ は $\mathcal{C}$ を含むσ加法族の1つなので）。

- $\mathcal{B}_1 \subset \mathcal{B}$: $(a, b] = \bigcap_n (a, b + \frac{1}{n})$ は開集合の可算個の共通部分
- $\mathcal{B} \subset \mathcal{B}_1$: $\mathbb{R}$ の開集合 $U$ は、$U$ に含まれる有理数を端点とする開区間の和で、それは可算個。$(a, b) = \bigcup_n (a, b - \frac{1}{n}]$
- $\mathcal{B}_1 = \mathcal{B}_2$: $(a, b] = (-\infty, b] \setminus (-\infty, a]$、$(-\infty, a] = \bigcup_n (a - n, a]$。∎

$\mathbb{R}^d$ でも同じく、$\mathcal{B}(\mathbb{R}^d)$ は直方体 $(a_1, b_1] \times \cdots \times (a_d, b_d]$ で生成されます。

$\sigma(\mathcal{C})$ の元を1つずつ書き出す方法はありません。そこで性質を示すときは、「**性質を満たす集合の全体がσ加法族で、$\mathcal{C}$ を含む**」ことを示します（**良い集合の原理**）。

## π系とλ系

**定義** $\mathcal{P}$ が有限個の共通部分で閉じているとき **π系**、$\mathcal{D}$ が次を満たすとき **λ系**（ディンキン系）といいます。

1. $X \in \mathcal{D}$
2. $A, B \in \mathcal{D}$、$A \subset B \implies B \setminus A \in \mathcal{D}$
3. $A_n \in \mathcal{D}$、$A_n \uparrow A \implies A \in \mathcal{D}$

> **補題 1.4** π系でもありλ系でもある族は、σ加法族。

**証明** 補集合は $X \setminus A$。$A \cup B = (A^c \cap B^c)^c$ で有限個の和に閉じる。可算個の和は $B_n = A_1 \cup \cdots \cup A_n \uparrow \bigcup A_n$。∎

> **定理 1.5**（ディンキンの π-λ 定理）$\mathcal{P}$ がπ系で、λ系 $\mathcal{D}$ が $\mathcal{P}$ を含むなら、$\sigma(\mathcal{P}) \subset \mathcal{D}$。

**証明** $\mathcal{P}$ を含む一番小さいλ系を $\delta(\mathcal{P})$ とします（λ系の共通部分はλ系）。$\delta(\mathcal{P})$ がπ系であることを示せば、補題 1.4 でσ加法族なので $\sigma(\mathcal{P}) \subset \delta(\mathcal{P}) \subset \mathcal{D}$ です。

**1段目** $\mathcal{D}_1 = \{A \in \delta(\mathcal{P}) \mid \text{すべての } B \in \mathcal{P} \text{ で } A \cap B \in \delta(\mathcal{P})\}$ はλ系です。

$$(A' \setminus A) \cap B = (A' \cap B) \setminus (A \cap B), \qquad A_n \uparrow A \implies A_n \cap B \uparrow A \cap B$$

で、$A \cap B \subset A' \cap B$ なので2・3が成り立ちます。$\mathcal{P}$ はπ系なので $\mathcal{P} \subset \mathcal{D}_1$。最小性から $\mathcal{D}_1 = \delta(\mathcal{P})$。

**2段目** $\mathcal{D}_2 = \{A \in \delta(\mathcal{P}) \mid \text{すべての } B \in \delta(\mathcal{P}) \text{ で } A \cap B \in \delta(\mathcal{P})\}$ も同じ式でλ系で、1段目から $\mathcal{P} \subset \mathcal{D}_2$。よって $\mathcal{D}_2 = \delta(\mathcal{P})$、つまり $\delta(\mathcal{P})$ はπ系。∎

使い方は「π系の上で成り立つ性質が、λ系の条件を満たすなら、生成されるσ加法族全体で成り立つ」。2章で測度の一意性、「確率論の教科書」で独立性に使います。

## 練習問題

```quiz
Q: $X = \{1, 2, 3\}$ で、$\sigma(\{\{1\}\})$ の元はいくつありますか。
A: 4
E: $\{\emptyset, \{1\}, \{2, 3\}, X\}$ です。

Q: $X = \{1, 2, 3, 4\}$ で、$\sigma(\{\{1\}, \{2\}\})$ の元はいくつありますか。
A: 8
E: これ以上分けられない集合（原子）は $\{1\}$、$\{2\}$、$\{3, 4\}$ の3つ。その和の取り方で $2^3 = 8$ 個です。

Q: 例 1-1 の $\liminf A_n$ はただ1点です。その点はいくつですか。
A: 1
E: 有限個を除くすべての $A_n$ に入るのは、$[0, 1]$ と $[1, 2]$ の両方に入る点だけです。

Q: $X = \mathbb{R}$ の可算・補可算 σ加法族に、区間 $(0, 1)$ は入りますか（はい／いいえ）。
A: いいえ
E: $(0, 1)$ もその補集合も非可算です。だからこの族は $\mathcal{B}(\mathbb{R})$ より真に小さい。
```

```proof
Q: $(\liminf A_n)^c = \limsup A_n^c$ を示せ。
---
ド・モルガンの法則を2回使います。

$$\Big(\bigcup_{n}\bigcap_{k \ge n} A_k\Big)^c = \bigcap_{n}\Big(\bigcap_{k \ge n} A_k\Big)^c = \bigcap_{n}\bigcup_{k \ge n} A_k^c = \limsup A_n^c$$

言葉では「有限個を除くすべてに入る、ではない」は「無限個の補集合に入る」です。
```

```proof
Q: σ加法族 $\mathcal{F}_1$、$\mathcal{F}_2$ の和集合 $\mathcal{F}_1 \cup \mathcal{F}_2$ は、σ加法族とは限らないことを示せ。
---
$X = \{1, 2, 3\}$、$\mathcal{F}_1 = \{\emptyset, \{1\}, \{2, 3\}, X\}$、$\mathcal{F}_2 = \{\emptyset, \{2\}, \{1, 3\}, X\}$ とします。$\{1\}, \{2\} \in \mathcal{F}_1 \cup \mathcal{F}_2$ ですが、$\{1\} \cup \{2\} = \{1, 2\}$ はどちらにも入りません。
```

```proof
Q: $\mathcal{B}(\mathbb{R}) = \sigma(\{(-\infty, q] \mid q \in \mathbb{Q}\})$ を示せ。
---
右辺を $\mathcal{G}$ とします。$(-\infty, q]$ は閉集合なので $\mathcal{G} \subset \mathcal{B}(\mathbb{R})$。逆は、命題 1.3 から、すべての実数 $a$ で $(-\infty, a] \in \mathcal{G}$ を言えば十分です。$a$ に上から近づく有理数の列 $q_n \downarrow a$ をとると

$$(-\infty, a] = \bigcap_{n}(-\infty, q_n] \in \mathcal{G}$$

（$x \le a$ なら全部の $(-\infty, q_n]$ に入り、$x > a$ なら $q_n < x$ となる $n$ がある）。
```
