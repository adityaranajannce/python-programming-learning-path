# Program to show bar chart and pie chart
import matplotlib.pyplot as plt

subjects = ["Math", "Science", "English"]
marks = [85, 78, 90]

plt.bar(subjects, marks, color="skyblue")
plt.title("Marks in each subject")
plt.savefig("bar_chart.png")
plt.show()

plt.pie(marks, labels=subjects, autopct="%1.1f%%")
plt.title("Marks Distribution")
plt.savefig("pie_chart.png")
plt.show()
