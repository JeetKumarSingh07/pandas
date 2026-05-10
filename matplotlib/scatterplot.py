import matplotlib.pyplot as plt

hours = [1, 2, 3, 4, 5]
scores = [10, 23, 15, 27, 30]

# Correct marker symbol
plt.scatter(hours, scores, color='green', marker='o')

plt.title("Study Hours vs Scores")
plt.xlabel("Hours Studied")
plt.ylabel("Scores Obtained")
plt.grid(True)
plt.tight_layout()
plt.show()
