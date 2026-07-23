# Program to show basic seaborn plot
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

data = {
    "Subject": ["Math", "Science", "English", "Math", "Science", "English"],
    "Marks": [85, 78, 90, 92, 88, 85]
}
df = pd.DataFrame(data)

sns.barplot(x="Subject", y="Marks", data=df)
plt.title("Average Marks per Subject")
plt.savefig("seaborn_plot.png")
plt.show()
