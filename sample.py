import matplotlib.pyplot as plt
import numpy as np
x=[1,2,3,4,5]
y=[10,20,30,40,50]
plt.figure(figsize=(10,6),dpi=100)
plt.plot(x,y,color='blue',linestyle=':',lw=4,marker='o',markerfacecolor='grey',markersize=8, markeredgecolor='black')
plt.title("Line Plot Referal",fontsize=16,ha='left',va='top',fontweight='bold',color='orange')
plt.xlabel("years of working",fontsize=12)
plt.gca().set_facecolor('indigo')
plt.gcf().set_facecolor('pink')
plt.ylabel("profit in millions",fontsize=12)
plt.grid(True,linestyle='--',lw=3,alpha=0.7)
plt.show()
