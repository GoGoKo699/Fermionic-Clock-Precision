# From individual detections to clock precision

[Educational bridge](BRIDGE.md) · [Scientific account](../science/README.md) · [Overview](../README.md)

The first twelve milestones build the measurement model and the finite-window question. The remaining eighteen follow the three arguments needed to answer it, covering the uniform variance estimate, the conversion to time and the design of an actual chain. Section and theorem numbers in the opening phase refer to the [selected survey](BRIDGE.md#a-short-reading-from-one-survey). Follow each linked question to its derivation.

## Background and preliminaries

### M01 · [What advances the clock?](../science/README.md#measurement-and-scale)

Identify a tick with the detection of one fermion. The channel mark describes where it arrived. Counting once across all marks fixes the observable.

### M02 · [Where does a waiting time start?](../science/README.md#measurement-and-scale)

From M01 distinguish a window placed at a stationary time from a window placed at a typical event. Exclude the starting event when specifying the next n ticks.

### M03 · [How should two rates be compared?](../science/README.md#measurement-and-scale)

Use M01–02 to express a duration in mean spacings. Multiplying by J removes the advantage of simply speeding up a device and turns window length into mean count.

### M04 · [What does a joint intensity count?](BRIDGE.md#a-short-reading-from-one-survey)

In M01–03 a specified pair can have many events between it. Read Definition 1 to see why integrating over distinct ordered pairs gives the second factorial moment.

### M05 · [Where does suppression enter?](BRIDGE.md#a-worked-two-bin-example)

Apply the determinant rule from Definition 3 to M04 in two bins. The squared off-diagonal entry lowers the joint probability even when both single-bin probabilities stay fixed.

### M06 · [Which coins are independent?](BRIDGE.md#a-short-reading-from-one-survey)

Diagonalize M05 and match the total to a sum of Bernoulli variables. Theorem 7 extends this to a bounded window while preserving dependence of the observed events.

### M07 · [Which spectra are admissible?](../science/README.md#measurement-and-scale)

Connect M03 and M06 by showing that occupations between zero and one give a positive contraction. Finite rate makes its restriction trace class so the coin sum has finite mean.

### M08 · [Why is the lag weight triangular?](../science/README.md#two-exact-expressions-for-the-variance)

Use M04–07 to convert the pair determinant into the squared kernel norm. A lag of magnitude u leaves window overlap t minus u when u is below t. Include the single-count term.

### M09 · [What does a Fano factor measure?](../science/README.md#two-exact-expressions-for-the-variance)

Differentiate M08 and apply Plancherel. The slope decreases toward the integrated occupation noise divided by the rate. This limit takes time large at a fixed spectrum.

### M10 · [Can zero slope coexist with growing variance?](BRIDGE.md#what-remains-to-be-explained)

Use M08–09 for a filled interval. Its inverse-lag kernel leaves a weighted squared tail whose integral grows logarithmically despite occupations taking only zero and one.

### M11 · [How does the window appear in frequency?](../science/README.md#two-exact-expressions-for-the-variance)

Rescale M07–08 until the symbol has mass equal to the mean count. The triangular weight becomes squared sinc and the cost of a spectral shift appears as missing overlap.

### M12 · [Which optimization is still open after the filled-band example?](../science/README.md#what-can-be-optimized)

Combine M01–11. A chosen slope and one long-time example cannot decide the least count noise for changing spectra or the elapsed-time precision after an actual tick. These require uniform estimates.

## Narrative and innovation

### M13 · [How much can a second shift change the cost?](../science/variance.md#scalar-proof)

For the scalar overlap in M11 insert one intermediate occupation between the initial and final ones. The unit cap gives subadditivity even for fractional occupations, permitting local shifts of the cost.

### M14 · [How can the sinc zeros be handled?](../science/variance.md#averaging-the-oscillations)

Use M13 to shift a smaller part of the kernel through one period. Averaging its numerator exposes a decreasing lower weight at the expense of a local overlap error.

### M15 · [Can the local error consume the shot term?](../science/variance.md#averaging-the-oscillations)

Keep the near-origin weight left over from M14. Verify that it covers the error before bounding the residual cost by its value at zero. The lost fraction is at most the reciprocal of the shift scale.

### M16 · [Which distribution packs spectral mass most tightly?](../science/variance.md#what-the-occupation-cap-costs)

Apply the occupation cap from M07 to the inverse cumulative mass. Quantiles cannot be closer than those of a filled interval. This controls the decreasing weight from M14 even though squared sinc itself oscillates.

### M17 · [Why does the shot term cut off the logarithm?](../science/variance.md#what-the-occupation-cap-costs)

Integrate the interval loss from M16 against the decreasing weight, then choose its scale as two plus the zero-shift cost. M15 loses at most a constant and the logarithm retains its sharp coefficient.

### M18 · [Can rotating channels improve the coefficient?](../science/variance.md#matrices-and-arbitrary-rotations)

Sort occupations at every energy. Aligned ranks maximize pair overlap and preserve the zero-shift term. Add M17 over ranks and compare the product of the logarithm arguments to the single-channel argument.

### M19 · [How can an interval realize an arbitrary slope?](../science/variance.md#attaining-the-envelope)

Convolve M10's indicator with a normalized box. Integrate the resulting plateau and two ramps to match the required Fano factor while preserving mass and the cap.

### M20 · [Why is the matching error bounded?](../science/variance.md#attaining-the-envelope)

In Fourier coordinates M19 introduces a second sinc. Separate the logarithmic integral below its cutoff from the integrable tail. This reproduces M17–18 up to a uniform constant.

### M21 · [Does a small slope guarantee a good clock?](../science/variance.md#the-danger-of-inferring-finite-time-precision-from-a-slope)

Split M19's mass into many separated narrow bands of constant height chosen for the same slope. Bound within-band and between-band overlaps separately. The variance can approach the mean, so M20 is a design result.

### M22 · [How much can conditioning on a tick change?](../science/timing.md#starting-the-clock)

Return to M02 and M06. At a fixed mark the conditional determinant subtracts a positive rank-one operator bounded by the original contraction. Bound both the mean and variance shifts by one before averaging over marks.

### M23 · [Can a central limit survive changing devices?](../science/timing.md#inversion-on-the-fluctuation-scale)

Combine M17–18 and M22. The count variance diverges for every device sequence. The sum of the third absolute centered moments of the coins is at most the variance, making the normal approximation uniform over marks.

### M24 · [How is a count distribution inverted?](../science/timing.md#inversion-on-the-fluctuation-scale)

Shift the mean window length by a fixed multiple of the count standard deviation. M09 controls the change of variance. Reaching tick n by that time means having at least n events, so M23 gives the timing limit.

### M25 · [Could rare gaps dominate the timing variance?](../science/timing.md#tail-control-for-actual-timing-precision)

Apply Bernstein's bound to the coins on both sides of the shifted window in M24. The integrable tail controls second moments. Compare the [one-orbital example](../science/timing.md#a-finite-check-on-the-distinction) to see why relative equivalence matters.

### M26 · [Which process does the wire generate?](../science/chains.md#why-the-detector-sees-a-determinantal-process)

Connect M04 and M22 to a physical drain. Propagate the covariance unconditionally between selected insertions and update it by a Schur complement at each one. Multiplying the intensities gives the determinant with transmission as occupation.

### M27 · [Why must the device exceed a critical size?](../science/chains.md#necessity)

Apply M17–18 and M25–26 with the [serial noise bounds](../science/filters.md). The shot contribution must be smaller in order than the logarithm, which forces both orbital and contact growth.

### M28 · [Is the proposed transmission physically realizable?](../science/filters.md#a-physical-realization-with-exactly-n-orbitals)

For M26 factor one plus a squared polynomial. The poles and rank-one residues of the transformed scattering matrix give a finite Hamiltonian. Tridiagonalization places its two contacts at opposite ends.

### M29 · [How can a finite filter mimic a filled band?](../science/filters.md#moving-the-outer-zeros)

Move the outer Chebyshev roots in M28. Bound missing transmission inside the band and leakage outside it, then relate the root displacement to the contact budget. This avoids the slope-only inference in M21.

### M30 · [When can a wire attain the optimal clock law?](../science/chains.md#sufficiency)

Rescale M29 to fixed mean count and use stability of the variance under integrated spectral error. Together with M25 and M27 this yields both directions of the resource theorem. Keep the sharper additive count criterion separate from the leading timing law and the [ideal device assumptions](../science/chains.md#device-and-resource-theorem).


**Apply the final milestone.** Explain the two boundary terms in the inversion formula and why Palm conditioning needs separate analysis. [Check the argument](../science/overlap.md).
