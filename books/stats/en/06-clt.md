# 6. Sample mean, the law of large numbers and the central limit theorem

## Population and sample

The whole group you want to know about is called the **population**, and the part you actually take out and examine is called the **sample**. We usually do not know the population mean $\mu$ or variance $\sigma^2$, so we estimate them from the sample.

| | Population | Sample |
| --- | --- | --- |
| Example | Milk yield of every dairy cow in Japan | Milk yield of the 100 cows you checked |
| Mean | Population mean $\mu$ (what you want to know) | Sample mean $\bar{X}$ (you can calculate it) |
| Variance | Population variance $\sigma^2$ | Unbiased variance $s^2$ |

## Properties of the sample mean

The sample mean $\bar{X} = \frac{1}{n}\sum X_i$ of $X_1, \dots, X_n$ drawn independently from the population is also a random variable whose value changes each time you draw. From the rules in Chapter 4 (sums split up, multiplying by $\frac{1}{n}$ has a squared effect on the variance, and variances add for independent variables), we know the following.

$$E[\bar{X}] = \frac{1}{n}\sum E[X_i] = \frac{n\mu}{n} = \mu \qquad V[\bar{X}] = \frac{1}{n^2}\sum V[X_i] = \frac{n\sigma^2}{n^2} = \frac{\sigma^2}{n}$$

- Its expected value equals the population mean (it is **unbiased**). On average, it is right
- Its variance gets smaller in inverse proportion to $n$. If you have four times as much data, the spread (standard deviation) is halved
- The standard deviation of the sample mean, $\sigma/\sqrt{n}$, is called the **standard error**

### Why the unbiased variance divides by n − 1

Use the split from Chapter 1 with $a = \mu$: $\sum (X_i - \mu)^2 = \sum (X_i - \bar{X})^2 + n(\bar{X} - \mu)^2$. Take the expected value of both sides.

$$\underbrace{E\Big[\sum (X_i - \mu)^2\Big]}_{n\sigma^2} = E\Big[\sum (X_i - \bar{X})^2\Big] + \underbrace{n\,E\big[(\bar{X} - \mu)^2\big]}_{n \cdot \sigma^2/n \,=\, \sigma^2}$$

So $E\big[\sum (X_i - \bar{X})^2\big] = (n-1)\sigma^2$. Dividing by $n-1$ hits $\sigma^2$ exactly on average (unbiased).

## Law of large numbers

As the sample size $n$ grows, the sample mean gets as close as you like to the population mean.

$$\bar{X} \to \mu \quad (n \to \infty)$$

If you roll a die many times and take the average, it gets closer and closer to 3.5. It is a guarantee that if you examine enough, the mean will be right.

### Why it gets closer (Chebyshev's inequality)

Bound the probability of being $\varepsilon$ or more away from $\mu$ using the variance. Inside the variance $E[(X - \mu)^2]$, every outcome with $|X - \mu| \ge \varepsilon$ adds at least $\varepsilon^2$, so

$$\sigma^2 \ge \varepsilon^2\, P(|X - \mu| \ge \varepsilon) \quad\Longrightarrow\quad P(|X - \mu| \ge \varepsilon) \le \frac{\sigma^2}{\varepsilon^2}$$

Apply this to $\bar{X}$ (variance $\sigma^2/n$): $P(|\bar{X} - \mu| \ge \varepsilon) \le \dfrac{\sigma^2}{n\varepsilon^2}$. However small $\varepsilon$ is, this goes to 0 as $n$ grows.

## Central limit theorem

Whatever the shape of the original distribution (as long as its variance is finite), the distribution of the sample mean approaches a normal distribution when $n$ is large.

$$\frac{\bar{X} - \mu}{\sigma / \sqrt{n}} \;\to\; N(0, 1) \quad (n \to \infty)$$

![Even for a distribution with a long tail to the right, the distribution of the mean approaches a normal distribution as you average more values](images/en/clt.svg)

- Even if the original distribution is skewed, with $n$ of about 30 you can often treat the mean as almost normally distributed
- That is why you can make inferences about a mean using the normal distribution (Chapter 5)

### Why it becomes normal

Use a "fingerprint" of the distribution. $M_X(t) = E[e^{tX}]$ (the **moment generating function**) has the property that the same fingerprint means the same distribution. The fingerprint of an independent sum is a product ($E[e^{t(X+Y)}] = E[e^{tX}]\,E[e^{tY}]$, Chapter 4).

1. **Fingerprint of the standard normal**: Complete the square in the exponent, $tz - \frac{z^2}{2} = \frac{t^2}{2} - \frac{(z - t)^2}{2}$. What is left is the area of the density shifted by $t$ (= 1), so

$$E[e^{tZ}] = \int e^{tz}\phi(z)\,dz = e^{t^2/2}\int \phi(z - t)\,dz = e^{t^2/2}$$

2. **Fingerprint of the sample mean**: Put $Y_i = (X_i - \mu)/\sigma$ (mean 0, variance 1). Then $\dfrac{\bar{X} - \mu}{\sigma/\sqrt{n}} = \dfrac{1}{\sqrt{n}}\sum Y_i$. It is an independent sum, so its fingerprint is $M_Y(t/\sqrt{n})^n$
3. **When $n$ is large**: Take the expected value of $e^s = 1 + s + \frac{s^2}{2} + \frac{s^3}{6} + \cdots$; with $E[Y] = 0$ and $E[Y^2] = 1$,

$$M_Y\!\left(\tfrac{t}{\sqrt{n}}\right) = 1 + \frac{t^2}{2n} + \frac{t^3 E[Y^3]}{6\,n\sqrt{n}} + \cdots$$

4. Raise it to the power $n$: $\left(1 + \frac{t^2}{2n}\right)^n \to e^{t^2/2}$. The terms divided by $n\sqrt{n}$ or more (such as the skew of the original distribution, $E[Y^3]$) vanish, leaving only "mean 0, variance 1". The fingerprint becomes that of the standard normal

The shape of the original distribution drops out, and only the mean and variance remain. That is why "any distribution approaches the normal" (some distributions have no fingerprint, so a rigorous proof uses $e^{itX}$, but the flow is the same).

## Confidence interval for a mean

From the central limit theorem, the sample mean falls within $\mu \pm 1.96\,\sigma/\sqrt{n}$ with 95% probability. Turning this around gives the **95% confidence interval** for the population mean.

$$\bar{x} \pm 1.96 \times \frac{\sigma}{\sqrt{n}}$$

Turning it around is just rearranging the inequality. Multiply $-1.96 \le \dfrac{\bar{X} - \mu}{\sigma/\sqrt{n}} \le 1.96$ by $\sigma/\sqrt{n}$ and solve for $\mu$: $\bar{X} - 1.96\,\sigma/\sqrt{n} \le \mu \le \bar{X} + 1.96\,\sigma/\sqrt{n}$.

When you do not know $\sigma$, use the sample's $s$, and use the t distribution value $t_{0.975}(n-1)$ instead of 1.96 (Chapter 5).

```python
import numpy as np
from scipy import stats

rng = np.random.default_rng(0)
x = rng.exponential(scale=2.0, size=50)        # a distribution with a long right tail (population mean is 2)
mean, s, n = x.mean(), x.std(ddof=1), len(x)
t = stats.t.ppf(0.975, df=n - 1)
print(f"mean {mean:.2f}, 95% confidence interval {mean - t*s/np.sqrt(n):.2f} to {mean + t*s/np.sqrt(n):.2f}")
```

## Summary

- The sample mean is an unbiased estimate of the population mean. Its spread (standard error) is $\sigma/\sqrt{n}$
- Law of large numbers: if you examine enough, the sample mean approaches the population mean
- Central limit theorem: whatever the original distribution, the sample mean is almost normally distributed
- The 95% confidence interval is $\bar{x} \pm 1.96\,\sigma/\sqrt{n}$ (if you do not know $\sigma$, use $s$ and the t distribution)

## Exercises

```quiz
Q: With population SD $\sigma=10$ and $n=25$, what is the standard error of the sample mean?
A: 2
E: $\sigma/\sqrt{n} = 10/5 = 2$.

Q: If you make $n$ four times bigger, by what factor does the standard error change?
A: 0.5 | 1/2 | half
E: It is divided by $\sqrt{4} = 2$, so it halves.

Q: What is the law that says the sample mean gets close to the population mean with enough data?
A: law of large numbers | LLN
E: The spread of the sample mean shrinks as $n$ grows.

Q: What theorem says the sample mean is nearly normal whatever the original distribution?
A: central limit theorem | CLT
E: This is why we can build confidence intervals with the normal distribution.

Q: With $\bar{x}=50$, $\sigma=10$ and $n=100$, what is the lower end of the 95% confidence interval?
A: 48.04
E: $50 - 1.96 \times 10/\sqrt{100} = 50 - 1.96 = 48.04$.

Q: With $\sigma^2 = 4$ and $n = 100$, what is the most $P(|\bar{X} - \mu| \ge 1)$ can be, by Chebyshev's inequality?
A: 0.04
E: $\sigma^2 / (n\varepsilon^2) = 4 / (100 \times 1^2) = 0.04$. That it goes to 0 as $n$ grows is the law of large numbers.
```
