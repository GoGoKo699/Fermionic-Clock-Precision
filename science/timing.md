# From a count in a window to the time of the nth tick

[Measurement](README.md) · [Variance bound](variance.md) · [Finite chains](chains.md)

A window begins at a stationary time. A waiting-time experiment begins at a detected particle. The second experiment samples a different state. We control the difference, then invert the count without assuming independent gaps.

## Theorem

For any sequence of devices in the [model](README.md), including a changing number of channels, let $`v_n=V(n)`$ for that device. From a typical tick measure the time $`T_n`$ to the next $`n`$ ticks. As $`n\to\infty`$,

```math
\frac{JT_n-n}{\sqrt{v_n}}\ \Longrightarrow\ \mathcal N(0,1),
\qquad
\frac{J^2\mathrm{Var}(T_n)}{v_n}\longrightarrow1 .
```

In particular

```math
\inf_{\rm devices} J^2\mathrm{Var}(T_n)
\sim\frac{\log n}{\pi^2}.
```

The same limits hold if one starts at an ordinary stationary time. The variance equivalence is relative. It does not transfer the bounded additive error in the [count estimate](variance.md).

## Starting the clock

Rescale time to set $`J=1`$. The reduced Palm law places a typical detection at zero, removes that detection and retains the others. Its channel is $`a`$ with probability $`K(0)_{aa}`$. Given a mark of positive weight, the joint intensities for additional points equal their intensities together with the specified point divided by $`K(0)_{aa}`$. This follows by sampling detections in a shrinking time interval, using the definition of factorial densities and continuity. A Schur complement of the correlation determinant gives kernel

```math
K^a(u,v)=K(u-v)-
\frac{K(u)e_a e_a^* K(-v)}{K(0)_{aa}}.
```

On a bounded interval write $`A`$ for the original compressed kernel and $`A-P`$ for this one. The subtraction is positive of rank at most one, and $`0\le P\le A\le I`$ by positivity of the enlarged Gram matrix. Thus $`\mathrm{Tr}\,P\le1`$ even if the chosen mark is rare.

For a determinantal process the number of points with times in a bounded interval is distributed as a sum of independent Bernoulli variables with parameters the compressed eigenvalues. One proof expands the generating function about one using the integrated factorial densities, obtaining $`\det(I+(z-1)A)=\prod_i(1+(z-1)\lambda_i)`$. The trace bound gives absolute convergence. See [Hough et al., Theorem 7](../learning/BRIDGE.md). This applies to either kernel for fixed mark.

For $`N^a_t`$, the subsequent count up to time $`t`$, its mean is between $`t-1`$ and $`t`$. The variance differs from $`V(t)`$ by at most one. Indeed, the change in the trace of $`A-A^2`$ equals

```math
-\mathrm{Tr}\,P+\mathrm{Tr}\big[(A+(A-P))P\big],
```

whose absolute value is at most $`\mathrm{Tr}\,P`$ by the two contraction bounds. We condition on the mark throughout, so a mixture of several Palm laws need not itself be determinantal.

## Inversion on the fluctuation scale

The [uniform lower bound](variance.md) with $`R=2`$ gives $`v_n\ge\log(1+n/2)/\pi^2\to\infty`$. Also $`v_n\le n`$ and $`V`$ is 1-Lipschitz by the exact derivative formula. For fixed real $`x`$, use $`t=n+x\sqrt{v_n}`$, positive for all sufficiently large $`n`$. Then

```math
\mathbb E N^a_t=t+O(1),\qquad
\mathrm{Var}(N^a_t)=v_n+O(1+|x|\sqrt{v_n}).
```

The Bernoulli sum has a standard normal limit after centering and scaling. For instance the sum of centered third absolute moments is at most the variance, giving Berry–Esseen error of order the inverse standard deviation. The bound extends from finite partial sums by trace summability. All constants are independent of the mark and the device. Invert the event

```math
\{T_n\le t\}=\{N^a_t\ge n\}.
```

Its probability tends to the standard Gaussian distribution function at $`x`$. Averaging over marks preserves the convergence.

## Tail control for actual timing precision

A distributional limit alone could miss rare long gaps. For the event $`T_n\gt n+s`$ the count is at most $`n-1`$, at least $`s`$ below its mean. For $`T_n\lt n-s`$ it is at least $`n`$ when $`s\lt n`$, at least $`s`$ above the mean. A nonpositive lower time gives an empty event. The variance at either time is at most $`v_n+s+1`$. Bernstein's bound on independent unit-bounded summands, again by truncation, gives

```math
\Pr(|T_n-n|\gt s)\le
2\exp\!\left[-\frac{s^2}{2(v_n+1+4s/3)}\right].
```

For $`s=y\sqrt{v_n}`$ and $`v_n\ge1`$ this is bounded by $`2e^{-c\min(y^2,y)}`$ for an absolute $`c\gt0`$. The standardized first two moments converge, proving the variance statement. The unconditioned stationary version sets $`P=0`$.

Every sequence has the lower leading coefficient from the count bound. A single occupied interval attains that coefficient. Since the proof works along any sequence of near-minimizers, the infimum has the same asymptote.

## A finite check on the distinction

A single orbital filled and emptied at unit rates alternates two exponential stages. From a drain tick, $`T_n`$ has the gamma law with shape $`2n`$ and rate one, hence $`J^2\mathrm{Var}(T_n)=n/2`$ with $`J=1/2`$. From a stationary time the number of stage transitions is Poisson of mean $`t`$, and the initial stage is a fair bit. With $`Y`$ that Poisson variable and $`B`$ the independent bit, the count is $`\lfloor(Y+B)/2\rfloor`$. Its conditional mean is $`Y/2`$ and its conditional variance is one quarter for odd $`Y`$, zero otherwise. Therefore

```math
V(n)=\frac n2+\frac{1-e^{-4n}}8 .
```

The two variances differ even in this simplest device. Also the correction over $`nF`$ stays bounded here. An unconditional addition of $`\log n/\pi^2`$ to shot noise at every fixed positive $`F`$ would be false.

[Next, the cost of matching the leading law in a finite chain](chains.md)
