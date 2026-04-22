import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Student": ["S1","S2","S3","S4","S5","S6","S7","S8"],
    "Dept": ["CSE","IT","ECE","CSE","IT","ECE","CSE","IT"],
    "CGPA": [8.5,7.8,6.9,9.1,8.0,7.2,8.8,7.5],
    "Aptitude": [80,70,65,90,75,60,85,72],
    "Placed": [1,1,0,1,1,0,1,0],
    "Salary": [6,5,0,8,7,0,9,0],
    "Date": ["2024-01-10","2024-02-12","2024-01-18","2024-03-05",
             "2024-02-20","2024-01-25","2024-03-15","2024-02-28"]
}

df = pd.DataFrame(data)

df["Date"] = pd.to_datetime(df["Date"])
df.fillna(0, inplace=True)
df.drop_duplicates(inplace=True)

print("Dataset:\n", df)

cgpa_arr = np.array(df["CGPA"])
print("\nAverage CGPA:", np.mean(cgpa_arr))
print("Max CGPA:", np.max(cgpa_arr))

placed_students = df[df["Placed"] == 1]
print("\nPlaced Students:\n", placed_students)

sorted_salary = df.sort_values("Salary", ascending=False)
print("\nSorted by Salary:\n", sorted_salary)

dept_avg = df.groupby("Dept")["Salary"].mean()
print("\nAverage Salary by Dept:\n", dept_avg)

pivot = pd.pivot_table(df, values="Salary", index="Dept", aggfunc="mean")
print("\nPivot Table:\n", pivot)

df["Month"] = df["Date"].dt.month
monthly = df.groupby("Month")["Placed"].sum()
print("\nMonthly Placements:\n", monthly)

df.to_csv("placement_data.csv", index=False)

plt.plot(df["CGPA"], df["Salary"], marker='o')
plt.xlabel("CGPA")
plt.ylabel("Salary")
plt.title("CGPA vs Salary")
plt.savefig("cgpa_salary.png")
plt.show()

dept_avg.plot(kind="bar")
plt.title("Average Salary by Department")
plt.savefig("dept_salary.png")
plt.show()

placement_counts = df["Placed"].value_counts()
plt.pie(placement_counts, labels=["Placed","Not Placed"], autopct="%1.1f%%")
plt.title("Placement Distribution")
plt.savefig("placement_pie.png")
plt.show()

plt.hist(df["CGPA"], bins=5)
plt.title("CGPA Distribution")
plt.savefig("cgpa_hist.png")
plt.show()