import matplotlib.pyplot as plt
import numpy as np

np.random.seed(0)

xvalues=np.random.randint(10,size = 5)
yvalues=np.linspace(3,9,5)

plt.plot(xvalues,yvalues)

plt.show()