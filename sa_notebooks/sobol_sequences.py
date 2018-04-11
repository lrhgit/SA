# import modules
import numpy as np
import pandas as pd
import sobol_seq


# %matplotlib nbagg
import ipywidgets as widgets
import matplotlib.pyplot as plt

N=9

Sobol_sample = sobol_seq.i4_sobol_generate(2, 2**N)
numpy_sample = np.random.rand(2**N, 2)

print(Sobol_sample.shape)
print(numpy_sample.shape)
