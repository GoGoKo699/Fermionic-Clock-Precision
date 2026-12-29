# How large must the clock be?

[Model](README.md) · [Sharp variance bound](variance.md) · [Waiting times](timing.md) · [Filter details](filters.md)

A single occupied interval reaches the leading optimum of the field model, but a finite serial device has a smooth nonzero transmission tail. The question is how quickly its orbital count must grow as the clock is asked to time more ticks.

## Device and resource theorem

Take a connected nearest-neighbor wire with $`N`$ spinless fermion orbitals. Its one-particle Hamiltonian $`H`$ is a real symmetric tridiagonal matrix with positive hoppings and arbitrary real site energies. Local phases can make the hoppings positive. The many-body Hamiltonian is $`\sum_{ij}H_{ij}c_i^\dagger c_j`$. The only Lindblad operators are

```math
L_{\rm L}=\sqrt{\Gamma_{\rm L}}\,c_1^\dagger,\qquad
L_{\rm R}=\sqrt{\Gamma_{\rm R}}\,c_N .
```

We use positive physical rates and the dissipator $`L\rho L^\dagger-\{L^\dagger L,\rho\}/2`$. This models a full source and empty drain with energy-independent contacts. Record every drain jump from the stationary process. The typical tick starts the timing experiment. There is no internal dephasing, interaction, bypass or extra terminal. The Fock space has dimension $`2^N`$.

**Theorem.** Let $`N=N(n)`$ be the allowed orbital count and $`B=B(n)`$ an optional cap on **each** contact rate divided by the mean current $`J`$. There exists a sequence of these chains with $`J^2\mathrm{Var}(T_n)\sim\log n/\pi^2`$ if and only if

```math
\frac{N}{\sqrt{n/\log n}}\longrightarrow\infty,
\qquad
B-\log n+\log\log n\longrightarrow+\infty.
```

Omit the second condition for unrestricted contacts. Sufficiency uses exactly $`N`$ orbitals, mirror-symmetric hoppings and equal contacts. All rates and energies may be rescaled together to prescribe $`J`$. No fixed upper bound is imposed on Hamiltonian coefficients, fabrication precision or time to stationarity.

For the stationary **count** at mean $`n`$, the stronger requirement $`V(n)=\log n/\pi^2+O(1)`$ is achievable if and only if $`N\ge c\sqrt n`$ and $`B\ge\log n-C`$ eventually for some fixed $`c\gt0,C\lt\infty`$. The timing theorem gives relative control only.

## Why the detector sees a determinantal process

Put $`P_j=e_j e_j^\dagger`$ and

```math
A=-iH-\tfrac12(\Gamma_{\rm L}P_1+\Gamma_{\rm R}P_N),
\qquad w=\sqrt{\Gamma_{\rm R}}\,e_N.
```

The Hermitian part of $`A`$ is nonpositive. A mode with zero damping would vanish at the endpoints and by the three-term recursion everywhere. Thus $`A`$ is stable, also for one site where both dampings act on that site.

Use the covariance $`C_{ij}=\langle c_j^\dagger c_i\rangle`$. The master equation gives $`\dot C=AC+CA^\dagger+\Gamma_{\rm L}P_1`$. The stationary solution and the evolution of any covariance $`C'`$ over a time $`u`$ are

```math
\begin{aligned}
C&=\int_0^\infty e^{Av}\Gamma_{\rm L}P_1 e^{A^\dagger v}\,dv,\\
C'(u)&=C+e^{Au}(C'-C)e^{A^\dagger u}.
\end{aligned}
```

The stationary state is gauge-invariant and Gaussian, and unconditional evolution preserves this class by the [quasi-free Lindblad result](../references/RELATED_WORK.md). One can also obtain this solution by starting with vacuum and taking the stationary limit. A drain insertion has intensity $`w^\dagger C'w`$. After normalization the new state is Gaussian with covariance

```math
C'-\frac{C'ww^\dagger C'}{w^\dagger C'w}.
```

Indeed each normally ordered moment after a jump has two additional outer fermionic factors from the jump and its adjoint. Wick's determinant divided by the intensity is the determinant of its Schur complement, precisely the indicated covariance update.

To evaluate factorial densities insert jumps at selected times and evolve **unconditionally** between them. This sums over all intermediate histories. Define

```math
k(u)=w^\dagger e^{Au}Cw\quad (u\ge0),
\qquad k(-u)=\overline{k(u)}.
```

For already inserted times $`t_1\lt\cdots\lt t_l`$ set $`K_l=[k(t_i-t_j)]`$. Just before another time $`t`$, let $`D`$ have columns $`e^{A(t-t_j)}Cw`$. The covariance after the previous insertions and free evolution to $`t`$ is

```math
C_l=C-DK_l^{-1}D^\dagger .
```

For no insertions this reads $`C`$. The next intensity $`w^\dagger C_l w`$ is the Schur complement of $`K_l`$ in $`K_{l+1}`$ since $`w^\dagger D`$ is the new lower row without its last entry. The block inverse formula gives the updated covariance by appending $`Cw`$ to $`D`$, exactly the jump subtraction above. Time evolution then multiplies all columns by the new propagator. This proves the recursion. Multiplying the successive intensities telescopes to $`\det K_{l+1}`$.

Finally $`k`$ is the autocorrelation of the causal amplitude $`w^\dagger e^{Au}\sqrt{\Gamma_{\rm L}}e_1`$ on $`u\ge0`$, extended by zero. Fourier transformation gives the scalar occupation

```math
T(E)=\Gamma_{\rm L}\Gamma_{\rm R}
\left|[(EI-iA)^{-1}]_{N1}\right|^2 .
```

Here $`T(E)`$ means transmission, while $`T_n`$ denotes a time. The [scattering identity](filters.md) gives $`0\lt T(E)\le1`$ and integrability. Thus all finite Gram matrices above are invertible for distinct times, by linear independence of exponentials against a strictly positive density. The exact stationary drain process is within the [field model](README.md). The proof never replaces measured jumps by current operators in the wire's interior.

## Necessity

The [inherited serial bounds](filters.md) give

```math
F\ge\frac1{18N^2+2},\qquad F\ge e^{-B}.
```

Write $`q=nF`$. The [additive count bound](variance.md) implies

```math
V(n)-\frac{\log n}{\pi^2}
\ge q-\frac{\log(1+q)}{\pi^2}-O(1).
```

By [the time theorem](timing.md), matching the leading timing coefficient forces $`q=o(\log n)`$. In fact $`\log(1+q)\le q`$. Both resource conditions follow. A bound using only the larger of $`q`$ and the logarithmic term would lose the strict separation at the critical scale. A bounded additive count error forces $`q=O(1)`$, proving the stronger necessary conditions.

## Sufficiency

Use the [shifted-root construction](filters.md) with parameter $`1/N\le a\le1`$ tending to zero. In raw energy coordinates it satisfies

```math
\begin{aligned}
\|T-\mathbf1_{[-1,1]}\|_1&\le C_1(a^2+N^{-2}),\\
\Gamma/J&\le 2\log(1/a)+C_0 .
\end{aligned}
```

Choose $`a=\max(1/N,\exp[(C_0-B)/2])`$, or $`a=1/N`$ for free contacts. This meets the rate budget for all sufficiently large $`n`$. Write $`I_0=\int T=2+O(a^2+N^{-2})`$. At mean count $`n`$ the scaled occupation of the variance formula is $`f(x)=T(I_0 x/n)`$. Changing variables scales the error by $`n/I_0`$. The rescaled reference interval has length $`2n/I_0`$, so adjusting it to the centered length-$`n`$ interval costs at most the same error again.

For two scalar symbols of equal mass,
$`|V_f-V_g|\le 2\|f-g\|_1`$. Expand the difference of the two products against $`w`$ and use $`\int w=1`$ with $`0\le f,g\le1`$. Consequently the excess relative to the ideal interval is bounded in absolute value by

```math
O\!\left(n(N^{-2}+e^{-B})\right).
```

This is $`o(\log n)`$ under the first pair of conditions, or $`O(1)`$ under the stronger pair. The filled interval attains the leading logarithmic count law, and the relative timing result applies. This is an existence theorem for designed couplings. Merely providing enough orbitals or specifying the zero-frequency slope does not make every chain precise.

[Filter derivations](filters.md) · [Independent finite checks](../verification/README.md)
