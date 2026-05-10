import matplotlib.pyplot as plt 
x= ['mon','tue','wed','thu','fri']
y=[10,15,13,17,20]
# plt.plot(x,y)
# plt.title("Daily Sales")
# plt.xlabel("dayss")
# plt.ylabel("sales")
# plt.show()

plt.plot(x,y,marker='o',markersize=20,markeredgewidth=3,markeredgecolor='green',linestyle='--',linewidth=4,color='purple',alpha=0.5,label='sales data')
plt.title("Daily sales")
plt.xlabel("days")
plt.ylabel("sales")
plt.legend()
plt.grid(color='green',linestyle=':',linewidth=2)
plt.show()