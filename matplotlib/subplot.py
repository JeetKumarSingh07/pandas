import matplotlib.pyplot as plt 
x= [1,2,3,4,5]
y=[10,23,15,27,30]
plt.subplot(2,1,1)
plt.plot(x,y)
plt.title("First Subplot")

plt.subplot(1,2,2)
plt.bar(x,y,color='orange')
plt.title("Second Subplot")
plt.tight_layout()
plt.show()