import matplotlib.pyplot as plt
import matplotlib.cm as cm
import matplotlib.colorbar as colorbar
import matplotlib.colors as mcolors
import numpy as np
students = ['A', 'B', 'C', 'D', 'E']
marks = [85, 90, 78, 92, 88]
norm=mcolors.Normalize(vmin=min(marks), vmax=max(marks))
cmap=cm.viridis
colors=cmap(norm(marks))
fig,ax=plt.subplots()
bars = ax.bar(students, marks, color=colors, edgecolor='black')
sm=cm.ScalarMappable(cmap=cmap, norm=norm)
sm.set_array([])
cbar=plt.colorbar(sm, ax=ax)
cbar.set_label('Marks/100')
ax.set_title("Bar Chart viridis")
ax.set(xlabel="Students")
ax.set_ylabel("Marks/100")
plt.show()