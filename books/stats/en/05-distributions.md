# 5. Common distributions (normal, χ², t, F)

## Normal distribution

The density function of the **normal distribution** $N(\mu, \sigma^2)$ with mean $\mu$ and variance $\sigma^2$ looks like this.

$$f(x) = \frac{1}{\sqrt{2\pi}\,\sigma} \exp\!\left(-\frac{(x - \mu)^2}{2\sigma^2}\right)$$

![The standard normal distribution, and the share within ±1σ and ±2σ of the mean](images/en/normal.svg)

- A bell shape, symmetric around the mean
- About 68% falls within the mean ±1σ, about 95% within ±2σ (exactly ±1.96σ), and about 99.7% within ±3σ
- If you add normally distributed variables or multiply one by a constant, the result is still normal
- Standardizing with $Z = (X-\mu)/\sigma$ gives the standard normal distribution $N(0,1)$
- Measurement errors and averages of many things come close to a normal distribution (the central limit theorem in Chapter 6)

### Where the formula comes from

We build the shape from how darts miss the centre of a dartboard.

1. **Shape**: Suppose the sideways miss $x$ and the up-down miss $y$ are independent, and how far a dart misses depends only on the distance from the centre, not the direction. Then $f(x)\,f(y) = g(x^2 + y^2)$
2. Take logs: $\log f(x) + \log f(y) = \log g(x^2 + y^2)$. The left side is a sum with $x^2$ and $y^2$ put in separately; the right side depends only on $x^2 + y^2$. That only happens when $\log f$ is a linear function of $x^2$, so $f(x) = C\,e^{-a x^2}$ ($a > 0$, because farther misses are rarer)
3. **Height**: Choose $C$ so the total area (total probability) is 1. Multiply $I = \int e^{-x^2/2}\,dx$ by itself and you get an integral over the whole board, which polar coordinates ($dx\,dy = r\,dr\,d\theta$) can do

$$I^2 = \iint e^{-\frac{x^2 + y^2}{2}}\,dx\,dy = \int_0^{2\pi}\!\!\int_0^{\infty} e^{-\frac{r^2}{2}}\,r\,dr\,d\theta = 2\pi \times 1$$

So $I = \sqrt{2\pi}$ and $C = 1/\sqrt{2\pi}$. The $\pi$ in the formula comes from this circle.

4. **Width**: With $a = \frac{1}{2}$ the variance is exactly 1 (the standard normal $\varphi(z) = \frac{1}{\sqrt{2\pi}} e^{-z^2/2}$). Use $\varphi'(z) = -z\,\varphi(z)$ and integrate by parts

$$E[Z^2] = \int z \cdot z\varphi(z)\,dz = \int z\,\big(-\varphi'(z)\big)\,dz = \big[-z\varphi(z)\big]_{-\infty}^{\infty} + \int \varphi(z)\,dz = 0 + 1 = 1$$

5. **Shift and stretch**: Put $X = \mu + \sigma Z$. It is stretched $\sigma$ times sideways, so to keep the area at 1 the height becomes $1/\sigma$ times. Substitute $z = (x - \mu)/\sigma$ and you get $f(x)$ above

## χ² (chi-squared) distribution

This is the distribution of the sum of squares of independent $Z_1, \dots, Z_k$ that follow the standard normal distribution. $k$ is called the **degrees of freedom**.

$$W = Z_1^2 + Z_2^2 + \cdots + Z_k^2 \sim \chi^2(k)$$

![How the shape of the χ² distribution changes with the degrees of freedom](images/en/chi2.svg)

- It only takes values of 0 or more and has a long tail to the right
- Its mean is $k$ and its variance is $2k$. Work out one $Z^2$ and multiply by $k$ (they are independent, so variances add too)
  - $E[Z^2] = V[Z] + (E[Z])^2 = 1 + 0 = 1$
  - $V[Z^2] = E[Z^4] - (E[Z^2])^2 = 3 - 1 = 2$. The same integration by parts gives $E[Z^4] = \int z^3 \cdot z\varphi(z)\,dz = 3\int z^2 \varphi(z)\,dz = 3$
- For the unbiased variance $s^2$ calculated from a sample from a normal distribution, $\dfrac{(n-1)s^2}{\sigma^2} \sim \chi^2(n-1)$ (next section)
- Uses: tests of variance, goodness-of-fit tests, tests of independence in cross tables

### Why the unbiased variance follows χ²(n−1)

Take $X_1, \dots, X_n$ independently from $N(\mu, \sigma^2)$.

1. Split the deviation from the population mean $\mu$ into two parts, with the sample mean $\bar{X}$ in between. Since $\sum (X_i - \bar{X}) = 0$, the cross term drops out

$$\sum (X_i - \mu)^2 = \sum (X_i - \bar{X})^2 + n(\bar{X} - \mu)^2$$

2. Divide both sides by $\sigma^2$, and all three terms become "sums of squared standard normals"

$$\underbrace{\sum \left(\frac{X_i - \mu}{\sigma}\right)^2}_{\chi^2(n)} = \underbrace{\frac{(n-1)s^2}{\sigma^2}}_{?} + \underbrace{\left(\frac{\bar{X} - \mu}{\sigma/\sqrt{n}}\right)^2}_{\chi^2(1)}$$

- Left: a sum of $n$ squared standardized values, so $\chi^2(n)$
- Second term on the right: $\bar{X} \sim N(\mu, \sigma^2/n)$ (Chapter 6) standardized and squared, so $\chi^2(1)$

3. The two terms on the right are independent. $s^2$ depends only on the deviations $X_i - \bar{X}$, and the covariance between a deviation and $\bar{X}$ is 0 (the only part of $\bar{X}$ related to $X_i$ is $\frac{1}{n}X_i$, so $\mathrm{Cov}(\bar{X}, X_i) = \sigma^2/n$)

$$\mathrm{Cov}(\bar{X},\, X_i - \bar{X}) = \mathrm{Cov}(\bar{X}, X_i) - V[\bar{X}] = \frac{\sigma^2}{n} - \frac{\sigma^2}{n} = 0$$

A covariance of 0 does not always mean independence (Chapter 4), but for things built by adding and subtracting normal $X_i$, a covariance of 0 is the same as independence (a property only the normal distribution has).

4. Adding independent χ² variables adds their degrees of freedom, so ? is $\chi^2(n-1)$. One of the $n$ was used up on $\bar{X}$, leaving $n-1$ (the same idea as the degrees of freedom in Chapter 1)

## t distribution

This distribution is built from a standard normal $Z$ and an independent $W$ that follows $\chi^2(k)$.

$$T = \frac{Z}{\sqrt{W / k}} \sim t(k)$$

![The t distribution and the standard normal distribution (the fewer the degrees of freedom, the heavier the tails)](images/en/t.svg)

- Symmetric around 0, with heavier tails than the normal distribution. As the degrees of freedom grow, it approaches the standard normal distribution
- Used when you do not know the population variance and use the sample standard deviation $s$ instead

$$\frac{\bar{X} - \mu}{s / \sqrt{n}} \sim t(n-1)$$

- Uses: tests and confidence intervals for a mean, t values of regression coefficients (Chapter 8)

### Why the tails are heavy

The denominator $\sqrt{W/k}$ wobbles around 1 (from the mean and variance of χ², $W/k$ has mean $k/k = 1$ and variance $2k/k^2 = 2/k$). When it happens to come out small, $T$ gets large, so the tails are heavy. When $k$ is large, the variance $2/k$ goes towards 0 and the denominator is almost 1. That is why $T$ approaches $Z$ (the standard normal).

### From the sample mean to the t distribution

Gather three ingredients and put them into how t is built.

1. **Numerator**: Standardize $\bar{X} \sim N(\mu, \sigma^2/n)$ (Chapter 6) to get $Z = \dfrac{\bar{X} - \mu}{\sigma/\sqrt{n}} \sim N(0, 1)$
2. **Denominator**: $W = \dfrac{(n-1)s^2}{\sigma^2} \sim \chi^2(n-1)$ (the χ² section)
3. **Independence**: $Z$ depends only on $\bar{X}$ and $W$ only on $s^2$, and $\bar{X}$ and $s^2$ are independent (the χ² section)
4. **Put together**: In $Z / \sqrt{W/(n-1)}$, $W/(n-1) = s^2/\sigma^2$, so the unknown $\sigma$ cancels between numerator and denominator

$$\frac{Z}{\sqrt{W/(n-1)}} = \frac{\dfrac{\bar{X} - \mu}{\sigma/\sqrt{n}}}{\dfrac{s}{\sigma}} = \frac{\bar{X} - \mu}{s/\sqrt{n}} \sim t(n-1)$$

You can compute it from your data alone without knowing $\sigma$, and you still know its distribution. That is why we use the t distribution.

## F distribution

This is the distribution of the ratio of two independent χ² variables, each divided by its degrees of freedom.

$$F = \frac{W_1 / k_1}{W_2 / k_2} \sim F(k_1, k_2)$$

- It takes values of 0 or more and has a long tail to the right
- Dividing by the degrees of freedom puts both on a "per one" basis. $W_1/k_1$ and $W_2/k_2$ both have mean 1, so the ratio gathers around 1
- Uses: tests of the ratio of two variances, the F test in regression analysis that checks "whether none of the explanatory variables are useful", analysis of variance
- A ratio of variances cancels $\sigma$ just like t: build $W = (n-1)s^2/\sigma^2$ for two samples and take the ratio; if $\sigma_1 = \sigma_2$, then $s_1^2/s_2^2 \sim F(n_1 - 1, n_2 - 1)$
- The square of a t variable follows an F distribution: $T^2 = \dfrac{Z^2/1}{W/k}$, and the numerator $Z^2$ is $\chi^2(1)$, so $T^2 \sim F(1, k)$

## How the four distributions are related

| Distribution | How it is built | Common uses |
| --- | --- | --- |
| Normal $N(\mu,\sigma^2)$ | (the base) | Errors, distribution of a mean |
| $\chi^2(k)$ | Add $k$ squared standard normals | Variance, goodness of fit |
| $t(k)$ | Standard normal ÷ $\sqrt{\chi^2/k}$ | Means, regression coefficients |
| $F(k_1,k_2)$ | $(\chi^2/k_1) ÷ (\chi^2/k_2)$ | Ratio of variances, the regression as a whole |

## Getting values in Python

Use `ppf` (the inverse of the distribution function: the point below which a given percentage falls) and `cdf` (the distribution function) in `scipy.stats`.

```python
from scipy import stats

print(stats.norm.ppf(0.975))         # 1.959... (the two-sided 5% point)
print(stats.t.ppf(0.975, df=10))     # 2.228... (t with 10 degrees of freedom)
print(stats.chi2.ppf(0.95, df=5))    # 11.07...
print(stats.f.ppf(0.95, 2, 10))      # 4.102...
print(stats.norm.cdf(1) - stats.norm.cdf(-1))   # 0.682... (share within ±1σ)
```

## Summary

- For the normal distribution, 68% falls within ±1σ and 95% within ±1.96σ
- χ² is a sum of squared standard normals, t is a standard normal divided by a χ², and F is a ratio of two χ²
- The t distribution approaches the normal distribution when the degrees of freedom are large. When you use $s$, think in terms of the t distribution
- In $\dfrac{\bar{X} - \mu}{s/\sqrt{n}}$, the unknown $\sigma$ cancels between numerator and denominator, giving $t(n-1)$. The $-1$ is the one used up on $\bar{X}$

## Exercises

```quiz
Q: About what percent of a normal distribution lies within ±1σ of the mean?
A: 68
E: Within ±1.96σ it is 95%.

Q: Within ± how many σ of the mean does 95% of a normal distribution lie?
A: 1.96
E: This number is used for confidence intervals.

Q: As the degrees of freedom grow, the t distribution approaches which distribution?
A: normal | normal distribution | standard normal
E: When you use $s$ instead of the population SD, think in terms of t.

Q: Which distribution does a sum of squared standard normal values follow?
A: chi-square | χ² | chi-squared | chi square
E: t is a standard normal divided by a χ²; F is a ratio of two χ².

Q: For the unbiased variance $s^2$ of 10 values from a normal distribution, how many degrees of freedom does the χ² of $9s^2/\sigma^2$ have?
A: 9
E: One of the 10 was used up on $\bar{X}$, so it is $n-1 = 9$.

Q: When you build $\dfrac{\bar{X} - \mu}{s/\sqrt{n}}$ in the form $Z / \sqrt{W/(n-1)}$, what cancels between numerator and denominator?
A: σ | sigma | population SD | population standard deviation
E: The unknown $\sigma$ cancels, so you can compute it from your data alone.
```
