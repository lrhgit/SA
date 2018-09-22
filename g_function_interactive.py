import numpy as np
import matplotlib.pyplot as plt
import chaospy as cp

def Di(ai):
    return 1/(3*(1+ai)**2)

def D(a_prms):
    D=1
    for a in a_prms:
        D*=(1+Di(a))
    return D-1

def S_i(ai,a):
    return Di(ai)/D(a)

def S_T(ai,a):
    Dtot=D(a)
    return (Dtot+1)/(Di(ai)+1)*Di(ai)/Dtot)

def g(Xj,aj):
    return (np.abs(4*Xj-2.)+aj)/(1+aj)

def G(X,a):
    G_vector=np.ones(X.shape[0])

    for j, aj in enumerate(a):
        np.multiply(G_vector,g(X[:,j],aj),G_vector)
    return G_vector

def update_chaospy_G(x0,x1,x2,x3,x4,x5,xstd0,xstd1,xstd2,xstd3,xstd4,xstd5,a0,a1,a2,a3,a4,a5,NS,polynomial_order):
    x_stat=np.zeros((6,2))
    x_stat[:,0]=np.array([x0,x1,x2,x3,x4,x5])
    x_stat[:,1]=np.array([xstd0,xstd1,xstd2,xstd3,xstd4,xstd5])
    a=np.array([a0,a1,a2,a3,a4,a5])

    pdfs = [] # list for the propability density functions

    for x in x_stat:
        pdfs.append(cp.Normal(x[0], x[1]))

    jpdf = cp.J(*pdfs)  #the joint pdf

    X=jpdf.sample(NS)

    G_sample=G(X.transpose(),a)

    poly = cp.orth_ttr(polynomial_order, jpdf)
    approx = cp.fit_regression(poly, X, G_sample, rule="T")

    exp_pc = cp.E(approx, jpdf)
    std_pc = cp.Std(approx, jpdf)
    print("Statistics polynomial chaos\n")
    print('\n        E(Y)  |  std(Y) \n')
    print('pc  : {:2.5f} | {:2.5f}'.format(float(exp_pc), std_pc))
    S_pc = cp.Sens_m(approx, jpdf)
    print(S_pc)