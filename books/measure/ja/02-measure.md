# 2. 測度

## 測度の定義

$[0, \infty]$ では $a + \infty = \infty$、$0 \cdot \infty = 0$ と約束します。

**定義** 可測空間 $(X, \mathcal{F})$ 上の写像 $\mu: \mathcal{F} \to [0, \infty]$ が

1. $\mu(\emptyset) = 0$
2. （**可算加法性**）互いに素な $A_1, A_2, \dots \in \mathcal{F}$ について $\mu\left(\bigcup_n A_n\right) = \sum_n \mu(A_n)$

を満たすとき**測度**といい、$(X, \mathcal{F}, \mu)$ を**測度空間**といいます。$\mu(X) < \infty$ なら**有限測度**、$\mu(X) = 1$ なら**確率測度**、$\mu(X_n) < \infty$ となる $X_n \uparrow X$ があれば **σ有限**といいます。

| 測度 | 定義 |
| --- | --- |
| 数え上げ測度 | $\mu(A) = $ $A$ の元の個数（無限なら $\infty$） |
| ディラック測度 $\delta_x$ | $\delta_x(A) = 1_A(x)$ |
| 点の重み | $\mu = \sum_i p_i\,\delta_{x_i}$（$p_i \ge 0$）、$\mu(A) = \sum_{x_i \in A} p_i$ |
| ルベーグ測度 $\lambda$ | $\lambda((a, b]) = b - a$ となる $\mathcal{B}(\mathbb{R})$ 上の測度（存在は4章） |

## 測度の基本性質

> **定理 2.1** $A, B, A_n \in \mathcal{F}$ について
> (1) 有限加法性: 互いに素なら $\mu(A \cup B) = \mu(A) + \mu(B)$
> (2) 単調性: $A \subset B \implies \mu(A) \le \mu(B)$。さらに $\mu(A) < \infty$ なら $\mu(B \setminus A) = \mu(B) - \mu(A)$
> (3) 可算劣加法性: $\mu\left(\bigcup_n A_n\right) \le \sum_n \mu(A_n)$
> (4) 下からの連続性: $A_n \uparrow A \implies \mu(A_n) \uparrow \mu(A)$
> (5) 上からの連続性: $A_n \downarrow A$、$\mu(A_1) < \infty \implies \mu(A_n) \downarrow \mu(A)$

**証明** (1) $A_1 = A$、$A_2 = B$、残りを $\emptyset$ として可算加法性。(2) $B = A \cup (B \setminus A)$ と (1) から $\mu(B) = \mu(A) + \mu(B \setminus A) \ge \mu(A)$。
(3) **互いに素にする**: $B_1 = A_1$、$B_n = A_n \setminus (A_1 \cup \cdots \cup A_{n-1})$ は互いに素で、$B_n \subset A_n$、$\bigcup B_n = \bigcup A_n$。よって

$$\mu\Big(\bigcup_n A_n\Big) = \sum_n \mu(B_n) \le \sum_n \mu(A_n)$$

(4) $A_0 = \emptyset$、$B_n = A_n \setminus A_{n-1}$ は互いに素で $A_n = B_1 \cup \cdots \cup B_n$、$A = \bigcup B_n$。

$$\mu(A) = \sum_{k=1}^{\infty}\mu(B_k) = \lim_{n\to\infty}\sum_{k=1}^{n}\mu(B_k) = \lim_{n\to\infty}\mu(A_n)$$

(5) $A_1 \setminus A_n \uparrow A_1 \setminus A$ に (4) と (2) を使うと $\mu(A_1) - \mu(A_n) \to \mu(A_1) - \mu(A)$。$\mu(A_1) < \infty$ なので引ける。∎

(5) の条件は外せません。$\mathbb{N}$ の数え上げ測度で $A_n = \{n, n+1, \dots\}$ なら、$\mu(A_n) = \infty$ ですが $\bigcap A_n = \emptyset$。

> **定理 2.2**（ボレル・カンテリの第1補題）$\sum_n \mu(A_n) < \infty$ なら $\mu(\limsup A_n) = 0$。

**証明** すべての $n$ で $\limsup A_k \subset \bigcup_{k \ge n} A_k$ なので、(2)(3) から

$$\mu(\limsup A_k) \le \sum_{k \ge n}\mu(A_k) \xrightarrow{n \to \infty} 0$$

（収束する級数の残りの和）。∎

「無限個の $A_n$ に入る点は、測度 0 しかない」。確率論では「起こる確率の和が有限なら、無限回は起きない」です。

## 測度の一意性

> **定理 2.3** $\mathcal{P}$ をπ系、$\mu$、$\nu$ を $\sigma(\mathcal{P})$ 上の測度とする。$\mathcal{P}$ の上で $\mu = \nu$ で、$E_n \in \mathcal{P}$、$E_n \uparrow X$、$\mu(E_n) < \infty$ となる列があれば、$\sigma(\mathcal{P})$ の上で $\mu = \nu$。

**証明** $E \in \mathcal{P}$、$\mu(E) < \infty$ を1つ決め、

$$\mathcal{D} = \{A \in \sigma(\mathcal{P}) \mid \mu(A \cap E) = \nu(A \cap E)\}$$

とおきます。$\mathcal{D}$ はλ系です: $X \in \mathcal{D}$（$\mu(E) = \nu(E)$）。$A \subset B$ なら、値が有限なので定理 2.1 (2) で

$$\mu((B \setminus A) \cap E) = \mu(B \cap E) - \mu(A \cap E) = \nu(B \cap E) - \nu(A \cap E) = \nu((B \setminus A) \cap E)$$

$A_n \uparrow A$ は定理 2.1 (4)。$\mathcal{P}$ はπ系なので $\mathcal{P} \subset \mathcal{D}$。π-λ 定理（定理 1.5）で $\mathcal{D} = \sigma(\mathcal{P})$。最後に $E = E_n$ として、$A \cap E_n \uparrow A$ と定理 2.1 (4) から $\mu(A) = \lim\mu(A \cap E_n) = \lim\nu(A \cap E_n) = \nu(A)$。∎

> **系 2.4** $\mathcal{B}(\mathbb{R})$ 上の確率測度 $\mu$、$\nu$ が、すべての $a$ で $\mu((-\infty, a]) = \nu((-\infty, a])$ なら $\mu = \nu$。

**証明** $\{(-\infty, a]\}$ は $(-\infty, a] \cap (-\infty, b] = (-\infty, \min(a, b)]$ でπ系、命題 1.3 で $\mathcal{B}(\mathbb{R})$ を生成し、$E_n = (-\infty, n]$ がとれる。∎

確率論では「**分布関数 $F(x) = P(X \le x)$ が分布を決める**」ということです。

有限性の条件は外せません。$\mathcal{P} = \{(a, b]\} \cup \{\emptyset\}$ の上で、数え上げ測度 $\mu$ と「空でない集合はすべて $\infty$」の $\nu$ はどちらも $\infty$ で一致しますが、$\mu(\{0\}) = 1 \ne \infty = \nu(\{0\})$。

## 零集合と完備化

$\mu(N) = 0$ の $N \in \mathcal{F}$ を**零集合**といい、零集合の外で成り立つ性質を「**ほとんどいたるところ**（a.e.）成り立つ」といいます。零集合の部分集合がいつも $\mathcal{F}$ に入るとき、$\mu$ は**完備**といいます。

> **定理 2.5** $\overline{\mathcal{F}} = \{A \cup N \mid A \in \mathcal{F},\ N \text{ はある零集合の部分集合}\}$ はσ加法族で、$\overline{\mu}(A \cup N) = \mu(A)$ は矛盾なく決まる完備な測度。

**証明** $N \subset Z$（$Z$ は零集合）とします。**補集合**: $(A \cup N)^c = (A^c \cap Z^c) \cup (A^c \cap Z \cap N^c)$ で、前は $\mathcal{F}$、後は $Z$ の部分集合。**可算和**: $\bigcup(A_n \cup N_n) = \bigcup A_n \cup \bigcup N_n$、$\bigcup N_n \subset \bigcup Z_n$ は零集合（定理 2.1 (3)）。**矛盾がないこと**: $A \cup N = A' \cup N'$ なら $A \subset A' \cup Z'$ なので $\mu(A) \le \mu(A') + \mu(Z') = \mu(A')$、逆も同じ。可算加法性は $\mu$ から、完備性は定義から。∎

## 練習問題

```quiz
Q: $\mathbb{N}$ の数え上げ測度で、$\mu(\{1, 2, \dots, 10\})$ はいくつですか。
A: 10

Q: $\mu = \delta_0 + 2\delta_1 + 3\delta_2$（$\mathbb{R}$ 上）のとき、$\mu([0.5, 3])$ はいくつですか。
A: 5
E: 入る点は 1 と 2 で、重みは $2 + 3$ です。

Q: $\mu = \sum_{n \ge 1} 2^{-n}\delta_n$ のとき、偶数全体の測度はいくつですか。
A: 0.333 | 1/3
E: $2^{-2} + 2^{-4} + \cdots = \frac{1/4}{1 - 1/4} = \frac{1}{3}$。

Q: $\mu(A) = 3$、$\mu(B) = 5$、$\mu(A \cap B) = 1$ のとき、$\mu(A \cup B)$ はいくつですか。
A: 7
E: $A \cup B = A \cup (B \setminus A)$ で、$\mu(B \setminus A) = 5 - 1 = 4$。

Q: $A_n \downarrow A$ で $\mu(A_n) = 1 + \frac{1}{n}$ のとき、$\mu(A)$ はいくつですか。
A: 1
E: $\mu(A_1) = 2 < \infty$ なので、上からの連続性が使えます。
```

```proof
Q: 有限測度 $\mu$ について、互いに素な集合の族 $\{A_i\}_{i \in I}$（$I$ は非可算でもよい）のうち、$\mu(A_i) > 0$ となるものは高々可算個であることを示せ。
---
$I_k = \{i \in I \mid \mu(A_i) > \frac{1}{k}\}$ とおきます。$i_1, \dots, i_m \in I_k$ が異なれば、有限加法性と単調性から

$$\frac{m}{k} < \sum_{j=1}^{m}\mu(A_{i_j}) = \mu\Big(\bigcup_{j}A_{i_j}\Big) \le \mu(X)$$

なので $I_k$ の元は $k\,\mu(X)$ 個より少ない。$\{i \mid \mu(A_i) > 0\} = \bigcup_k I_k$ は有限集合の可算和なので、高々可算です。
```

```proof
Q: $\mu(X) < \infty$ のとき、$\mu(\liminf A_n) \le \liminf\mu(A_n) \le \limsup\mu(A_n) \le \mu(\limsup A_n)$ を示せ。
---
$B_n = \bigcap_{k \ge n}A_k \uparrow \liminf A_n$ で、$B_n \subset A_n$ なので、下からの連続性から

$$\mu(\liminf A_n) = \lim_{n}\mu(B_n) \le \liminf_{n}\mu(A_n)$$

$C_n = \bigcup_{k \ge n}A_k \downarrow \limsup A_n$ で $C_n \supset A_n$、$\mu(C_1) \le \mu(X) < \infty$ なので、上からの連続性から $\mu(\limsup A_n) = \lim\mu(C_n) \ge \limsup\mu(A_n)$。
```

```proof
Q: 測度 $\mu$ と $A, B \in \mathcal{F}$ について、$\mu(A \cup B) + \mu(A \cap B) = \mu(A) + \mu(B)$ を示せ。
---
$A \cup B$ を互いに素な $A \setminus B$、$A \cap B$、$B \setminus A$ に分けます。有限加法性から

$$\mu(A \cup B) + \mu(A \cap B) = \mu(A \setminus B) + \mu(A \cap B) + \mu(B \setminus A) + \mu(A \cap B) = \mu(A) + \mu(B)$$

（$\mu(A) = \mu(A \setminus B) + \mu(A \cap B)$ と $B$ も同じ）。$[0, \infty]$ の足し算だけなので、値が $\infty$ でも成り立ちます。
```
