# 8. Pitfalls of OLS (multicollinearity and omitted variable bias)

## Thinking about OLS in the population and the sample

We assume that in the population there is a true relationship $y = \beta_0 + \beta_1 x + u$ (the **population regression**). The $\hat\beta_0, \hat\beta_1$ you calculate by OLS from your sample are estimates of it. If you take a new sample, $\hat\beta_1$ also changes, so $\hat\beta_1$ is a random variable too.

For $\hat\beta_1$ to hit the true $\beta_1$ on average (to be **unbiased**), you need the following assumptions.

| Assumption | Meaning |
| --- | --- |
| Linear | The relationship in the population has the form $\beta_0 + \beta_1 x + u$ |
| Random sampling | The sample is chosen at random from the population |
| $x$ varies | If every $x$ is the same, the slope cannot be determined |
| **$E[u \mid x] = 0$** | The error term (factors other than $x$) is unrelated to $x$. This is the most important one, and the easiest to break |

If, in addition, the variance of the error is the same whatever $x$ is (**homoskedasticity**), OLS has the smallest spread of all unbiased estimators (the Gauss–Markov theorem).

### Why it is unbiased

Since $\sum (x_i - \bar{x})\bar{y} = 0$, $S_{xy} = \sum (x_i - \bar{x})y_i$. Put in $y_i = \beta_0 + \beta_1 x_i + u_i$; with $\sum (x_i - \bar{x}) = 0$ and $\sum (x_i - \bar{x})x_i = S_{xx}$,

$$\hat\beta_1 = \frac{\sum (x_i - \bar{x})y_i}{S_{xx}} = \beta_1 + \frac{\sum (x_i - \bar{x})u_i}{S_{xx}}$$

Take the expected value with $x$ fixed: if $E[u_i \mid x] = 0$, the second term is 0 and $E[\hat\beta_1] = \beta_1$. If the error is related to $x$, the second term stays and the estimate is biased (omitted variable bias, below).

### Standard error and t value of a coefficient

$$V[\hat\beta_1] = \frac{\sigma^2}{\sum (x_i - \bar{x})^2}$$

From the formula above, the error in the estimate is $\hat\beta_1 - \beta_1 = \sum w_i u_i$ with $w_i = (x_i - \bar{x})/S_{xx}$. If the errors are independent and all have variance $\sigma^2$ (homoskedasticity), $V[\hat\beta_1] = \sum w_i^2\,\sigma^2 = \sigma^2 S_{xx}/S_{xx}^2$.

- The more $x$ varies and the more data you have, the more precisely the slope can be estimated
- Estimating $\sigma^2$ from the residuals and taking the square root gives the **standard error** $\mathrm{se}(\hat\beta_1)$
- **t value** $= \hat\beta_1 / \mathrm{se}(\hat\beta_1)$. If its absolute value is larger than roughly 2, it is hard to say "$\beta_1 = 0$ (there is no effect)" (the t distribution in Chapter 5)

If the errors are normal, the same flow as in Chapter 5 gives a t distribution. Combine $Z = \dfrac{\hat\beta_1 - \beta_1}{\sigma/\sqrt{S_{xx}}}$ with $W = \text{RSS}/\sigma^2 \sim \chi^2(n-2)$ built from the residuals (two fewer, for $\beta_0$ and $\beta_1$); $\sigma$ cancels, and $\dfrac{\hat\beta_1 - \beta_1}{\mathrm{se}(\hat\beta_1)} \sim t(n-2)$. When $n$ is large, the 97.5% point of t is close to 1.96, which is why “larger than 2” is the rule of thumb.

## Multicollinearity

In multiple regression, when explanatory variables are very highly correlated with each other, this is called **multicollinearity**.

- Examples: including both a cow's "weight" and "height", or both the "maximum" and "average" temperature
- The standard errors of the coefficients become large, and their values and signs change a lot from one dataset to another (you cannot tell which variable the effect belongs to)
- The quality of the predictions ($R^2$) does not get much worse, so it is easy to miss
- If there is an exact straight-line relationship (for example "the total" and "all of its parts", or including a dummy variable for every category), it cannot be calculated at all

| How to check | What it is |
| --- | --- |
| Correlation matrix | Look at the correlation coefficients between the explanatory variables (Chapter 2) |
| VIF | $\mathrm{VIF}_j = 1 / (1 - R_j^2)$, where $R_j^2$ is the coefficient of determination when you regress $x_j$ on the other explanatory variables. Be careful if it is over 10 |

Where VIF comes from: in multiple regression, $\hat\beta_j$ is decided only by the part of $x_j$ that the other explanatory variables cannot explain (the Frisch–Waugh–Lovell theorem). The total variation of that leftover part is $S_{jj}(1 - R_j^2)$, where $S_{jj}$ is the total variation of $x_j$, so $V[\hat\beta_j] = \dfrac{\sigma^2}{S_{jj}(1 - R_j^2)}$. That is $\dfrac{1}{1 - R_j^2}$ times the simple-regression $\sigma^2/S_{jj}$, and this factor is the VIF.

What to do: merge similar variables into one or combine them (principal components, for example), use regularization (Ridge; see the Machine Learning Textbook), or get more data.

```python
from statsmodels.stats.outliers_influence import variance_inflation_factor
# X is the matrix (DataFrame) of explanatory variables, including the intercept column
vif = [variance_inflation_factor(X.values, j) for j in range(X.shape[1])]
```

## Omitted variable bias

If you forget to include a variable that really affects $y$, the coefficients of the variables you kept are shifted. This is called **omitted variable bias** (OVB).

If the true model is $y = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + u$ but you regress $y$ on $x_1$ alone without $x_2$, the slope $\tilde\beta_1$ is shifted like this.

$$E[\tilde\beta_1] = \beta_1 + \beta_2\,\delta_1$$

$\delta_1$ is the slope when you regress $x_2$ on $x_1$ (the relationship between $x_1$ and $x_2$).

Where the bias comes from: the slope from regressing without $x_2$ is $\tilde\beta_1 = S_{1y}/S_{11}$ (where $S_{11}$ is the total variation of $x_1$, $S_{12}$ the co-variation of $x_1$ and $x_2$, and $S_{1y}$, $S_{1u}$ the co-variation of $x_1$ with $y$ and $u$). Putting in the true model gives

$$\tilde\beta_1 = \frac{\beta_1 S_{11} + \beta_2 S_{12} + S_{1u}}{S_{11}} = \beta_1 + \beta_2\,\underbrace{\frac{S_{12}}{S_{11}}}_{\delta_1} + \frac{S_{1u}}{S_{11}}$$

$S_{12}/S_{11}$ is the slope $\delta_1$ from regressing $x_2$ on $x_1$ (Chapter 7), and the last term has expected value 0, so $E[\tilde\beta_1] = \beta_1 + \beta_2\delta_1$.

| | $x_1$ and $x_2$ positively correlated | Negatively correlated |
| --- | --- | --- |
| $\beta_2 > 0$ | Shifted up (overestimated) | Shifted down (underestimated) |
| $\beta_2 < 0$ | Shifted down | Shifted up |

- Example: if you regress wages on years of education without including "ability", the effect of education comes out too large, because ability is positively related to both education and wages
- Example: if you regress a cow's milk yield on "amount of feed" without including "body size", the effect of feed comes out too large, because big cows eat more and also give more milk
- If the omitted variable is unrelated to $x_1$ ($\delta_1 = 0$) or does not affect $y$ ($\beta_2 = 0$), there is no shift
- When a variable is omitted, the assumption $E[u \mid x] = 0$ is broken (the omitted variable goes into the error term and is related to $x$)

What to do: include that variable, include a close substitute (a proxy variable), remove differences between individuals using data that measures the same individuals many times (panel data), or use instrumental variables.

## Summary

- OLS on a sample estimates the population regression. It is unbiased if $E[u\mid x]=0$ holds
- t value $= \hat\beta/\mathrm{se}$. How much $x$ varies and how much data you have decide how precise the estimate is
- Multicollinearity: when explanatory variables are highly correlated, the coefficients are unstable. Check with a correlation matrix and VIF
- Omitted variable bias: if you leave out a variable that matters, the shift is $\beta_2\delta_1$. You can judge its direction from the table

## Exercises

```quiz
Q: If $\hat\beta = 1.2$ and its standard error is 0.4, what is the t value?
A: 3
E: t $= \hat\beta/\mathrm{se} = 1.2/0.4 = 3$.

Q: What is it called when explanatory variables are highly correlated and coefficients become unstable?
A: multicollinearity
E: Check with the correlation matrix and VIF.

Q: What three letters name the measure used to check multicollinearity?
A: VIF | variance inflation factor
E: The bigger it is, the more that variable resembles the others.

Q: What is the bias called when you leave out a variable that matters?
A: omitted variable bias | omitted-variable bias | omitted variable
E: The bias is $\beta_2\delta_1$.

Q: The left-out variable's coefficient $\beta_2$ is positive and $\delta_1$ is negative. Is the bias positive or negative?
A: negative | minus | -
E: $\beta_2\delta_1$ is positive × negative = negative.

Q: In simple regression with 20 data points, how many degrees of freedom does the t distribution of the t value have?
A: 18
E: Two values (intercept and slope) were estimated, so $n - 2 = 18$.
```
