'''
Created on Dec 1, 2016

@author: leifh
'''

import numpy as np
import matplotlib.pyplot as plt
import chaospy as cp
from numpy import linalg as LA
from numba.cuda.tests.cudapy import test_slicing
from Cython.Compiler.ExprNodes import MemoryCopySlice
from xlwings.constants import LineStyle


#  The linear model
def linear_model(w,Z,N):
    Y=np.zeros(N)
    if (w.size>1):
        for i in range(len(w)):
            Y[:]+=w[i]*Z[i,:]
    else:
        Y=w*Z

    return Y


# Set mean (column 0) and standard deviations (column 1) for each factor z. r factors=nr. rows
r=4 # number of factors 
zm=np.zeros((r,2))
zm[0,1]=1
zm[1,1]=2
zm[2,1]=3
zm[3,1]=4

# Set the weigth
wc=2
w=np.ones(r)*wc


# Genrate distributions for each element in z
N=500
Z=np.zeros(shape=(r,N))
pdf=[]
for i, z in enumerate(zm):
    pdf.append(cp.Normal(z[0],z[1]))
    Z[i,:]=pdf[i].sample(N)

Y = linear_model(w,Z,N)

# Scatter plots of data for visual inspection of sensitivity 
plt.figure()
for k in range(r):
    plt.subplot(2,2,k+1)
    plt.plot(Z[k,:],Y[:],'.')
    xlbl='Z'+str(k)
    plt.xlabel(xlbl)


#  Theoretical sensitivity indices
s_y=np.sqrt(np.sum((w*zm[:,1])**2))
print 's_y=',s_y

s=w*zm[:,1]/s_y
print 's=',s, ',   norm(s)=',LA.norm(s)
print 's^2=',s**2

#  Sensitivity indices based on sampled values
print 'std(Y)=',np.std(Y, 0), '  rel.err=', (np.std(Y, 0)-s_y)/s_y
print np.mean(Y,0), np.sqrt(np.var(Y,0))


#  Standard Multivariate Regression
import statsmodels.api as sm

results = sm.OLS(Y, Z.T).fit()
w_ols=results.params  #weights from ordinary least squares
print results.summary()
print 'Regression coefficients',w_ols
print 'Rel.error for coefficients:', (w_ols-w)/w
# fig=plt.figure(figsize=(12,8))
# fig = sm.graphics.plot_partregress_grid(results, fig=fig)
# fig = plt.figure(figsize=(12, 8))
# fig = sm.graphics.plot_ccpr_grid(results, fig=fig)


# Scale the variables to obtain standardized regression coefficients (SRC)
from scipy.stats.mstats import zscore
res_standardize=sm.OLS(zscore(Y), zscore(Z.T)).fit()
print res_standardize.summary() 
beta = res_standardize.params
print '\nSRCs:', beta**2
print 'Rel. error SRC', (beta**2-s**2)/s**2 


# Polychaos computations
Npc=80
jpdf = cp.J(cp.Normal(zm[0,0],zm[0,1]),cp.Normal(zm[1,0],zm[1,1]),cp.Normal(zm[2,0],zm[2,1]),cp.Normal(zm[3,0],zm[3,1]))
Zpc=jpdf.sample(Npc)
Ypc=linear_model(w, Zpc, Npc)
Npol=4
poly = cp.orth_chol(Npol, jpdf)
approx = cp.fit_regression(poly, Zpc, Ypc, rule="T")

print 'Expected value from cp=', cp.E(approx,jpdf), '   std=',cp.Std(approx,jpdf)
s_pc= cp.Sens_m(approx,jpdf)
print 'Sensitivity indices from polychaos', s_pc
print 'rel err', (s_pc-s**2)/s**2

# Polychaos convergence
Npc_list=np.logspace(1,3,10).astype(int)
error=[]
 
for i,Npc in enumerate(Npc_list):
    Zpc=jpdf.sample(Npc)
    Ypc=linear_model(w, Zpc, Npc)
    Npol=4
    poly = cp.orth_chol(Npol, jpdf)
    approx = cp.fit_regression(poly, Zpc, Ypc, rule="T")
    s_pc= cp.Sens_m(approx,jpdf)
    error.append(LA.norm((s_pc-s**2)/s**2))
 
plt.figure()
plt.semilogy(Npc_list,error)
plt.xlabel('Nr samples')
plt.ylabel('L2-norm of error in Sobol indices')



# Scatter plots of averaged data
Zsorted =np.zeros_like(Z)
Ysorted =np.zeros_like(Z)

plt.figure()
plt.title('Slices')
# sort data
for k in range(r):
    plt.subplot(2,2,k+1)
    sidx = np.argsort(Z[k,:])
    Zsorted[k,:]=Z[k,sidx].copy()   
    Ysorted[k,:]=Y[sidx].copy()   

# average data
# slice and plot

# slice data
Ndz=17

Zslice = np.zeros((r,Ndz))
Yslice = np.zeros((r,Ndz))
ZBndry = np.zeros((r,Ndz+1))

dz=np.zeros(r)
for k in range(r):
    plt.subplot(2,2,k+1)
    
    zmin=np.min(Zsorted[k,:]); zmax=np.max(Zsorted[k,:])
    dz[k] = (zmax-zmin )/Ndz
    
    ZBndry[k,:] = np.linspace(np.min(Zsorted[k,:]),np.max(Zsorted[k,:]), Ndz+1)
    Zslice[k,:] = np.linspace(np.min(Zsorted[k,:])+dz[k]/2.,np.max(Zsorted[k,:])-dz[k]/2., Ndz)
                                          
    for i in range(Ndz):
        zidx_range=np.logical_and(Zsorted[k,:]>=ZBndry[k,i],Zsorted[k,:]<ZBndry[k,i+1])
        
                    
        if np.any(zidx_range):    #check if range has elements
            Yslice[k,i]=np.mean(Ysorted[k,zidx_range])
        else:                     #set value to None if noe elements in z-slice
            Yslice[k,i]=None
    
        plt.axvline(ZBndry[k,i], np.amin(Y), np.amax(Y),linestyle='--', color='.75')
        
    plt.plot(Zslice[k,:],Yslice[k,:],'.')
    xlbl='Z'+str(k)
    plt.xlabel(xlbl)
    plt.ylabel('Y')        

    Ymodel=linear_model(w[k],Zslice[k,:],Ndz)
    
    plt.plot(Zslice[k,:],Ymodel)
#    plt.ylim([np.amin(Yslice),np.amax(Yslice)])
    plt.ylim([-25,15])    
    


# # Scatter plots of data, z-slices, and linear model 
plt.figure()
for k in range(r):
    plt.subplot(2,2,k+1)
    
    for i in range(Ndz):
        plt.axvline(ZBndry[k,i], np.amin(Y), np.amax(Y),linestyle='--', color='.75')        

    Nmodel=3
    zmin=np.min(Z[k,:])
    zmax=np.max(Z[k,:])
    
    zvals=np.linspace(zmin,zmax,Nmodel)
    yvals=linear_model(w[k],zvals,Nmodel)
    plt.plot(Z[k,:],Y[:],'.',zvals,yvals)
    xlbl='Z'+str(k)
    plt.xlabel(xlbl)
    plt.ylim([np.amin(Y),np.amax(Y)])    



plt.show()
plt.close()

max
