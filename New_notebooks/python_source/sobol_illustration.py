'''
Updated Apr, 2018
@author: leifh
'''

%matplotlib nbagg
import ipywidgets as widgets
import matplotlib.pyplot as plt
import os, sys, inspect
# Use this if you want to include modules from a subfolder
cmd_subfolder = os.path.realpath(os.path.abspath(os.path.join(os.path.split(inspect.getfile( inspect.currentframe() ))[0],"python_source")))
if cmd_subfolder not in sys.path:
     sys.path.insert(0, cmd_subfolder)

from interactive_sobol import update_Sobol


w_slider = widgets.IntSlider(min=1, max=12, value=2, description='Samples')
smpl_list=['C','NC','K','R','RG','NG','L','S','H','M']
widgets.interactive(update_Sobol, N=w_slider,Sm1=smpl_list,Sm2=smpl_list,Sm3=smpl_list)



