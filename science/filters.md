# The serial filter ingredients

The [resource theorem](chains.md) uses three results of [Quantum Transport Precision](https://github.com/GoGoKo699/Quantum-Transport-Precision/tree/df613145abba4986acd6a3e6e8ac7dcedd06a7d7). This page derives the required versions, including the constant-order precision needed in the contact ratio. The new use of these estimates is the uniform passage to a finite observation window.

## Reflection and throughput

Let $`W=(\sqrt{\Gamma_{\rm L}}e_1,\sqrt{\Gamma_{\rm R}}e_N)`$ and $`G=(EI-H+iWW^\dagger/2)^{-1}`$. The scattering matrix $`S=I-iW^\dagger G W`$ is unitary on the real line by $`G-G^\dagger=-iGWW^\dagger G^\dagger`$. The off-diagonal transmission probability is $`T`$. The endpoint cofactor is a nonzero product of hoppings, so

```math
T=\frac{\Gamma_{\rm L}\Gamma_{\rm R}\prod_{j=1}^{N-1}|H_{j,j+1}|^2}
{|\det(EI-H+iWW^\dagger/2)|^2}.
```

There are no real poles by [stability](chains.md). Thus $`T`$ is strictly positive, at most one and decays as $`|E|^{-2N}`$.

The left reflection amplitude has the same denominator determinant, with the left damping sign reversed in its numerator, by the determinant lemma. Let $`p_j,z_j`$ be the denominator and numerator roots. Integrating the logarithm of its squared modulus gives

```math
\mathcal A=\int-\log(1-T)\,dE
=2\pi\sum_j (|\Im p_j|-|\Im z_j|).
```

For each factor integrate on a symmetric interval and let its size tend to infinity. Translating the real part changes the limit of the log integral by zero, since the two short end corrections cancel up to a vanishing term. A shift from imaginary part zero to magnitude $`y`$ contributes $`2\pi y`$, by differentiating the integral of $`\log(1+y^2/E^2)`$. Real zeros have integrable logarithmic singularities. The denominator roots lie below the axis, with total imaginary magnitude $`(\Gamma_{\rm L}+\Gamma_{\rm R})/2`$ by the trace. The numerator has total imaginary magnitude at least $`|\Gamma_{\rm L}-\Gamma_{\rm R}|/2`$. Hence $`\mathcal A\le 2\pi\min(\Gamma_{\rm L},\Gamma_{\rm R})`$.

Under the probability density $`T/I_0`$ with $`I_0=2\pi J`$, the mean of $`1-T`$ is $`F`$. Apply Jensen to $`-\log x/(1-x)=\int_0^1(1-u+ux)^{-1}du`$, which is convex. This proves the [contact inequality](https://github.com/GoGoKo699/Quantum-Transport-Precision/blob/df613145abba4986acd6a3e6e8ac7dcedd06a7d7/science/contact_rate.md)

```math
J\log(1/F)\le J\frac{\log(1/F)}{1-F}
\le\min(\Gamma_{\rm L},\Gamma_{\rm R}).
```

## Why a finite chain cannot have arbitrarily small noise

The polynomial $`q=1/T-1`$ is nonnegative of degree $`2N`$. On a connected component of $`q\le1`$ of length $`l\gt0`$ its endpoint values are one. Markov's polynomial derivative inequality applied to $`q-1/2`$ gives $`|q'|\le(2N)^2/l`$ on the component. The two end strips of length $`l/[2(2N)^2]`$ each have $`1/2\le q\le1`$, giving $`T(1-T)\ge2/9`$ there.

If these components have total length $`L`$, then $`V_0=\int T(1-T)\ge L/(18N^2)`$. Outside the components $`T\le 2T(1-T)`$ almost everywhere, so $`I_0\le L+2V_0`$. This yields the [size bound](https://github.com/GoGoKo699/Quantum-Transport-Precision/blob/df613145abba4986acd6a3e6e8ac7dcedd06a7d7/science/size_bound.md) $`F=V_0/I_0\ge1/(18N^2+2)`$.

## A physical realization with exactly N orbitals

Here is the [lossless synthesis and Jacobi argument](https://github.com/GoGoKo699/Quantum-Transport-Precision/blob/df613145abba4986acd6a3e6e8ac7dcedd06a7d7/science/realization.md) for any real degree-$`N`$ polynomial $`p`$ with positive leading coefficient. Factor $`1+p^2=dd^\#`$, choosing all lower-half-plane roots for $`d`$, its leading coefficient equal to that of $`p`$, and $`d^\#(z)=\overline{d(\bar z)}`$. Put $`d=A+iB`$ with real polynomials $`A,B`$. Let $`X`$ exchange the two ports. Then

```math
S=\frac{pI+iX}{d},\qquad
K=-i(I-S)(I+S)^{-1}=\frac{BI-X}{A+p}.
```

The two eigenchannels of $`S`$ are analytic in the upper half-plane with unit boundary modulus and tend to one at infinity. They are contractive there by the maximum principle. Neither can reach $`-1`$ inside, so $`K`$ is analytic there and has nonpositive imaginary part in every quadratic form. It is real rational and decays at infinity. Thus its poles are real and simple with positive semidefinite residues. Indeed reflection excludes nonreal poles, higher-order poles would allow both signs of the imaginary part along upper rays, and a negative residue would violate the sign on a vertical ray.

The off-diagonal numerator is constant. Thus $`A+p`$ has exactly $`N`$ distinct real roots. At each root $`h`$, $`B(h)^2=1`$ since $`A^2+B^2=p^2+1`$. Every residue therefore has rank one and equal diagonal entries. Factoring them gives $`K=D^\top(zI-H_0)^{-1}D`$ with $`H_0`$ the diagonal matrix of roots. The two columns of $`D`$ have equal norm and all entries nonzero. The first is cyclic because the roots are distinct. The off-diagonal entry decays as $`z^{-N}`$, so the second column is orthogonal to the first column multiplied by all powers of $`H_0`$ from zero through $`N-2`$.

Lanczos tridiagonalization from the first column places the two columns at opposite ends and yields positive hoppings. Invert the Cayley transform to recover the physical scattering formula above with $`W=\sqrt{2}D`$ in the new basis, up to signs of ports. This gives equal contacts and $`T=1/(1+p^2)`$. The chain is mirror symmetric because its two endpoint spectral measures agree, and the three-term recurrence of the orthonormal polynomials uniquely reconstructs a positive-hopping Jacobi matrix from its first endpoint measure. For one orbital both ports act there. If all zeros of $`p`$ are real, reflection has only real zeros and the contact identity is exact, $`\mathcal A=2\pi\Gamma`$.

## Moving the outer zeros

Use the [shifted-root family](https://github.com/GoGoKo699/Quantum-Transport-Precision/blob/df613145abba4986acd6a3e6e8ac7dcedd06a7d7/science/fixed_contact_frontier.md) with $`N\ge8`$, $`1/N\le a\le1`$. Let $`C_N(\cos\theta)=\cos(N\theta)`$ and set

```math
\begin{aligned}
r&=\cos(\pi/(2N)),\quad s^2=r^2-1/(aN^2),\\
p(x)&=a C_N(x)\frac{x^2-s^2}{x^2-r^2}\\
&=a C_N(x)+\frac{C_N(x)}{N^2(x^2-r^2)} .
\end{aligned}
```

The removable singularities cancel, giving a degree-$`N`$ polynomial with real roots. For $`0\le x\le1`$ the second term is bounded in absolute value by $`r^{-1}\min(1,1/(N^2|x-r|))`$, using the Chebyshev derivative bound $`N^2`$. Integrating its square on both halves gives $`O(N^{-2})`$. Consequently $`\int_{-1}^1(1-T)\le\int_{-1}^1 p^2=O(a^2+N^{-2})`$.

Outside the interval set $`x=\cosh(u/N)`$ on the positive side. Both terms in $`p`$ are nonnegative and

```math
p(x)\ge
\frac{\cosh u}{N^2\sinh^2(u/N)+N^2\sin^2(\pi/(2N))}
\ge c\,\frac{e^{3u/4}}{1+u^2}.
```

Here $`\sinh v\le ve^v`$ for $`v\ge0`$. The Jacobian is at most $`u e^{u/N}/N^2`$. Both $`T`$ and $`\log(1+p^{-2})`$ are at most $`p^{-2}`$ there. By symmetry both exterior integrals are $`O(N^{-2})`$. In particular the full $`L^1`$ distance to the interval indicator is $`O(a^2+N^{-2})`$.

Inside the interval integrate $`\log(1+p^2)-2\log|p|`$. The first term has integral at most $`\int p^2`$. The second contributes $`4\log(1/a)+O(1)`$. Indeed the integral of $`-\log|C_N(x)|`$ is at most $`\int_0^\pi-\log|\cos(N\theta)|\,d\theta=\pi\log2`$ by the cosine substitution. The four root logarithms from the quotient have uniformly bounded absolute integrals as their roots stay in the interval. Hence

```math
\frac{\Gamma}{J}=\frac{\mathcal A}{I_0}
=\frac{4\log(1/a)+O(1)}{2+O(a^2+N^{-2})}
=2\log(1/a)+O(1)
```

as $`a\to0`$, since $`N^{-2}\le a^2`$. This bounded error matters for resolving the contact threshold within an additive divergence.

[Return to the chain theorem](chains.md) · [Bibliography and scope](../references/RELATED_WORK.md)
