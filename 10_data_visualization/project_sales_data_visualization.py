# Mini Project: Sales Data Visualization
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Sales": [1200, 1500, 1000, 1800, 2200, 2000],
    "Expenses": [800, 900, 850, 1000, 1100, 1050]
}
df = pd.DataFrame(data)
df["Profit"] = df["Sales"] - df["Expenses"]

print(df)

plt.plot(df["Month"], df["Sales"], marker="o", label="Sales")
plt.plot(df["Month"], df["Expenses"], marker="o", label="Expenses")
plt.plot(df["Month"], df["Profit"], marker="o", label="Profit")

plt.title("Sales, Expenses and Profit")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.legend()
plt.savefig("sales_analysis.png")
plt.show()
