# Why the boundary cost cannot disappear

[Model and notation](README.md) · [Passage to time](timing.md) · [Chain applications](chains.md)

If the spectrum is a single perfectly filled band, detections follow a sine kernel and have logarithmic number variance. Finely dividing this band changes the correlations without changing the zero-frequency noise. We need a lower bound uniform over band shapes, fractional occupations and rotations between channels.

## A uniform finite-window theorem

At fixed mean count $`m\gt0`$ and Fano factor $`0\le F\lt1`$, take the infimum over the stationary outputs of the [model](README.md). Then

```math
\inf V(m)=mF+\frac1{\pi^2}
\log\!\left(1+\frac{m}{1+mF}\right)+O(1).
```

The absolute error is bounded independently of both variables and the number of channels. We prove the explicit lower bound, for every $`R\ge2`$,

```math
V(m)\ge (1-1/R)mF+\frac1{\pi^2}\log(1+m/R).
```

With $`R=2+mF`$ the loss against the displayed envelope is at most $`1+(\log 2)/\pi^2`$. A single smoothed interval supplies the upper bound. We leave the exact finite-window optimum open.

## Scalar proof

First suppose $`0\le f\le1`$ is scalar. Recall $`D(h)=\int f(x)[1-f(x+h)]\,dx`$ and $`V=\int wD`$. The function $`D`$ is even, $`D(h)\ge D(0)`$ by Cauchy–Schwarz, and

```math
D(h)\le D(h+y)+D(y).
```

For the last inequality use $`a(1-c)\le a(1-b)+b(1-c)`$ on the unit cube with $`a=f(x), b=f(x+h+y), c=f(x+h)`$. The inequality is affine in $`b`$ and holds at both endpoints.

### Averaging the oscillations

The zeros of $`w`$ prevent replacing the numerator of the squared sinc by its average pointwise. Retain a smaller part

```math
w_R(h)=\frac{\sin^2(\pi h)}{\pi^2(|h|+R-1/2)^2},
\qquad b_R=\int w_R\le\frac{2}{\pi^2(R-1/2)} .
```

For each $`|y|\le1/2`$ write $`\int w_R D`$ by shifting both arguments by $`y`$. Use $`D(h+y)\ge D(h)-D(y)`$ and integrate over this unit interval. The shifted denominator is at most $`\pi^2(|h|+R)^2`$ and the sine squared integrates to $`1/2`$. Thus, with $`Q(h)=1/[2\pi^2(|h|+R)^2]`$,

```math
\int w_R D\ge \int QD-b_R\int_{-1/2}^{1/2}D(y)\,dy.
```

The rest of the kernel covers the last term. Indeed $`w-w_R`$ is nonnegative and on that same unit interval is at least

```math
\frac4{\pi^2}-\frac1{\pi^2(R-1/2)^2}\ge b_R .
```

After subtracting this uniform weight the remaining mass is $`1-2b_R\ge1-1/R`$. It multiplies at least $`D(0)=mF`$. Consequently

```math
V\ge (1-1/R)mF+\int QD .
```

### What the occupation cap costs

The term subtracted from $`m\int Q`$ in $`\int QD`$ is

```math
\iint Q(x-y)f(x)f(y)\,dx\,dy .
```

Write $`x(u)`$ for the generalized inverse of $`x\mapsto\int_{-\infty}^x f`$ on $`0\lt u\lt m`$. It transports ordinary length measure to $`f(x)\,dx`$. Since the cumulative function is 1-Lipschitz and continuous, $`x(v)-x(u)\ge v-u`$ for $`v\gt u`$. Thus the double integral is at most $`\int_0^m\int_0^m Q(v-u)\,du\,dv`$, since $`Q`$ decreases with distance. This comparison is only for the decreasing auxiliary kernel. The length-$`m`$ interval has $`D(h)=\min(m,|h|)`$, giving

```math
\int QD\ge \frac1{\pi^2}\int_0^\infty
\frac{\min(m,h)}{(h+R)^2}\,dh
=\frac{\log(1+m/R)}{\pi^2}.
```

This proves the lower bound for a single channel.

## Matrices and arbitrary rotations

Sort the eigenvalues $`f_i(x)`$ of the symbol in decreasing order at each energy. For any two energies, the trace of the product is bounded above by the sum of products of equally ranked eigenvalues. Indeed the squared changes of basis form a doubly stochastic matrix, and aligned order maximizes the sum by rearrangement. At coincident energies the bound is exact. Therefore $`D(h)\ge\sum_i D_i(h)`$, with equality at zero. The scalar proof yields the same shot contribution for the sum, including when some channel masses vanish. The logarithms add to at least $`\log(1+m/R)`$ since $`\prod_i(1+m_i/R)\ge1+\sum_i m_i/R`$, where $`m_i=\int f_i`$. This proves the lower bound for the full class.

## Attaining the envelope

Take a scalar interval indicator of length $`m`$ and convolve with a uniform probability density of width $`a`$, interpreting zero width as no smoothing. The result has mass $`m`$ and height at most one. Integrating the squared trapezoid gives

```math
F=\begin{cases}
a/(3m), & 0\le a\le m,\\
1-m/a+m^2/(3a^2), & a\ge m .
\end{cases}
```

Indeed the plateau has length $`|m-a|`$, and each triangular side contributes one third its base times the squared height. These choices cover the entire range of $`F`$. The exact correction in [the model](README.md) becomes

```math
2\int_0^\infty\min(1,u)
\left[\frac{\sin(\pi m u)}{\pi u}\right]^2
\mathrm{sinc}^2(au)\,du.
```

Let $`L=\min(1,1/a)`$ with $`L=1`$ for zero width. Below $`L`$ bound the last factor by one. The resulting integral is $`\pi^{-2}\log(1+mL)+O(1)`$. To see this, put $`v=mu`$, use $`2\sin^2(\pi v)=1-\cos(2\pi v)`$, bound the integral up to one by a constant, and integrate the cosine divided by $`v`$ by parts above one. Above $`u=1`$ the tail is bounded by $`2/\pi^2`$. If $`a\gt1`$, the portion between $`1/a`$ and one is bounded by a constant times $`a^{-2}\int_{1/a}^1 u^{-3}\,du`$.

For $`a\le m`$, $`1/L=\max(1,a)`$ and $`1+mF=1+a/3`$ agree to a bounded factor. For $`a\ge m`$ both logarithms are bounded. This proves the upper estimate. In particular one filled interval has $`F=0`$ and $`V=\pi^{-2}\log(1+m)+O(1)`$.

## The danger of inferring finite-time precision from a slope

At the same $`m,F`$ use $`k`$ disjoint intervals of equal mass, height $`1-F`$, separated by gaps at least $`d`$. In $`m-V`$, the integral of the two occupations against $`w`$, equal-band pairs contribute at most $`m^2/k`$ since $`w\le1`$. All other pairs contribute at most $`m^2/(\pi^2 d^2)`$. Letting both $`k,d`$ grow recovers variance arbitrarily close to $`m`$, even when $`F=0`$. This construction allows arbitrary spectral extent. It explains why [chain attainment](chains.md) needs control of the entire transmission profile.

[Next, the time of a typical tick](timing.md)
