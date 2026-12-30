# Reproduce the finite checks

Run these commands from the repository root. The reference environment uses Python 3.12 and the pinned [NumPy and SciPy versions](requirements.txt).

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

The [script](check.py) is deterministic. Floating-point details may vary with the numerical libraries.

| Experiment | Independent comparison | Expected result |
| --- | --- | --- |
| Two-site resonant wire | Construct fermionic operators in the four-state Fock space. Propagate with the full Lindblad generator, inserting detected jumps at specified times. Compare the inclusive densities with determinants from numerical Fourier transforms of the transmission. | At times 0, π and 2π the three-event density is about 0.0141870286762. Maximum absolute difference below 10⁻⁹. |
| Nonuniform three-site wire | Use unequal contacts, detunings and four unequally spaced insertions. The Fourier kernel is complex. | Differences below 10⁻⁹ through four events. |
| Finite windows | Differentiate the tilted generator twice using one enlarged linear evolution. Compare the variance to the integral of the analytic resonant two-site kernel at five durations through 80. | Differences below 10⁻⁹. At duration 4 the variance is about 0.435959, above the slope prediction 0.25. |
| Rotating channel occupations | Integrate the two-point function in time. Independently integrate overlaps of shifted bands against squared sinc. Include a matrix example with noncommuting occupations. | Differences below 10⁻⁹. All tested choices of smoothing parameter in the lower bound pass. |
| Filled band | Evaluate the sine and cosine integral expression for the count variance and subtract the leading term including its constant. | At means 10, 100 and 1000, variances are about 0.57930, 0.81262 and 1.04592. |
| Chain realization | Construct the stable spectral factor, recover its endpoint spectral measure, orthogonalize the monomials, then compute transmission again by matrix inversion. | At 8, 10 and 12 sites the mirror symmetry error is below 10⁻⁷ and transmission error on 301 points below 10⁻⁶. |

For the resonant example the two contact rates are one and the hopping is one half. Its transmission $`1/(1+4E^4)`$ gives the kernel $`e^{-|u|/2}(\cos(u/2)+\sin(|u|/2))/4`$ by residues. For the filled band, integrating the squared sinc in the [count formula](../science/README.md) gives, with $`x=2\pi m`$,

```math
V=m\!\left(1-\frac{2\,\mathrm{Si}(x)}{\pi}\right)
+\frac{1-\cos x+\gamma+\log x-\mathrm{Ci}(x)}{\pi^2}.
```

Here $`\gamma`$ is Euler's constant. These finite diagnostics check normalization, the observed current and filter reconstruction. The [uniform variance proof](../science/variance.md), [inverse-count limit](../science/timing.md) and [resource thresholds](../science/chains.md) are analytical. Polynomial root finding and monomial orthogonalization in this script need not be well conditioned at larger sizes.


Run [the overlapping intervals remove the logarithm check](../verification/check_overlap.py) with `python3 -B verification/check_overlap.py` from the root. The example tests the formulas in [the derivation](../science/overlap.md).
