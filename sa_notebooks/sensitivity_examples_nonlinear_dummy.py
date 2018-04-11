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
def linear_scalar_model(w,Z):
    if (len(w)==len(Z)):
        y=np.zeros_like(w[:,0])
                        
        for i in range(len(w)):
            y[i]=np.dot(w[i,:],Z[i,:])
             
    else:
        print 'vector mismatch in linear_scalar_model' 
         
    return y
 
 

# Set mean (column 0) and standard deviations (column 1) for each factor z. r factors=nr. rows
r=4 # number of factors 
zm=np.zeros((r,2))
zm[0,1]=1
zm[1,1]=2
zm[2,1]=3
zm[3,1]=4


wm=np.zeros_like(zm)
c=0.5 
wm[:,0]=[i*c for i in range(1,r+1)] 
wm[:,1]=zm[:,1]  # the standard deviation is the same as for  zm


Z_pdfs=[]  #list to hold probability density functions (pdfs) for Z and w
w_pdfs=[]
 
for i in range(r):
    Z_pdfs.append(cp.Normal(zm[i,0],zm[i,1]))
    w_pdfs.append(cp.Normal(wm[i,0],wm[i,1]))
pdfs_list = Z_pdfs + w_pdfs
pdfs = cp.J(*pdfs_list) #*-operator to unpack the arguments out of a list or tuple

Nprms=len(pdfs)

numberOfSamples=500

SampleMethod = 'S'

X=pdfs.sample(2*numberOfSamples, SampleMethod).transpose()

Z=X[:,:r]
w=X[:,r:]
 
A=X[0:numberOfSamples,:] 
B=X[numberOfSamples:,:] 

C = np.empty((Nprms,numberOfSamples,Nprms))

# create C sample matrices
for i in xrange(Nprms):
    C[i,:,:] = B.copy()
    C[i,:,i] = A[:,i].copy()
 
 
Cs=[C[i,:,:] for i in range(Nprms) ]


if ((C-Cs).any()==0):
    print 'done'

samples =[ A, B, [C[i,:,:] for i in range(Nprms)]]

print samples 


