import chaospy as cp
import matplotlib 
import matplotlib.pyplot as plt
import numpy as np
import sobol_seq

f, ax = plt.subplots(2, 2, sharey=True, sharex=True)

u1 = cp.Uniform(0,1)
u2 = cp.Uniform(0,1)
jpdf = cp.J(u1, u2)

f.suptitle('Sobol sequences versus random sampling')

# dictionary of chaospy samplingmethods
cp_smpl_dict={'C': 	'Chebyshev nodes', 'NC':  'Nested Chebyshev', 'K': 'Korobov', 'R': 	'(Pseudo-)Random',
                  'RG': 'Regular grid', 'NG': 'Nested grid', 'L': 'Latin hypercube', 'S': 'Sobol	yes', 'H': 'Halton', 'M':  'Hammersley'}

def update_Sobol(N,Sm1,Sm2,Sm3):
    ax[0][0].clear()
    ax[0][1].clear()
    ax[1][0].clear()
    ax[1][1].clear()
    
    print('Samples:',N)
        
    samples0 = jpdf.sample(size=2**N, rule='RG') 
    samples1 = jpdf.sample(size=2**N, rule=Sm1)
    samples2 = jpdf.sample(size=2**N, rule=Sm2)
    samples3 = jpdf.sample(size=2**N, rule=Sm3)
    
    ax[0][0].scatter(*samples0,color='b')
    ax[0][1].scatter(*samples1,color='b')
    ax[1][0].scatter(*samples2,color='b')
    ax[1][1].scatter(*samples3,color='b')
    
    ax[0][0].set_title(cp_smpl_dict['RG'])
    ax[0][1].set_title(cp_smpl_dict[Sm1])
    ax[1][0].set_title(cp_smpl_dict[Sm2])
    ax[1][1].set_title(cp_smpl_dict[Sm3])

    
    plt.show()    
