# Overlapping intervals remove the logarithm

For a stationary start, averaging n overlapping n-tick durations has optimal variance of constant order in squared mean spacings. A single n-tick reading costs order log n.

Set J = 1 in the [stationary field](README.md). Begin at an ordinary time zero. Let Tᵢ be the ith subsequent detection. Time stamps are available through T₂ₙ. Measure

    A = (1/n) Σᵢ₌₁ⁿ (Tₙ₊ᵢ − Tᵢ).

This prices a specified statistic with twice the record length. A variance lower bound for arbitrary functions of the record would be false. We do not transfer this constant-scale result to a start conditioned on detection.

## From arrival times to a tent

Write N(t) for the count up to t. For k = n or 2n,

    Σᵢ₌₁ᵏ Tᵢ = ∫₀^∞ (k−N(t))₊ dt
              = k²/2 − ∫₀ᵏ (N(t)−t) dt + Eₖ.

By monotonicity, 0 ≤ Eₖ ≤ |N(k)−k| |Tₖ−k|. Each factor has fourth norm O(√V(k)) uniformly for large k. For counts use the Bernoulli representation and for times integrate the [Bernstein tail](timing.md) against the cubic weight. Thus the L² norm of Eₖ is O(V(k)). Subtract twice the first sum from the second, divide by n and integrate by parts. A−n is minus the centered point statistic of the triangle rising from zero at 0 to one at n and returning to zero at 2n, plus L² error O(V(2n)/n). Here V is nondecreasing by the kernel representation.

## Uniform comparison

Use the spectral coordinates of a length-n window and the corresponding D from the [variance proof](variance.md). The triangle is the convolution of two length-n indicators divided by n. Its variance is

    W = ∫ sinc(h)⁴ D(h) dh,     sinc(h) = sin(πh)/(πh).

Indeed the determinantal covariance is the intensity delta minus the trace of the kernel product. Fourier transformation replaces the rectangle's squared transform by the triangle's squared transform, giving this formula. On |h| ≤ 1/2 the weight is bounded below. Align eigenvalues and apply the same scalar inverse-density rearrangement with kernel the indicator of this interval. A scalar band of mass m contributes at least a constant times min(m,1) since its deficit is min(m,|h|). The masses sum to n. Hence W ≥ c > 0.

For a matrix occupation F in these coordinates,

    D(h) = D(0) + ½ ∫ tr[(F(x+h)−F(x))²] dx.

For |h| ≤ 1/2 split a translation as y and h−y and average over their overlap with [−1/2,1/2], of length at least 1/2. The squared triangle inequality gives D(h) ≤ C W. Splitting longer translations into equal small steps gives D(h) ≤ C(1+h²) W globally. Also D ≤ n. For a rectangle of length 2n in the same coordinates the weight is 4 sinc(2h)² ≤ C/(1+h²). Splitting at √(n/W) yields V(2n) ≤ C √(nW), using W ≤ n. The inversion error is therefore O(√(W/n)). The reverse triangle inequality for standard deviations proves Var A = W(1+O(1/√n)).

For the filled interval D(h) = min(n,|h|). By monotone convergence W tends to 2 log(2)/π². Indeed twice integrating sin⁴(x)/x³ by parts reduces its integral over the positive axis to the integral of (cos 2x − cos 4x)/x, equal to log 2 by exponential damping. This supplies an upper constant, without asserting its optimality.

[Overview](../README.md) · [Study route](../learning/MILESTONES.md) · [Finite check](../verification/check_overlap.py)

Run `python3 -B verification/check_overlap.py` from the root.
