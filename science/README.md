# The recorded current of a fermionic clock

[Overview](../README.md) · [Variance bound](variance.md) · [Tick times](timing.md) · [Chains](chains.md) · [Attribution](../references/RELATED_WORK.md)

Imagine a counter at the end of a wire. Each detected electron advances the clock by one tick. Pauli exclusion can regularize the record even if individual gaps fluctuate. Can spectral design make the error in the millionth tick arbitrarily small in units of the mean spacing?

## Measurement and scale

We count every particle in a stationary, number-conserving Gaussian fermion field in continuous time. Use finitely many output channels per device. Write $`G(E)`$ for the measurable matrix of occupations at energy $`E`$, with $`0\le G(E)\le I`$ and $`\hbar=1`$. Define the correlation kernel and the total recorded rate by

```math
K(u)=\int_{\mathbb R}e^{-iEu}G(E)\frac{dE}{2\pi},
\qquad J=\mathrm{tr}\,K(0)\in(0,\infty).
```

Here $`\mathrm{tr}`$ sums channel indices. Equivalently the tick process is specified by the following density for distinct detections at times $`u_i`$ with channel marks $`a_i`$,

```math
\rho_k((u_i,a_i)_{i=1}^k)
=\det\big[K(u_i-u_j)_{a_i a_j}\big]_{i,j=1}^k.
```

These are factorial densities. Additional detections between the specified ones are allowed. The determinant follows from fermionic Wick factorization of the normally ordered intensities. Conversely the positive contraction in frequency defines such a process. Indeed on a bounded interval the correlation operator factors as the square of a Hilbert–Schmidt map in the sense $`D^* D`$, where $`D`$ takes the Fourier transform of the zero extension and multiplies by $`\sqrt G`$. Its squared Hilbert–Schmidt norm is interval length times $`J`$. This gives the locally trace-class positive contraction required by the [determinantal process criterion](../references/RELATED_WORK.md). Marks can be discarded when counting. A detector that measures a signed flow in both directions is a different observable.

Write $`N_t`$ for the total in an interval of length $`t`$ at a stationary origin, $`m=Jt`$ for its mean, and $`V(m)=\mathrm{Var}(N_{m/J})`$. For elapsed time we start at a typical detection, exclude it, and wait for the next $`n`$ detections. This takes time $`T_n`$. A typical detection samples the stationary stream proportionally to its event rate, the Palm convention. Its channel is random. The dimensionless time is $`JT_n`$.

## Two exact expressions for the variance

At two distinct times the sum of the joint densities is $`J^2-\|K(u)\|_{\rm HS}^2`$ at separation $`u`$, where $`\|K\|_{\rm HS}^2=\mathrm{tr}(K^*K)`$. Using $`N^2=N(N-1)+N`$ gives

```math
V(Jt)=Jt-\int_{-t}^t(t-|u|)\|K(u)\|_{\rm HS}^2\,du.
```

Define the zero-frequency Fano factor

```math
F=\frac1J\int_{\mathbb R}\mathrm{tr}\,[G(E)-G(E)^2]\frac{dE}{2\pi}.
```

Thus $`0\le F\lt1`$. Differentiate the count formula and use Plancherel to obtain

```math
V'(m)=1-\frac1J\int_{-m/J}^{m/J}\|K(u)\|_{\rm HS}^2\,du
\in [F,1].
```

The derivative tends to $`F`$ at fixed device, hence $`V(m)/m\to F`$. The finite-window remainder can be very large. Define $`f(x)=G(2\pi x/t)`$, so $`\int\mathrm{tr}\,f=m`$, and use $`\widehat f(u)=\int e^{-2\pi iux}f(x)\,dx`$. Rescaling gives the exact positive correction

```math
V(m)-mF=\int_{\mathbb R}\min(1,|u|)\|\widehat f(u)\|_{\rm HS}^2\,du.
```

In frequency coordinates the same formula is

```math
\begin{aligned}
V(m)&=\int_{\mathbb R} w(h) D(h)\,dh,\\
D(h)&=m-\int_{\mathbb R}\mathrm{tr}\,[f(x)f(x+h)]\,dx,\\
w(h)&=\mathrm{sinc}^2(h),\quad
\mathrm{sinc}(h)=\frac{\sin(\pi h)}{\pi h}.
\end{aligned}
```

Set $`\mathrm{sinc}(0)=1`$. Indeed $`w`$ is the Fourier transform of $`(1-|u|)_+`$ and integrates to one. The trace-integrable bounded symbol justifies the autocorrelation integral. In particular $`D(0)=mF`$.

## What can be optimized?

- [The variance envelope](variance.md) minimizes over the field class at fixed $`m,F`$ up to a bounded additive error. Different devices with identical $`F`$ can give almost the full Poisson variance or only logarithmic fluctuations.
- [The time theorem](timing.md) transfers the bound to actual arrival times with a relative error tending to zero. The infimum of $`J^2\mathrm{Var}(T_n)`$ is asymptotic to $`\log n/\pi^2`$.
- [The chain theorem](chains.md) determines exactly how the orbital and contact budgets must grow for serial devices to attain the leading coefficient.

All logarithms are natural. Stationarity is imposed at every device size before increasing the observation horizon. The optimization allows a different device at each horizon. Preparation transients, interactions, paired Gaussian fields with anomalous correlations, loss of stationarity and nonlinear timing estimators lie outside the theorem.


**[Overlapping intervals remove the logarithm](../science/overlap.md)** — For a stationary start, averaging n overlapping n-tick durations has optimal variance of constant order in squared mean spacings. A single n-tick reading costs order log n.
