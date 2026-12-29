"""Finite diagnostics for the recorded-current and spectral results."""
from itertools import product
from math import cos, pi, sin

import numpy as np
from numpy.polynomial import Chebyshev, Polynomial
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.special import sici


def fock_model(h, left, right):
    """Build the many-body generator directly in the occupation basis."""
    n = len(h)
    dim = 2**n
    lowers = np.zeros((n, dim, dim), dtype=complex)
    for i in range(n):
        bit = 1 << i
        for ket in range(dim):
            if ket & bit:
                lowers[i, ket-bit, ket] = (-1)**((ket & (bit-1)).bit_count())
    ham = sum(h[i, j]*lowers[i].conj().T@lowers[j] for i, j in product(range(n), repeat=2))
    jumps = [np.sqrt(left)*lowers[0].conj().T, np.sqrt(right)*lowers[-1]]

    def evolve(rho):
        out = -1j*(ham@rho-rho@ham)
        for op in jumps:
            q = op.conj().T@op
            out += op@rho@op.conj().T - (q@rho+rho@q)/2
        return out

    def lift(operation):
        return np.stack([operation(row.reshape(dim, dim)).ravel()
                         for row in np.eye(dim*dim)], axis=1)

    generator = lift(evolve)
    insertion = lift(lambda rho: jumps[-1]@rho@jumps[-1].conj().T)
    trace = np.eye(dim).ravel()
    state = np.linalg.solve(generator+np.outer(trace, trace), trace)
    assert np.linalg.norm(generator@state) < 1e-11
    return generator, insertion, trace, state


def check_jumps():
    for h, rates, times in [
        (np.array([[0., .5], [.5, 0.]]), (1., 1.), [0., pi, 2*pi]),
        (np.array([[.3, .7, 0], [.7, -.1, .5], [0, .5, -.8]]),
         (1.25, .85), [0., 1.4, 3.5, 6.2]),
    ]:
        left, right = rates
        gen, jump, tr, ss = fock_model(h, left, right)
        y = jump@ss
        eye = np.eye(len(h))
        damp = (left*eye[0, :, None]*eye[0] + right*eye[-1, :, None]*eye[-1])/2

        def transmission(e):
            return left*right*abs(np.linalg.inv(e*eye-h+1j*damp)[-1, 0])**2

        def kernel(t):
            if abs(t) < 1e-14:
                return quad(transmission, -np.inf, np.inf, epsabs=1e-11)[0]/(2*pi)
            even = lambda e: transmission(e)+transmission(-e)
            odd = lambda e: transmission(e)-transmission(-e)
            re = quad(even, 0, np.inf, weight="cos", wvar=t, epsabs=1e-11)[0]
            im = quad(odd, 0, np.inf, weight="sin", wvar=t, epsabs=1e-11)[0]
            return (re-1j*im)/(2*pi)

        gram = np.array([[kernel(t-u) for u in times] for t in times])
        errors = []
        for j, t in enumerate(times):
            if j:
                y = jump@expm(gen*(t-times[j-1]))@y
            errors.append(abs(tr@y - np.linalg.det(gram[:j+1, :j+1])))
        print(f"{len(h)} sites, max density difference {max(errors):.3g}")
        assert max(errors) < 1e-9
        if len(h) == 2:
            assert abs((tr@y).real - .0141870286762083) < 1e-12
            # First and second factorial moments by differentiating the
            # generating-function dynamics, then converting to variance.
            zero = np.zeros_like(gen)
            lifted = np.block([[gen, zero, zero], [jump, gen, zero], [zero, 2*jump, gen]])
            k = lambda u: np.exp(-u/2)*(np.cos(u/2)+np.sin(u/2))/4
            errors = []
            for t in (.1, 1., 4., 20., 80.):
                x = expm(t*lifted)@np.r_[ss, np.zeros(2*len(ss))]
                _, first, second = (tr@row for row in np.split(x, 3))
                variance = first + second - first**2
                spectral = t/4-2*quad(lambda u: (t-u)*k(u)**2, 0, t)[0]
                errors.append(abs(variance-spectral))
            print(f"finite-window variance difference {max(errors):.3g}")
            assert max(errors) < 1e-9


def check_bands():
    """Window with t=1. Compare a time integral to a band overlap integral."""
    def projection(theta):
        v = np.array([cos(theta), sin(theta)])
        return np.outer(v, v)

    cases = [
        [(-.5, .5, projection(0))],
        [(-5., 5., projection(0))],
        [(-1., 0., projection(.2)), (0., 1., projection(1.4))],
        [(-.9, .2, .7*projection(.5)+.2*np.eye(2)),
         (.7, 1.1, .6*projection(1.1)), (2., 8., .8*projection(.3))],
    ]
    errors = []
    for bands in cases:
        m = sum((b-a)*np.trace(p) for a, b, p in bands)
        shot = sum((b-a)*np.trace(p-p@p) for a, b, p in bands)

        def covariance(u):
            k = sum((b-a)*np.exp(-1j*pi*(b+a)*u)*np.sinc((b-a)*u)*p
                    for a, b, p in bands)
            return 2*(1-u)*np.linalg.norm(k)**2

        direct = m - quad(covariance, 0, 1, epsabs=2e-11, epsrel=2e-11)[0]
        spectral = m
        for (a, b, p), (c, d, q) in product(bands, repeat=2):
            def overlap(h):
                return max(0., min(b, d-h)-max(a, c-h))*np.sinc(h)**2
            weight = quad(overlap, c-b, d-a, points=[c-a, d-b],
                          epsabs=1e-11, epsrel=1e-11)[0]
            spectral -= np.trace(p@q)*weight
        errors.append(abs(direct-spectral))
        for r in (2., 2.+shot, 10., 100.):
            lower = (1-1/r)*shot + np.log1p(m/r)/pi**2
            assert direct + 1e-10 >= lower
    print(f"piecewise matrix symbols, max variance difference {max(errors):.3g}")
    assert max(errors) < 1e-9

    # Exact formula from integrating the sine kernel twice.
    for m in (10., 100., 1000.):
        x = 2*pi*m
        si, ci = sici(x)
        v = m*(1-2*si/pi)+(1-cos(x)+np.euler_gamma+np.log(x)-ci)/pi**2
        remainder = v - (np.euler_gamma + 1 + np.log(x))/pi**2
        assert abs(remainder) < 1/m**2
        print(f"single band m={m:g}, V={v:.8f}, residual {remainder:.3g}")


def check_chain():
    """Synthesize actual chains via lower-plane roots and endpoint moments."""
    for n in (8, 10, 12):
        a = 1/n
        r = np.cos(pi/(2*n))
        s = np.sqrt(r*r-1/(a*n*n))
        poly = Chebyshev.basis(n).convert(kind=Polynomial)
        p = (poly//Polynomial([-r*r, 0, 1]))*Polynomial([-s*s, 0, 1])*a
        roots = np.r_[(p+1j).roots(), (p-1j).roots()]
        poles = roots[roots.imag < 0]
        assert len(poles) == n
        factor = Polynomial.fromroots(poles)*p.coef[-1]
        denominator = Polynomial(factor.coef.real)+p
        nodes = denominator.roots()
        assert len(nodes) == n and np.max(abs(nodes.imag)) < 1e-7
        nodes = nodes.real
        weights = Polynomial(factor.coef.imag)(nodes)/denominator.deriv()(nodes)
        assert weights.min() > 0
        gamma = 2*weights.sum()
        assert abs(gamma + poles.imag.sum()) < 1e-7
        basis = np.linalg.qr(np.sqrt(weights)[:, None]*np.vander(nodes, n, increasing=True))[0]
        jacobi = basis.T@(nodes[:, None]*basis)
        off = abs(np.diag(jacobi, 1))
        assert off.min() > 0 and np.max(abs(off-off[::-1])) < 1e-7
        h = np.diag(off, 1)+np.diag(off, -1)
        damp = np.diag([gamma/2]+[0]*(n-2)+[gamma/2])
        worst = 0.
        for x in np.linspace(-1.15, 1.15, 301):
            trans = gamma**2*abs(np.linalg.inv(x*np.eye(n)-h+1j*damp)[-1, 0])**2
            worst = max(worst, abs(trans-1/(1+p(x)**2)))
        assert worst < 1e-6
        print(f"N={n}, equal contacts {gamma:.7f}, max transmission error {worst:.3g}")


if __name__ == "__main__":
    check_jumps()
    check_bands()
    check_chain()
