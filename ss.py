# Tasks

# 1. Calculate total sales for each product category.
# 2. Identify the month with the highest total sales.
# 3. Create a line plot showing monthly sales for all three categories.
# 4. Use different colors, markers, and line styles for each category.
# 5. Add a suitable title, X-axis label, Y-axis label, grid, and legend.
# 6. Display all 12 months on the X-axis.
# 7. Save the chart as "monthly_sales.png".

# import pandas as pd
# import matplotlib.pyplot as plt

# data = {
#     "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
#               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
#     "Electronics": [45000, 52000, 48000, 61000, 58000, 72000,
#                     68000, 75000, 82000, 90000, 105000, 120000],
#     "Clothing": [30000, 28000, 35000, 40000, 42000, 38000,
#                  45000, 48000, 50000, 62000, 75000, 85000],
#     "Furniture": [25000, 27000, 22000, 30000, 32000, 35000,
#                   33000, 40000, 38000, 42000, 50000, 65000]
# }

# df = pd.DataFrame(data)
# print(df[["Electronics", "Clothing","Furniture"]].sum())
# print(df[["Electronics", "Clothing","Furniture"]].sum(axis=1))
# plt.plot(
#     df[["Electronics", "Clothing","Furniture"]]
# )
# plt.ylabel("Total Sales")
# plt.xlabel("Month")
# plt.title("Sales Recod")
# plt.grid(True)
# plt.legend()
# plt.savefig("Record.png")
# plt.show()

#2
# import pandas as pd
# import matplotlib.pyplot as plt

# data = {
#     "Employee": ["Aman", "Priya", "Rahul", "Neha", "Rohit",
#                  "Sneha", "Vikas", "Pooja", "Arjun", "Simran",
#                  "Karan", "Meena"],
#     "Department": ["IT", "HR", "IT", "Sales", "HR", "Sales",
#                    "IT", "Finance", "Finance", "Sales", "HR", "Finance"],
#     "Performance": [88, 76, 92, 81, 69, 95, 74, 86, 91, 72, 84, 79],
#     "Projects_Completed": [5, 3, 7, 4, 2, 6, 3, 5, 8, 4, 5, 4]
# }

# df = pd.DataFrame(data)
# avg_p=df.groupby( "Department")["Performance"].mean()
# print("Average Performance")
# print(avg_p.round(2))
# print("highest Performance")
# print(avg_p.idxmax())
# print("Average Score",round(avg_p.max(),2))
# plt.figure(figsize=(9,5))
# color=["blue","orange","green","red"]
# plt.bar(avg_p.index,
#         avg_p.values,
#         color=color)
# plt.title("Recode")
# plt.xlabel("Department")
# plt.ylabel("Average Score")
# plt.grid(axis="y", linestyle="--",alpha=0.6)
# plt.tight_layout()
# plt.show()

# import pandas as pd
# import matplotlib.pyplot as plt

# data = {
#     "Category": ["Electronics", "Fashion", "Home Decor",
#                  "Books", "Beauty", "Sports"],
#     "Revenue": [250000, 180000, 120000, 50000, 90000, 60000],
#     "Orders": [420, 680, 300, 250, 510, 220]
# }

# df = pd.DataFrame(data)

# # 1. Total revenue
# total_revenue = df["Revenue"].sum()

# print("Total Revenue: ₹", total_revenue)

# # 2. Category with highest revenue
# top_category = df.loc[df["Revenue"].idxmax()]

# print("\nHighest Revenue Category:", top_category["Category"])
# print("Revenue: ₹", top_category["Revenue"])

# # 3. Percentage contribution
# df["Percentage"] = (
#     df["Revenue"] / total_revenue
# ) * 100

# print("\nRevenue Percentage by Category:")
# print(df[["Category", "Revenue", "Percentage"]].to_string(
#     index=False,
#     formatters={"Percentage": "{:.2f}%".format}
# ))

# # 4. Pie chart
# plt.figure(figsize=(9, 7))

# colors = [
#     "royalblue", "orange", "green",
#     "red", "purple", "gold"
# ]

# wedges, texts, autotexts = plt.pie(
#     df["Revenue"],
#     labels=df["Category"],
#     autopct="%1.1f%%",
#     colors=colors,
#     startangle=90
# )

# # 5. Change category label colors
# label_colors = [
#     "blue", "darkorange", "green",
#     "red", "purple", "brown"
# ]

# for text, color in zip(texts, label_colors):
#     text.set_color(color)

# # 6. Customize percentage text
# for text in autotexts:
#     text.set_color("white")
#     text.set_fontweight("bold")

# plt.title("Online Shopping Revenue Share")
# plt.axis("equal")
# plt.tight_layout()
# plt.show()

# # Conclusion
# print("\nConclusion:")
# print("Electronics contributes the most revenue.")
# print("Books contributes the least revenue.")

#5
# import pandas as pd
# import matplotlib.pyplot as plt

# data = {
#     "Employee_ID": list(range(101, 116)),
#     "Salary": [18000, 22000, 25000, 28000, 30000,
#                32000, 35000, 38000, 42000, 45000,
#                48000, 52000, 60000, 75000, 95000],
#     "Experience": [0, 1, 1, 2, 2, 3, 3, 4, 4, 5,
#                    5, 6, 7, 9, 12]
# }

# df = pd.DataFrame(data)

# # 1. Salary statistics
# print("Mean Salary:", df["Salary"].mean())
# print("Median Salary:", df["Salary"].median())
# print("Minimum Salary:", df["Salary"].min())
# print("Maximum Salary:", df["Salary"].max())

# # 2. Employees earning more than 40000
# high_salary = df[df["Salary"] > 40000]

# print("\nEmployees Earning More Than ₹40,000:")
# print(high_salary[["Employee_ID", "Salary"]])
# print("Employee Count:", len(high_salary))

# # 3. Histogram
# plt.figure(figsize=(9, 6))

# plt.hist(
#     df["Salary"],
#     bins=5,
#     color="skyblue",
#     edgecolor="black"
# )

# plt.title("Employee Salary Distribution")
# plt.xlabel("Salary (₹)")
# plt.ylabel("Number of Employees")

# plt.grid(axis="y", linestyle="--", alpha=0.6)

# plt.tight_layout()
# plt.show()

# # Conclusion
# print("\nConclusion:")
# print("Most salaries are concentrated in the lower-to-middle")
# print("salary ranges compared with the highest salaries.")

#1
# import pandas as pd
# import matplotlib.pyplot as plt

# data = {
#     "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
#               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
#     "Electronics": [45000, 52000, 48000, 61000, 58000, 72000,
#                     68000, 75000, 82000, 90000, 105000, 120000],
#     "Clothing": [30000, 28000, 35000, 40000, 42000, 38000,
#                  45000, 48000, 50000, 62000, 75000, 85000],
#     "Furniture": [25000, 27000, 22000, 30000, 32000, 35000,
#                   33000, 40000, 38000, 42000, 50000, 65000]
# }

# df = pd.DataFrame(data)

# # 1. Total sales by category
# categories = ["Electronics", "Clothing", "Furniture"]
# print("Total Sales by Category:")
# print(df[categories].sum())

# # 2. Find month with highest total sales
# df["Total_Sales"] = df[categories].sum(axis=1)
# best_month = df.loc[df["Total_Sales"].idxmax()]

# print("\nMonth with Highest Total Sales:")
# print(best_month["Month"])
# print("Total Sales:", best_month["Total_Sales"])

# # 3. Line plot
# plt.figure(figsize=(12, 6))

# plt.plot(df["Month"], df["Electronics"],
#          color="blue", marker="o", linestyle="-",
#          label="Electronics")

# plt.plot(df["Month"], df["Clothing"],
#          color="green", marker="s", linestyle="--",
#          label="Clothing")

# plt.plot(df["Month"], df["Furniture"],
#          color="red", marker="^", linestyle="-.",
#          label="Furniture")

# plt.title("Monthly Sales Performance Analysis")
# plt.xlabel("Month")
# plt.ylabel("Sales Revenue (₹)")
# plt.xticks(df["Month"])
# plt.grid(True, linestyle=":")
# plt.legend()
# plt.tight_layout()

# # 4. Save chart
# plt.savefig("monthly_sales.png", dpi=300)
# plt.show()

# # Conclusion
# print("\nConclusion:")
# print("Electronics has the highest annual sales.")
# print("December has the highest total monthly sales.")

#6
# import pandas as pd
# import matplotlib.pyplot as plt

# data = {
#     "Category": ["Electronics", "Fashion", "Home Decor",
#                  "Books", "Beauty", "Sports"],
#     "Revenue": [250000, 180000, 120000, 50000, 90000, 60000],
#     "Orders": [420, 680, 300, 250, 510, 220]
# }

# df = pd.DataFrame(data)

# # 1. Total revenue
# total_revenue = df["Revenue"].sum()

# print("Total Revenue: ₹", total_revenue)

# # 2. Category with highest revenue
# top_category = df.loc[df["Revenue"].idxmax()]

# print("\nHighest Revenue Category:", top_category["Category"])
# print("Revenue: ₹", top_category["Revenue"])

# # 3. Percentage contribution
# df["Percentage"] = (
#     df["Revenue"] / total_revenue
# ) * 100

# print("\nRevenue Percentage by Category:")
# print(df[["Category", "Revenue", "Percentage"]].to_string(
#     index=False,
#     formatters={"Percentage": "{:.2f}%".format}
# ))

# # 4. Pie chart
# plt.figure(figsize=(9, 7))

# colors = [
#     "royalblue", "orange", "green",
#     "red", "purple", "gold"
# ]

# wedges, texts, autotexts = plt.pie(
#     df["Revenue"],
#     labels=df["Category"],
#     autopct="%1.1f%%",
#     colors=colors,
#     startangle=90
# )

# # 5. Change category label colors
# label_colors = [
#     "blue", "darkorange", "green",
#     "red", "purple", "brown"
# ]

# for text, color in zip(texts, label_colors):
#     text.set_color(color)

# # 6. Customize percentage text
# for text in autotexts:
#     text.set_color("white")
#     text.set_fontweight("bold")

# plt.title("Online Shopping Revenue Share")
# plt.axis("equal")
# plt.tight_layout()
# plt.show()

# # Conclusion
# print("\nConclusion:")
# print("Electronics contributes the most revenue.")
# print("Books contributes the least revenue.")

#3
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "City": ["Lucknow", "Delhi", "Mumbai", "Pune", "Jaipur",
             "Kanpur", "Bhopal", "Patna", "Noida", "Agra"],
    "Satisfaction_Score": [82, 74, 91, 88, 67, 79, 85, 62, 94, 71],
    "Complaints": [45, 78, 32, 39, 67, 51, 41, 82, 28, 63],
    "Customers": [450, 720, 850, 610, 390, 520, 480, 350, 680, 420]
}

df = pd.DataFrame(data)

# 1. City with highest satisfaction
best_city = df.loc[df["Satisfaction_Score"].idxmax()]
print("Highest Satisfaction City:", best_city["City"])
print("Satisfaction Score:", best_city["Satisfaction_Score"])

# 2. City with highest complaints
worst_complaints = df.loc[df["Complaints"].idxmax()]
print("\nHighest Complaints City:", worst_complaints["City"])
print("Complaints:", worst_complaints["Complaints"])

# 3. Average satisfaction
average = df["Satisfaction_Score"].mean()
print("\nAverage Satisfaction:", round(average, 2))

# 4. Sort cities in descending order
df_sorted = df.sort_values(
    by="Satisfaction_Score", ascending=False
)

# 5. Horizontal bar chart
plt.figure(figsize=(10, 6))

colors = [
    "green", "blue", "orange", "purple", "red",
    "cyan", "gold", "pink", "brown", "gray"
]

plt.barh(
    df_sorted["City"],
    df_sorted["Satisfaction_Score"],
    color=colors
)

# Highest score at the top
plt.gca().invert_yaxis()

plt.title("City-Wise Customer Satisfaction")
plt.xlabel("Satisfaction Score")
plt.ylabel("City")

plt.xlim(0, 100)
plt.xticks(range(0, 101, 10))
plt.grid(axis="x", linestyle="--", alpha=0.6)

plt.tight_layout()
plt.show()

# Conclusion
print("\nConclusion:")
print("Noida has the highest satisfaction score.")
print("Patna has the highest number of complaints.")



