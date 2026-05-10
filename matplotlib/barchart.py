import matplotlib.pyplot as plt

products = ['a', 'b', 'c', 'd', 'e']
sales = [100, 490, 500, 385, 630]

plt.barh(products, sales, color='orange', edgecolor='blue', height=0.5, alpha=0.7)
plt.title("Product Sales")
plt.xlabel("Sales")
plt.ylabel("Products")
plt.show()
