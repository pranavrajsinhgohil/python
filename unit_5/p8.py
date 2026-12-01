'''8. Write a program to plot line bar histogram and
pie charts using Python.'''

import matplotlib.pyplot as plt

# Data
names = ['A', 'B', 'C', 'D']
marks = [70, 85, 60, 90]

#Bar Chart
plt.bar(names, marks)
plt.title("Bar Chart")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

#Histogram
plt.hist(marks, bins=5)
plt.title("Histogram")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

#Pie Chart
plt.pie(marks, labels=names, autopct='%1.1f%%')
plt.title("Pie Chart")
plt.show()