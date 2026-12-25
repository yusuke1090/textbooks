# 1. How spread out data is (variance and standard deviation)

This textbook is based on my study notes ([超基礎統計 (Very basic statistics)](https://note.com/k_1090/n/n920f21843b93) and [計量経済学の自分用まとめ (My econometrics summary)](https://note.com/k_1090/n/n98bcfaa3190b)), with explanations of the formulas and worked examples added. For how to write Python, see the "Python Textbook".

## Mean and deviation

The **mean** (sample mean) of $n$ data values $x_1, x_2, \dots, x_n$ is the sum of all the values divided by $n$.

$$\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i$$

How far each value is from the mean is called its **deviation**: $x_i - \bar{x}$.
The deviations always add up to 0, so to measure the spread we square the deviations first and then add them.

## Total variation and variance

The sum of the squared deviations is called the **total variation** (sum of squared deviations).

$$S_{xx} = \sum_{i=1}^{n} (x_i - \bar{x})^2$$

The total variation grows as you have more data, so we divide it by the number of values. This is the **variance**.

$$s^2 = \frac{1}{n}\sum_{i=1}^{n} (x_i - \bar{x})^2 = \frac{S_{xx}}{n}$$

The unit of the variance is squared (cm becomes cm²), so we take the square root to get back to the original unit. This is the **standard deviation**: $s = \sqrt{s^2}$.

### Worked example

Let's calculate with the data 2, 4, 4, 4, 5, 5, 7, 9 ($n=8$).

| $x_i$ | 2 | 4 | 4 | 4 | 5 | 5 | 7 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Deviation $x_i-\bar{x}$ | −3 | −1 | −1 | −1 | 0 | 0 | 2 | 4 |
| Squared deviation | 9 | 1 | 1 | 1 | 0 | 0 | 4 | 16 |

- Mean $\bar{x} = 40/8 = 5$
- Total variation $S_{xx} = 32$
- Variance $s^2 = 32/8 = 4$, standard deviation $s = 2$

You can also calculate the variance as "mean of the squares − square of the mean": $s^2 = \overline{x^2} - \bar{x}^2 = 29 - 25 = 4$. It comes out when you expand the square.

$$\frac{1}{n}\sum (x_i - \bar{x})^2 = \frac{1}{n}\sum x_i^2 - 2\bar{x} \cdot \underbrace{\frac{1}{n}\sum x_i}_{\bar{x}} + \bar{x}^2 = \overline{x^2} - \bar{x}^2$$

## Unbiased variance (dividing by n − 1)

When you use the data you have (a **sample**) to estimate the variance of a larger group (the **population**), divide by $n-1$ instead of $n$. This is called the **unbiased variance**.

$$s^2_{\text{unbiased}} = \frac{1}{n-1}\sum_{i=1}^{n} (x_i - \bar{x})^2$$

- The deviations are measured from the sample mean $\bar{x}$, not from the population mean, so dividing by $n$ gives a value a little smaller than the population variance. Dividing by $n-1$ corrects this
- $n-1$ is called the **degrees of freedom** (there is one constraint — the deviations add up to 0 — so only $n-1$ of them can move freely)
- In the example above, it is $32/7 \approx 4.57$

> Different software divides by different numbers. NumPy's `np.var(x)` divides by $n$, and pandas' `df.var()` divides by $n-1$.

```python
import numpy as np
import pandas as pd

x = np.array([2, 4, 4, 4, 5, 5, 7, 9])
print(x.mean())            # 5.0
print(np.var(x))           # 4.0 (divided by n)
print(np.var(x, ddof=1))   # 4.571... (divided by n-1)
print(np.std(x))           # 2.0
print(pd.Series(x).var())  # 4.571... (pandas uses n-1 by default)
```

### Why dividing by n comes out too small

Measure the deviations not from the mean $\bar{x}$ but from some other value $a$. Split $x_i - a = (x_i - \bar{x}) + (\bar{x} - a)$, square and add; since $\sum (x_i - \bar{x}) = 0$, the cross term drops out.

$$\sum (x_i - a)^2 = \sum (x_i - \bar{x})^2 + n(\bar{x} - a)^2$$

- The second term on the right is 0 or more, so the sum of squared deviations is smallest when $a = \bar{x}$. In the example above, measuring from $a = 6$ gives $32 + 8 \times 1^2 = 40$
- What we really want is the deviation from the population mean $\mu$, but we do not know $\mu$, so we use $\bar{x}$ instead. Then it always comes out smaller by $n(\bar{x} - \mu)^2$
- Working out how much smaller on average, $n$ lots of $\sigma^2$ shrink to $n-1$ lots (Chapter 6). That is why we divide by $n-1$

## Summary

- Square the deviations $x_i-\bar{x}$ and add them to get the total variation; divide by the number of values to get the variance
- The standard deviation is the square root of the variance, in the same unit as the data
- To estimate the population variance, divide by $n-1$ (unbiased variance). Check which one your software uses by default

## Exercises

```quiz
Q: What is the total variation (sum of squared deviations) of the data 2, 4, 6, 8?
A: 20
E: The mean is 5. Deviations are −3, −1, 1, 3, and their squares add up to 9 + 1 + 1 + 9 = 20.

Q: What is the variance (dividing by $n$) of 2, 4, 6, 8?
A: 5
E: Divide the total variation 20 by the count 4.

Q: What is the unbiased variance (dividing by $n-1$) of 2, 4, 6, 8? Give two decimal places.
A: 6.67
E: 20 ÷ 3 = 6.666…

Q: If the variance is 9, what is the standard deviation?
A: 3
E: The standard deviation is the square root of the variance, in the same units as the data.

Q: For the data 2, 4, 6, 8, what is the sum of squared deviations if you measure from 6 instead of the mean 5?
A: 24
E: $20 + 4 \times (5-6)^2 = 24$. Measuring from the mean always gives the smallest value.
```
