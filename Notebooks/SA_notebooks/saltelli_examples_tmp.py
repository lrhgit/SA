'''
Created on Dec 1, 2016

@author: leifh
'''

import numpy as np
import matplotlib.pyplot as plt
import chaospy as pc
from nltk.corpus.reader import lin


def linear_model(w,Z):
    """ Y[k]=sum(w[i]*Z[i,k] """
    Ns=np.max(Z.shape)
    Y=np.zeros_like(Ns)
    
    if(w.size>1):
        for i in range(len(w)):
            print Z.shape
            Y[:]+=w[i]*Z[i,:]
    elif (w.size==1):
        Y=w*Z
        
    return Y


#===============================================================================
# Input varying standard deviations
#===============================================================================
zm=np.zeros((4,2)) #first idx for the variable label, second idx for mean and std
zm[0,1]=0.1  #std for all variables
zm[1,1]=0.5
zm[2,1]=1.0
zm[3,1]=2.0


wc=1
w=np.ones(len(zm))*wc # Constant weight for all parameters..

N=1000 # Number of samples
    

#===============================================================================
# Genrate distributions for each element in z
#===============================================================================

Z=np.zeros(shape=(len(zm),N))

for i, z in enumerate(zm):
    print 'Z',str(i),':',z[0], 'std:',z[1]   
    pdf=pc.Normal(z[0],z[1])
#     pdf=pc.Uniform(z[0],z[1])
    Z[i,:]=pdf.sample(N)

print len(Z)
    
#===============================================================================
# Evaluate the model for all samples
#===============================================================================
Y=linear_model(w, Z)


#===============================================================================
# Plot the results in subplot for each variable
#===============================================================================
plt.figure()    
    
for k in range(len(w)):
    plt.subplot(2,2,k+1)
    zvals=np.linspace(np.min(Z[k,:]),np.max(Z[k,:]))
    #yuals=linear_model(w[k], zvals)
    plt.plot(Z[k,:],Y[:],'.')
    xlbl='Z'+str(k)
    plt.xlabel(xlbl)


plt.show()

