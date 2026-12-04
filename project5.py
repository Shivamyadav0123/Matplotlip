
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Employee_ID": list(range(101, 116)),
    "Salary": [18000, 22000, 25000, 28000, 30000,
               32000, 35000, 38000, 42000, 45000,
               48000, 52000, 60000, 75000, 95000],
    "Experience": [0, 1, 1, 2, 2, 3, 3, 4, 4, 5,
                   5, 6, 7, 9, 12]
}

df = pd.DataFrame(data)

# 1. Salary statistics
print("Mean Salary:", df["Salary"].mean())
print("Median Salary:", df["Salary"].median())
print("Minimum Salary:", df["Salary"].min())
print("Maximum Salary:", df["Salary"].max())

# 2. Employees earning more than 40000
high_salary = df[df["Salary"] > 40000]

print("\nEmployees Earning More Than ₹40,000:")
print(high_salary[["Employee_ID", "Salary"]])
print("Employee Count:", len(high_salary))

# 3. Histogram
plt.figure(figsize=(9, 6))

plt.hist(
    df["Salary"],
    bins=5,
    color="skyblue",
    edgecolor="black"
)

plt.title("Employee Salary Distribution")
plt.xlabel("Salary (₹)")
plt.ylabel("Number of Employees")

plt.grid(axis="y", linestyle="--", alpha=0.6)

plt.tight_layout()
plt.savefig("task5.png")
plt.show()

# Conclusion
print("\nConclusion:")
print("Most salaries are concentrated in the lower-to-middle")
print("salary ranges compared with the highest salaries.")