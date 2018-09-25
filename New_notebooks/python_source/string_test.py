import numpy as np

import re
r = re.compile("([a-zA-Z]+)([0-9]+)")


def update(kwargs):
    for elt in kwargs:
        pre,post =r.match(elt).groups()
        if (pre==string1):
            print(pre,post)
        else:
            print('blah')

k=4 #number of prms
strings=['a','alpha','delta']


a_lbls=[strings[0]+str(i) for i in np.arange(k)]
alpha_lbls=[strings[1]+str(i) for i in np.arange(k)]
delta_lbls=[strings[2]+str(i) for i in np.arange(k)]


update(alpha_lbls)
update(delta_lbls)







