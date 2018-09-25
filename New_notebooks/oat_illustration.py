'''
Created on Jun 23, 2017
Updated Oct 25, 2017
Updated Apr, 2018
@author: leifh
'''

# Module to illustrate the shortcomings of the One factor At the Time
# algorithm.
# To avoid the usage of the Gamma-function, a recursive 
# formulation was implemented. 
# See https://en.wikipedia.org/wiki/N-sphere#Recurrences

%matplotlib nbagg
import ipywidgets as widgets
import matplotlib.pyplot as plt
import interactive_pie
from interactive_pie import update_pie

plt.suptitle('Why you should avoid "one factor at the time" in higher dimensions.')
w_dim = widgets.IntSlider(min=1, max=20, value=2, description='Dimensions')
widgets.interactive(update_pie, Ndim=w_dim)



