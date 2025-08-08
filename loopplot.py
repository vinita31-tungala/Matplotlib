import matplotlib.pyplot as plt
import numpy as np
x=np.linspace(0,10,100)
fuctions=[(np.sin(x),'sin(x)','blue'),(np.cos(x),'cos(x)','green'),(x**2,'x^2','brown')]
for func,label,color in fuctions:
    plt.plot(x,func,label=label,color=color)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Multiple lines using a loop')
plt.legend()
plt.grid()
plt.show()