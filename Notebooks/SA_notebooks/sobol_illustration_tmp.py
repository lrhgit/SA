


'''
Updated Apr, 2018
@author: leifh
'''

%matplotlib nbagg
import ipywidgets as widgets
import matplotlib.pyplot as plt
import interactive_sobol
from interactive_sobol import update_Sobol


import chaospy as cp
import numpy as np

f, ax = plt.subplots(2, 2, sharey=True, sharex=True)

u1 = cp.Uniform(0,1)
u2 = cp.Uniform(0,1)
jpdf = cp.J(u1, u2)

f.suptitle('Sobol sequences versus random sampling')

def update_Sobol(N,Sm1,Sm2,Sm3):
    ax[0][0].clear()
    ax[0][1].clear()
    ax[1][0].clear()
    ax[1][1].clear()
        
    numpy_sample = np.random.rand(2**N, 2)
    samples_one = jpdf.sample(size=2**N, rule='S')
    samples_random = jpdf.sample(size=2**N, rule='H')
    samples_hammersley = jpdf.sample(size=2**N, rule='R')

    ax[0][1].scatter(numpy_sample[:,0],numpy_sample[:,1],color='b')
    ax[0][0].scatter(*samples_random,color='b')
    ax[1][0].scatter(*samples_random,color='b')
    ax[1][1].scatter(*samples_hammersley,color='b')
    
    ax[0][0].set_title('Sobol sequences')
    ax[0][1].set_title('Random sampling')
    ax[1][0].set_title('Random 2 sampling')
    ax[1][1].set_title('Hammersley sampling')
    
    plt.show()    


w_slider = widgets.IntSlider(min=1, max=12, value=2, description='Samples')
widgets.interactive(update_Sobol, N=w_slider,Sm1=['S','H'],Sm2=['S','H'],Sm3=['S','H'])

