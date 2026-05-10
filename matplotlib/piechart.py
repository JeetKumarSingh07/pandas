import matplotlib.pyplot as plt
labels = ['Python', 'JavaScript', 'C++', 'Java', 'Ruby']
sizes = [45, 25, 15, 10, 5]
plt.pie(sizes, labels=labels, )
plt.pie(sizes, radius=0.7, colors=['#ff9999','#66b3ff','#99ff99','#ffcc99','#c2c2f0'])
plt.title("programming language popularity")
plt.show()