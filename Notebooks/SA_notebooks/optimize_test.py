import scipy.optimize as optimize
import numpy as np

fun = lambda x: (x[0] - 1)**2 + (x[1] - 2.5)**2

def fun3(x):
    return (x[0] - 1)**2 + (x[1] - 2.5)**2

def fun2(x):
    a=1.0
    return (x[0]-a)**2

def fun4(x):
    a=1.0
    return (x[0]-a)**2 + (x[1] - 2.5)**2 + 2*x[1]**3


res = optimize.minimize(fun, (2, 0), method='TNC', tol=1e-10)
print(res.x)
# [ 1.          2.49999999]

bnds = ((0.25, None), (0, 2.0))
bnds2=(0,None)

res = optimize.minimize(fun, (2, 0), method='TNC', bounds=bnds, tol=1e-10)
#res2 = optimize.minimize(fun2,((3.0)), method='TNC', bounds=bnds2, tol=1e-10)
res3 = optimize.minimize(fun3, (2,0), method='TNC', bounds=bnds, tol=1e-10)
res4 = optimize.minimize(fun4, (2,0), method='TNC', bounds=bnds, tol=1e-10)

print(res.x)
#print(res2.x)
print(res3.x)
print(res4.x)

# [ 0.75  2.  ]

