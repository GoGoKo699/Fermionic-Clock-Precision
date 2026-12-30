# Fermionic clock precision

How accurately can an electron counter announce its millionth tick? Pauli exclusion suppresses bunched arrivals. Correlations between successive gaps can also keep errors from accumulating independently. Even with a different spectral design for every target tick, a logarithmic timing variance remains.

Start at a typical detection, count every subsequent particle and let $`T_n`$ be the time to the next $`n`$ ticks. In units of the mean spacing $`1/J`$, the [optimal timing law](science/timing.md) is

```math
\inf J^2\mathrm{Var}(T_n)\sim\frac{\log n}{\pi^2}.
```

The infimum covers stationary, number-conserving Gaussian fermion streams of finite positive rate with finitely many observed channels per device. All logarithms are natural. A single filled band gives the familiar sine process. [Meier et al.](https://arxiv.org/abs/2601.10785v1) already identified its logarithmic fluctuations in the clock problem. Here we prove a matching **uniform lower bound**, transfer it from counts to arrival times and determine the resources needed to reach it in a wire.


**[Overlapping intervals remove the logarithm](science/overlap.md)** — For a stationary start, averaging n overlapping n-tick durations has optimal variance of constant order in squared mean spacings. A single n-tick reading costs order log n.

## Why long-time noise is insufficient

In a stationary window with mean count $`m`$, call the number variance $`V(m)`$. Its long-run slope is the Fano factor $`F`$. The [finite-window theorem](science/variance.md) at fixed $`m,F`$ gives

```math
\inf V(m)=mF+\frac1{\pi^2}
\log\!\left(1+\frac{m}{1+mF}\right)+O(1).
```

The error is bounded uniformly. Even at zero slope, widely separated narrow bands can give variance arbitrarily close to $`m`$. Reaching the lower envelope requires controlling the shape of the spectrum. For arrival times the comparison with counts is asymptotic in relative error.

## A clock built from a chain

For a nearest-neighbor wire of $`N`$ orbitals with a full source and empty drain, the [chain theorem](science/chains.md) gives necessary and sufficient conditions for the leading timing law. If each contact rate is capped at $`BJ`$, they are

```math
\frac{N}{\sqrt{n/\log n}}\to\infty,\qquad
B-\log n+\log\log n\to+\infty .
```

With free contact rates only the first condition remains. This concerns stationary drain jumps with designed hoppings, ideal detection and no interactions. It imposes no bound on the cost of fabrication, preparation or Hamiltonian strength.

## Reading routes

- Start with the [two-bin example and educational bridge](learning/BRIDGE.md) and follow [30 milestones](learning/MILESTONES.md).
- For the proofs, begin with the [measurement and variance formulas](science/README.md), then follow the count, timing and chain theorems above. The [filter derivations](science/filters.md) recover earlier serial transport bounds and the realization used for sufficiency.
- See [prior results and distinctions](references/RELATED_WORK.md), the [bibliography](references/references.bib) and the [compact reading guide](llms.txt).

## Verification

From the repository root with Python 3.12, run

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

The [checks](verification/README.md) compare jump records with independent Fock-space evolution, integrate matrix-valued occupations and reconstruct finite chains. The limiting bounds are proved analytically.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
