import matplotlib.pyplot as plt
import numpy as np
x=np.linspace(0, 10, 100)
y1=np.sin(x)
y2=np.cos(x)
plt.plot(x, y1,'b-',x,y2,'r--',color='red')
plt.xlabel('x')
plt.ylabel('y')
plt.title("Multiple lines in a single plot call")
plt.legend()
plt.grid()
plt.show()
plt.pause(10)