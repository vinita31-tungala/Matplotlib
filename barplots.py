import matplotlib.pyplot as plt
students=['A','B','C','D','E']
marks=[85,90,78,92,88]
colors=['red','blue','green','orange','purple']
bars=plt.bar(students,marks,color=colors,edgecolor='black',lw=3,width=0.5,hatch='--',align='center')
for bar in bars:
    height=bar.get_height()
    plt.text(bar.get_x()+bar.get_width()/2,height+0.5,str(height),ha='center',fontsize=10)
plt.title("Performance Bar Chart")
plt.xlabel("Students")
plt.ylabel("Marks/100")
plt.legend()
plt.grid(ls=':',lw=0.8)
plt.gca().set_facecolor('grey')
plt.tight_layout()
plt.show()