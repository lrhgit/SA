'''
Updated Apr, 2018
@author: leifh
'''

%matplotlib nbagg
import ipywidgets as widgets
import matplotlib.pyplot as plt
import interactive_sobol
from interactive_sobol import update_Sobol


w_slider = widgets.IntSlider(min=1, max=12, value=2, description='Samples')
smpl_list=['C','NC','K','R','RG','NG','L','S','H','M']
widgets.interactive(update_Sobol, N=w_slider,Sm1=smpl_list,Sm2=smpl_list,Sm3=smpl_list)

