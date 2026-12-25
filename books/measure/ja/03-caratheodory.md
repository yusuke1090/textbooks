# 3. 外測度とカラテオドリの拡張定理

区間の長さは区間にしか決まっていません。それを $\mathcal{B}(\mathbb{R})$ 全体の測度に広げる道具が、この章のカラテオドリの定理です。流れは「**被覆で上から測る（外測度）→ 測り方がうまくいく集合だけを集める（可測集合）**」です。

## 外測度

**定義** $\mu^*: 2^X \to [0, \infty]$ が次を満たすとき**外測度**といいます。

1. $\mu^*(\emptyset) = 0$
2. $A \subset B \implies \mu^*(A) \le \mu^*(B)$
3. $\mu^*\left(\bigcup_n A_n\right) \le \sum_n \mu^*(A_n)$

すべての部分集合に決まっていますが、加法的とは限りません。

**定義**（カラテオドリ）$A \subset X$ が

$$\mu^*(E) = \mu^*(E \cap A) + \mu^*(E \cap A^c) \qquad (\text{すべての } E \subset X)$$

を満たすとき、**$\mu^*$-可測**といいます。$A$ で「どの集合 $E$ を切っても、大きさがきれいに分かれる」ことです。3 から $\le$ はいつも成り立つので、$\ge$ だけを確かめればよく、$\mu^*(E) = \infty$ の $E$ では明らかです。

> **定理 3.1**（カラテオドリ）$\mu^*$-可測な集合の全体 $\mathcal{M}$ はσ加法族で、$\mu^*$ を $\mathcal{M}$ に制限したものは完備な測度。

**証明** **補集合**: 定義が $A$ と $A^c$ で対称。

**有限和**: $A, B \in \mathcal{M}$ とします。$E$ を $A$ で切り、次に $E \cap A^c$ を $B$ で切ると

$$\mu^*(E) = \mu^*(E \cap A) + \mu^*(E \cap A^c \cap B) + \mu^*(E \cap A^c \cap B^c)$$

$E \cap (A \cup B) = (E \cap A) \cup (E \cap A^c \cap B)$ なので、劣加法性から前の2項は $\mu^*(E \cap (A \cup B))$ 以上。最後の項は $\mu^*(E \cap (A \cup B)^c)$。よって $A \cup B \in \mathcal{M}$ で、$\mathcal{M}$ は有限加法族。

**有限加法性**: $A_1, \dots, A_n \in \mathcal{M}$ が互いに素なら、$B_n = A_1 \cup \cdots \cup A_n$ について

$$\mu^*(E \cap B_n) = \sum_{k=1}^{n}\mu^*(E \cap A_k)$$

$n$ についての帰納法で、$E \cap B_n$ を $A_n$ で切ると $\mu^*(E \cap B_n) = \mu^*(E \cap A_n) + \mu^*(E \cap B_{n-1})$。

**可算和**: 互いに素な $A_k \in \mathcal{M}$ と $A = \bigcup A_k$ について、$B_n \in \mathcal{M}$、$B_n^c \supset A^c$ なので

$$\mu^*(E) = \mu^*(E \cap B_n) + \mu^*(E \cap B_n^c) \ge \sum_{k=1}^{n}\mu^*(E \cap A_k) + \mu^*(E \cap A^c)$$

$n \to \infty$ として、劣加法性を使うと

$$\mu^*(E) \ge \sum_{k=1}^{\infty}\mu^*(E \cap A_k) + \mu^*(E \cap A^c) \ge \mu^*(E \cap A) + \mu^*(E \cap A^c)$$

よって $A \in \mathcal{M}$。互いに素でない列は、定理 2.1 (3) の証明と同じく互いに素にできる（$\mathcal{M}$ は有限加法族なので差も入る）。$E = A$ とおくと、上の不等式は等号で $\mu^*(A) = \sum\mu^*(A_k)$。これが可算加法性。

**完備性**: $\mu^*(N) = 0$ なら、どの $E$ でも $\mu^*(E \cap N) + \mu^*(E \cap N^c) \le 0 + \mu^*(E)$ なので $N \in \mathcal{M}$。零集合の部分集合も外測度 0。∎

## 前測度から外測度を作る

**定義** 有限加法族 $\mathcal{A}_0$ 上の $\mu_0: \mathcal{A}_0 \to [0, \infty]$ が、$\mu_0(\emptyset) = 0$ で、「互いに素な $A_n \in \mathcal{A}_0$ の和がまた $\mathcal{A}_0$ に入るなら $\mu_0\left(\bigcup A_n\right) = \sum\mu_0(A_n)$」を満たすとき、**前測度**といいます。これで、すべての $E \subset X$ に

$$\mu^*(E) = \inf\Big\{\sum_{n}\mu_0(A_n) \ \Big|\ A_n \in \mathcal{A}_0,\ E \subset \bigcup_n A_n\Big\}$$

と決めます（**被覆で上から測る**）。

> **定理 3.2**（カラテオドリの拡張定理）$\mu_0$ が有限加法族 $\mathcal{A}_0$ 上の前測度なら
> (1) $\mu^*$ は外測度　(2) $\mathcal{A}_0 \subset \mathcal{M}$　(3) $\mathcal{A}_0$ の上で $\mu^* = \mu_0$
> よって $\mu^*$ は $\sigma(\mathcal{A}_0)$ 上の測度で $\mu_0$ を広げたもの。$\mu_0$ がσ有限なら、広げ方はただ1つ。

**証明** (1) 1・2 は定義から。3: $\sum\mu^*(A_n) < \infty$ としてよい。$\varepsilon > 0$ について、各 $A_n$ を $\sum_k\mu_0(A_{n,k}) \le \mu^*(A_n) + \varepsilon 2^{-n}$ となる $A_{n,k} \in \mathcal{A}_0$ で覆うと、全部で $\bigcup A_n$ を覆うので

$$\mu^*\Big(\bigcup_n A_n\Big) \le \sum_{n,k}\mu_0(A_{n,k}) \le \sum_n\mu^*(A_n) + \varepsilon$$

(3) $A \in \mathcal{A}_0$ は自分で覆えるので $\mu^*(A) \le \mu_0(A)$。逆に $A \subset \bigcup A_n$（$A_n \in \mathcal{A}_0$）なら、

$$B_n = A \cap A_n \setminus (A_1 \cup \cdots \cup A_{n-1}) \in \mathcal{A}_0$$

は互いに素で和が $A \in \mathcal{A}_0$。前測度の性質と単調性（有限加法性から）で $\mu_0(A) = \sum\mu_0(B_n) \le \sum\mu_0(A_n)$。下限をとって $\mu_0(A) \le \mu^*(A)$。

(2) $A \in \mathcal{A}_0$、$E \subset X$、$\varepsilon > 0$ とし、$E \subset \bigcup A_n$、$\sum\mu_0(A_n) \le \mu^*(E) + \varepsilon$ となる被覆をとります。$A_n \cap A$、$A_n \cap A^c \in \mathcal{A}_0$ はそれぞれ $E \cap A$、$E \cap A^c$ を覆うので

$$\mu^*(E \cap A) + \mu^*(E \cap A^c) \le \sum_n\big(\mu_0(A_n \cap A) + \mu_0(A_n \cap A^c)\big) = \sum_n\mu_0(A_n) \le \mu^*(E) + \varepsilon$$

最後に、定理 3.1 で $\mathcal{M}$ はσ加法族なので $\sigma(\mathcal{A}_0) \subset \mathcal{M}$。一意性は、有限加法族はπ系なので定理 2.3。∎

できた測度は $\mathcal{M}$ の上で完備です。$\mu_0$ がσ有限なら、$\mathcal{M}$ は $\sigma(\mathcal{A}_0)$ の完備化（定理 2.5）になります（練習問題の2問目がその鍵）。

## 前測度の可算加法性は外せない

$\mathbb{N}$ の、有限集合と補集合が有限な集合の全体 $\mathcal{A}_0$ は有限加法族です。$\mu_0(A) = 0$（$A$ が有限）、$1$（$A^c$ が有限）は有限加法的ですが、$\mathbb{N} = \bigcup\{n\}$ で $1 \ne \sum 0$ なので前測度ではありません。測度に広げることはできません。4章で区間の長さを広げるときも、**可算加法性を示すところが本番**です。

## 練習問題

```quiz
Q: $X = \{1, 2, 3\}$ で、$\mu^*(\emptyset) = 0$、空でない $E$ に $\mu^*(E) = 1$ とします。$\mu^*$-可測な集合はいくつありますか。
A: 2
E: $A = \{1\}$ なら $E = X$ で $\mu^*(X \cap A) + \mu^*(X \cap A^c) = 2 \ne 1$。可測なのは $\emptyset$ と $X$ だけです。

Q: $\mu^*(A) = 0$ の集合 $A$ は、いつも $\mu^*$-可測ですか（はい／いいえ）。
A: はい
E: 定理 3.1 の証明の最後（完備性）です。

Q: $X = \mathbb{N}$ で、$E$ が有限なら $\mu^*(E) = 0$、無限なら $1$ とします。これは外測度ですか（はい／いいえ）。
A: いいえ
E: $\mathbb{N} = \bigcup\{n\}$ で $1 > \sum 0 = 0$。可算劣加法性が成り立ちません。

Q: $\mathcal{A}_0$ 上の前測度 $\mu_0$ で、$A \in \mathcal{A}_0$、$\mu_0(A) = 4$ のとき、$\mu^*(A)$ はいくつですか。
A: 4
E: 定理 3.2 (3) です。
```

```proof
Q: 外測度 $\mu^*$ について、$\mu^*(N) = 0$ なら、すべての $E$ で $\mu^*(E \cup N) = \mu^*(E)$ を示せ。
---
単調性から $\mu^*(E) \le \mu^*(E \cup N)$。劣加法性から $\mu^*(E \cup N) \le \mu^*(E) + \mu^*(N) = \mu^*(E)$。
```

```proof
Q: 定理 3.2 の $\mu^*$ について、どの $E \subset X$ にも、$E \subset B$、$\mu^*(B) = \mu^*(E)$ となる $B \in \sigma(\mathcal{A}_0)$ があることを示せ。
---
$\mu^*(E) = \infty$ なら $B = X$。有限なら、各 $k$ で $E \subset \bigcup_n A_n^{(k)}$、$\sum_n\mu_0(A_n^{(k)}) \le \mu^*(E) + \frac{1}{k}$ となる被覆をとり、

$$B_k = \bigcup_n A_n^{(k)} \in \sigma(\mathcal{A}_0), \qquad B = \bigcap_k B_k$$

とおきます。$E \subset B$ で、劣加法性から $\mu^*(B) \le \mu^*(B_k) \le \mu^*(E) + \frac{1}{k}$。$k \to \infty$ で $\mu^*(B) \le \mu^*(E)$、単調性で逆も成り立ちます。
```

```proof
Q: $\mathbb{N}$ の有限・補有限集合の族 $\mathcal{A}_0$ と、$\mu_0(A) = 0$（有限）、$1$（補集合が有限）について、$\mu_0$ は有限加法的だが前測度ではないことを示せ。
---
有限加法性: 互いに素な $A, B \in \mathcal{A}_0$ のうち、補集合が有限なものは高々1つ（2つあれば $A \cap B$ も補集合が有限で空でない）。両方有限なら和も有限で $0 = 0 + 0$。一方だけ補有限なら和も補有限で $1 = 1 + 0$。前測度でないこと: $\{n\}$ は互いに素で和 $\mathbb{N} \in \mathcal{A}_0$ だが、$\mu_0(\mathbb{N}) = 1 \ne 0 = \sum_n\mu_0(\{n\})$。
```
