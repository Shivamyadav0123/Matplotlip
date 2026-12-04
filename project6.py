import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Category": ["Electronics", "Fashion", "Home Decor",
                 "Books", "Beauty", "Sports"],
    "Revenue": [250000, 180000, 120000, 50000, 90000, 60000],
    "Orders": [420, 680, 300, 250, 510, 220]
}

df = pd.DataFrame(data)

# 1. Total revenue
total_revenue = df["Revenue"].sum()

print("Total Revenue: ₹", total_revenue)

# 2. Category with highest revenue
top_category = df.loc[df["Revenue"].idxmax()]

print("\nHighest Revenue Category:", top_category["Category"])
print("Revenue: ₹", top_category["Revenue"])

# 3. Percentage contribution
df["Percentage"] = (
    df["Revenue"] / total_revenue
) * 100

print("\nRevenue Percentage by Category:")
print(df[["Category", "Revenue", "Percentage"]].to_string(
    index=False,
    formatters={"Percentage": "{:.2f}%".format}
))

# 4. Pie chart
plt.figure(figsize=(9, 7))

colors = [
    "royalblue", "orange", "green",
    "red", "purple", "gold"
]

wedges, texts, autotexts = plt.pie(
    df["Revenue"],
    labels=df["Category"],
    autopct="%1.1f%%",
    colors=colors,
    startangle=90
)

# 5. Change category label colors
label_colors = [
    "blue", "darkorange", "green",
    "red", "purple", "brown"
]

for text, color in zip(texts, label_colors):
    text.set_color(color)

# 6. Customize percentage text
for text in autotexts:
    text.set_color("white")
    text.set_fontweight("bold")

plt.title("Online Shopping Revenue Share")
plt.axis("equal")
plt.tight_layout()
plt.savefig("task6.png")
plt.show()

# Conclusion
print("\nConclusion:")
print("Electronics contributes the most revenue.")
print("Books contributes the least revenue.")