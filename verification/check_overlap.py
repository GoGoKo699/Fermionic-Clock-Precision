from math import pi,log,sin
for n in [1,10,100]:
    h = [(j+.5)/500 for j in range(50000)]
    W = 2*sum((sin(pi*x)/(pi*x))**4*min(n,x) for x in h)/500
    if n == 100:
        assert abs(W-2*log(2)/pi**2)<2e-6
    print(n,W)
