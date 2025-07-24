# matplotlib_functions_explained.py
"""
This file explains the most important functions in matplotlib.pyplot
with simple examples and explanations.
"""

import matplotlib.pyplot as plt
import numpy as np

# 1. Line Plot
x = [1, 2, 3, 4]
y = [10, 20, 25, 30]
plt.plot(x, y, label='Line', color='blue', linestyle='--', marker='o')
plt.title("Line Plot Example")
plt.xlabel("X Axis")
plt.ylabel("Y Axis")
plt.legend()
plt.grid(True)
plt.show()

# 2. Bar Chart
categories = ['A', 'B', 'C']
values = [5, 7, 3]
plt.bar(categories, values, color='orange')
plt.title("Bar Chart Example")
plt.show()

# 3. Scatter Plot
plt.scatter([1, 2, 3], [5, 10, 7], color='green')
plt.title("Scatter Plot Example")
plt.show()

# 4. Histogram
data = [1, 1, 2, 3, 3, 3, 4, 5, 5]
plt.hist(data, bins=5, color='purple')
plt.title("Histogram Example")
plt.show()

# 5. Pie Chart
labels = ['A', 'B', 'C']
sizes = [40, 35, 25]
plt.pie(sizes, labels=labels, autopct='%1.1f%%')
plt.title("Pie Chart Example")
plt.show()

# 6. Axis Customization
plt.plot(x, y)
plt.title("Custom Axis Example")
plt.xlabel("X Label")
plt.ylabel("Y Label")
plt.xlim(0, 5)
plt.ylim(0, 40)
plt.grid(True)
plt.show()

# 7. Subplot Example
plt.subplot(1, 2, 1)
plt.plot(x, y)
plt.title("Left Plot")

plt.subplot(1, 2, 2)
plt.bar(categories, values)
plt.title("Right Plot")
plt.tight_layout()
plt.show()

# 8. Save Figure
plt.plot(x, y)
plt.title("Save This Plot")
plt.savefig("saved_plot.png")
plt.close()

# 9. Style Example
print("Available styles:", plt.style.available)
plt.style.use('ggplot')
plt.plot(x, y)
plt.title("Styled Plot - ggplot")
plt.show()

# 10. Error Bar Example
plt.errorbar(x, y, yerr=2, fmt='o', color='black', ecolor='red')
plt.title("Error Bar Example")
plt.show()

# 11. Boxplot
sample_data = [np.random.normal(0, std, 100) for std in range(1, 4)]
plt.boxplot(sample_data)
plt.title("Boxplot Example")
plt.show()

# 12. Fill Between Example
y1 = [2, 3, 4, 5, 6]
y2 = [1, 2, 2, 3, 4]
x = [1, 2, 3, 4, 5]
plt.fill_between(x, y1, y2, color='lightblue')
plt.title("Fill Between Example")
plt.show()

# 13. Imshow Example
matrix = np.random.rand(5, 5)
plt.imshow(matrix, cmap='viridis')
plt.colorbar()
plt.title("Imshow Example")
plt.show()