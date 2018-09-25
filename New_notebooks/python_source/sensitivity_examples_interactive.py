'''
Created on Mar 19, 2018
@author: leifh
'''
# import modules
import ipywidgets as widgets
from IPython.display import display
import numpy as np
import chaospy as cp
import os, sys, inspect
# Use this if you want to include modules from a subfolder
cmd_subfolder = os.path.realpath(os.path.abspath(os.path.join(os.path.split(inspect.getfile( inspect.currentframe() ))[0],"python_source")))
if cmd_subfolder not in sys.path:
     sys.path.insert(0, cmd_subfolder)

from monte_carlo import generate_sample_matrices_mc, calculate_sensitivity_indices_mc
    

# start the linear model
def linear_model(w, z):
    return np.sum(w*z, axis=1)

# end the linear model

# Set mean (column 0) and standard deviations (column 1) for each factor z. Nrv=nr. rows
Nrv = 4  # number of random variables 
zm = np.array([[0., i] for i in range(1, Nrv + 1)])

    # The above "list comprehension" is equivalent to the next for lines
    # zm = np.zeros((Nrv, 2))
    # zm[0, 1] = 1
    # zm[1, 1] = 2
    # zm[2, 1] = 3
    # zm[3, 1] = 4

# Set the weights
c = 2
w = np.ones(Nrv) * c


# Generate distributions for each element in z and sample
Ns = 50

# jpdf = generate_distributions(zm)
    
pdfs = []

for i, z in enumerate(zm):
    pdfs.append(cp.Normal(z[0], z[1]))

jpdf = cp.J(*pdfs)

# generate Z
Z = jpdf.sample(Ns)
# evaluate the model
Y = linear_model(w, Z.transpose())


# start widgets for scatter plots
from ipywidgets import FloatSlider, VBox
import ipywidgets

# Create array of plots
f, ax = plt.subplots(int(Nrv/2), int(Nrv/2),sharey=True)

weight_sliders=[]
for k in range(Nrv):
    wtitle = 'w' + str(k)
    weight_sliders.append(FloatSlider(description=wtitle, min=1, max=5, value=2))


def update_computations_and_plot(w0,w1,w2,w3):
    w=np.array([w0,w1,w2,w3])
    
    Y = linear_model(w, Z.transpose())
    
    for k in range(Nrv):
        Ztitle = 'Z' + str(k)
        if (k<Nrv/2):
            ax[0,k%2].clear()
            ax[0,k%2].scatter(Z[k,:],Y[:])
        else:
            ax[1,k%2].clear()
            ax[1,k%2].scatter(Z[k,:],Y[:])


ipywidgets.interactive(update_computations_and_plot,w0=weight_sliders[0],
                       w1=weight_sliders[1],w2=weight_sliders[2],w3=weight_sliders[3])

# end widgets for scatter plots



