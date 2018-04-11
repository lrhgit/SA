'''
Created on Mar 30, 2017
@author: leifh
'''
# Analytical expectation from normal distribution
from sympy import *
from sympy.stats import  Normal, density, sample, sample_iter
init_printing(use_latex='mathjax')
from IPython.display import display;
import numpy as np 
import matplotlib.pyplot as plt

x,y,z=symbols("x,y,z")
mean1 = symbols("mu1", positive=True)
s2 = symbols("sigma1", positive=True)
m1=1
v1=2
Xn = Normal("X", m1, v1)
Xs = Normal("X", mean1, s2)
Dx = density(Xn)(x)
Dxs = density(Xs)(x)
E=Integral(x*Dx,(x,-oo,oo))

Dx_f=lambdify(x,Dx,"numpy")
Dx_fs=lambdify((x,mean1.evalf(),s2.evalf()),Dxs,"numpy")

xvals=np.linspace(m1-v1,m1+v1)
ord=[Dx.subs(x,xi) for xi in xvals]

Xn_samples = sample_iter(Xn, numsamples=100)
print 'mean =', np.sum(Xn_samples)/100
print 'max =', np.max(Xn_samples)
print 'min =', np.min(Xn_samples)



plt.figure()
plt.plot(xvals,ord,'.')
plt.plot(xvals,Dx_f(xvals),':')

#plt.plot(xvals,Dx_fs(xvals,m1,2*v1),'*')


plt.figure()


plt.show()
plt.close()


# mean_expr = Eq(E,E.doit())
# display(mean_expr)

# mean2 = symbols("mu2", positive=True)
# s22 = symbols("sigma2", positive=True)
# Z = Normal("Z", mean2, s22)
# D2=density(Z)
# jpdf=D*D2
# E2=Integral(x*z*jpdf,(z,-oo,oo),(x,-oo,oo))
# E_given_x=Integral(x*z*jpdf,(z,-oo,oo))
# display(E2)
# mean_expr2=Eq(E2,E2.doit())
# display(mean_expr2)
# display(E_given_x)
# 
# # Analytical variance from normal distribution
# V = Integral((z-E)**2*D, (z,-oo,oo))
# var_expr=Eq(V,V.doit())
# display(var_expr)
# 
# zsample = np.linspace(-5,5)
# Dsample=[D(zi).evalf() for zi in zsample]
# 


