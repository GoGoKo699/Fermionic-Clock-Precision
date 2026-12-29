# Which conclusions require a new argument?

[Results](../README.md) · [Scientific account](../science/README.md) · [Bibliography](references.bib)

## Correlated ticks and electron arrivals

[Meier, Minoguchi, Blasi, Haack and Huber](https://arxiv.org/html/2601.10785v1) introduced the correlated-clock mechanism studied here. Their Sections II–V treat the open chain, relate count and waiting fluctuations, find a numerical long-time Fano exponent near 1.86, and analyze the logarithmic regime. Appendix H, Eq. (234) gives the unit-density sine-process coefficient $`1/\pi^2`$. The ideal logarithm, its physical mechanism and that example are prior results. Equation numbers here refer to [arXiv v1](https://arxiv.org/abs/2601.10785v1), also see the [journal record](https://doi.org/10.1103/ftym-1117).

A distinction matters for the coefficient. The bulk-current calculation in their Appendix G, Eq. (202) gives $`1/(2\pi^2)`$ in a different limit. Figure 3 compares the finite-time bulk and boundary fluctuations directly. Our [jump calculation](../science/chains.md) uses the detected boundary process throughout. Our [inverse-count argument](../science/timing.md) proves the large-tick-number variance equivalence for that process and changing devices, with control of rare gaps.

[Albert et al.](https://doi.org/10.1103/PhysRevLett.108.186806) give determinant formulas for electron waiting times and discuss nonrenewal behavior. [Carr, Schmitteckert and Saleur](https://arxiv.org/pdf/1405.3070), Sec. II.B, discuss logarithmic corrections in counting statistics at zero temperature. The [variance envelope](../science/variance.md) takes an infimum over spectra at each finite observation horizon. A fixed-symbol asymptotic expansion does not control this infimum.

## From zero-frequency noise to a finite horizon

[Quantum Transport Precision](https://github.com/GoGoKo699/Quantum-Transport-Precision/tree/df613145abba4986acd6a3e6e8ac7dcedd06a7d7) establishes inverse-square Fano scaling, the contact-rate inequality, physical polynomial realization and shifted-root Chebyshev construction. The [filter page](../science/filters.md) states the dependencies and recovers them in the present notation. This includes the full-line transmission estimate obtained in its analysis of the current frontier. The underlying scattering identities, passive synthesis, logarithmic matching integrals and Markov polynomial inequality are established tools. See that project's [earlier literature](https://github.com/GoGoKo699/Quantum-Transport-Precision/blob/df613145abba4986acd6a3e6e8ac7dcedd06a7d7/references/RELATED_WORK.md).

The zero-frequency results take long time at fixed size. A small slope alone permits an almost Poisson variance in a chosen finite window, as the [many-band example](../science/variance.md#the-danger-of-inferring-finite-time-precision-from-a-slope) shows. The new lower bound retains the shot contribution and the logarithmic cost together. This excludes saturation of the optimal coefficient at the borderline orbital scale. The upper bound controls the entire transmission profile against a filled interval and transfers that estimate to the timing law.

## Mathematical inputs and limits

[Hough et al.](https://arxiv.org/pdf/math/0503110) survey determinantal processes. Definitions 1 and 3 and Theorem 7 supply the correlation and counting framework. The positive-contraction criterion is discussed after Definition 3. [Barthel and Zhang](https://arxiv.org/pdf/2112.08344), Secs. III and V.1, give the covariance and Gaussian evolution framework for quadratic Hamiltonians and linear Lindblad operators. These ingredients explain the determinant and Bernoulli representations. We derive the selected-jump recursion and uniform timing conversion explicitly.

[Farkas and Zimborás](https://arxiv.org/pdf/0706.1805), Theorem 1, use subadditivity of translated-set differences to obtain a logarithmic entropy lower bound for nontrivial fixed pure lattice symbols in one dimension, with a symbol-dependent constant. Our scalar inequality is related to that observation. Here fractional occupations produce a nonzero term even at zero shift. We preserve that term while averaging the oscillating kernel and bound the remaining integral uniformly. Sorting matrix eigenvalues extends the argument to rotated channels.

[Oganesyan](https://arxiv.org/pdf/2406.14921), Theorem 1 and Sec. 5, studies exact quadratic spectral concentration for characteristic functions under restrictions on the time-band product or the geometry of the set. We use an interval comparison only for a decreasing auxiliary kernel. We prove a bounded-error envelope and a sharp leading time law, leaving exact finite-window minimization unresolved.
