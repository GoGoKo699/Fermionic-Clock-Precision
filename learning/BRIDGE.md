# Why exclusion regularizes a clock

[Overview](../README.md) · [30 milestones](MILESTONES.md) · [Measurement](../science/README.md)

Two nearby detector bins each fire about half the time. Can we predict how often they both fire? The expected number across the two bins is one whatever their correlation. The fluctuation of that number depends crucially on the joint law.

## A worked two-bin example

Give each bin room for one count. Use the positive contraction

```math
A=\begin{pmatrix}1/2&c\\ \bar c&1/2\end{pmatrix},
\qquad |c|\le1/2.
```

In a determinantal process, occupation of both bins has probability $`\det A=1/4-|c|^2`$. The same probability holds for two empty bins by inclusion and exclusion. Thus the total has mean one and variance $`1/2-2|c|^2`$. If $`|c|=1/2`$, exactly one bin fires. Either bin alone still looks like a fair coin.

The eigenvalues are $`1/2\pm|c|`$. Toss two **independent** coins with those success probabilities and add the results. The probability of two successes is again the determinant, and the same mean fixes the other probabilities. This reproduces the total. Equating those coins with the individual detector outcomes would erase their anticorrelation.

## A short reading from one survey

Use J. Ben Hough, Manjunath Krishnapur, Yuval Peres and Bálint Virág, [*Determinantal Processes and Independence*](https://arxiv.org/pdf/math/0503110), Probability Surveys 3 (2006), 206–229, arXiv:math/0503110v2.

- Section 1, Definition 1 and Remark 2 explain joint intensities. Our space is time times the finite set of detector channels, with ordinary length times counting measure. A density specifies events at distinct points while allowing others between them.
- Definition 3 and the discussion following Remark 4 replace the two-bin determinant by a kernel on that space. The [measurement page](../science/README.md#measurement-and-scale) explains how the occupation bound and finite flux give a positive contraction with finite trace on each bounded window. An actual time bin can contain several particles. The example used two discrete modes.
- Theorem 7 and its proof in Section 2 turn the eigenvalues of the restriction to a window into Bernoulli parameters. That window's total has variance equal to the sum of $`\lambda(1-\lambda)`$ over these parameters. Changing the window changes the restriction. Independence between successive gaps does not follow.

## What remains to be explained?

A perfectly filled frequency interval has occupations zero or one. Restrict the measurement to a finite time interval and the restricted eigenvalues can lie between them. For unit rate the time kernel of a centered filled band is $`\sin(\pi u)/(\pi u)`$. The part of the [variance formula](../science/README.md#two-exact-expressions-for-the-variance) from lags between one and $`m`$ includes

```math
\frac{2}{\pi^2}\int_1^m\frac{\sin^2(\pi u)}{u}\,du.
```

Each doubling of the lag range adds approximately the same amount. Averaging the oscillations gives logarithmic growth. This familiar example supplies a target. To rule out designs that beat it, the [lower bound](../science/variance.md) controls every occupation profile, including fragmented ones, without assuming that this particular kernel persists.

Next we sample a typical tick. A [rank-one subtraction](../science/timing.md#starting-the-clock) changes the count law, but its effect on the mean and variance stays bounded. The survey's independent variables now control the probability that a window contains too few ticks. This leads to a result about elapsed time. Finally the [chain calculation](../science/chains.md) identifies the kernel of the actual detector and uses separately attributed [filter theory](../science/filters.md) to turn the precision target into a device size.
