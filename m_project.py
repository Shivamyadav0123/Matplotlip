import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
a=pd.read_excel("minor_project.xlsx")
#print(a)
#1 Question
#Display shape, columns, data types, first 10 rows, summary statistics, missing values, and duplicate Order_ID count.
#  Clean missing or duplicate records if found.

df=pd.DataFrame(a)
b=df.shape
# print(b)
print(df.columns.tolist())
print(df.dtypes)
print(df.head(10))
print(df.describe())
print(df.isna().sum())
print(df.duplicated())
print(df["Order_ID"].count())

#2 question
#Convert Order_Date to datetime if needed. 
# Create Profit_Margin_Pct = Profit_INR / Net_Sales_INR * 100, handling zero denominators safely. 
# Create Month_Number to preserve calendar order.

Create_Profit_Margin_Pct=df["Profit_INR"]/df["Net_Sales_INR"]*100
print(Create_Profit_Margin_Pct)

month_number=({
    "jan":1,
    "feb":2,
    "mac":3,
    "Apr":4,
    "may":5,
    "jun":6,
    "jul":7,
    "Aug":8,
    "seb":9,
    "Oct":10,
    "Nov":11,
    "Dec":12,
})
df["Month_Number"]=pd.to_datetime(df["Month"],format="%b").dt.month
print(df["Month_Number"])

#3 question
# Calculate total Net Sales, total Profit, total Orders, total Units, average Order Value,
#  average Customer Rating, and Return Rate. Show a neat Pandas summary.

Calculate_total_Net_Sales=df["Net_Sales_INR"].sum()
print(Calculate_total_Net_Sales)

Total_Profit=df["Profit_INR"].sum()
print(Total_Profit)

total_Orders=df["Order_ID"].count()
print(total_Orders)

total_Units=df["Units"].sum()
print(total_Units)

average_Order_Value=df["Order_ID"].count()
print(average_Order_Value)

average_Customer_Rating=df["Customer_Rating"].sum()
print(average_Customer_Rating)

Return_Rate=df["Returned"].count()
print(Return_Rate)

# 4Question
# Group by month and calculate Net_Sales_INR and Profit_INR totals. 
# Plot sales and profit as two lines in one chart or separate subplots.
# Add title, labels, markers, colors, grid, and legend.

a=df.groupby("Month")["Net_Sales_INR"].sum()
b=df.groupby("Month")["Profit_INR"].sum()
plt.plot(a.index,a.values,marker="o",color="green")
plt.plot(b.index,b.values,marker="o",color="blue")
plt.title("Analyze monthly sales and profit")
plt.xlabel("Month")
plt.ylabel("Net and Profit Sales")
plt.grid()
plt.legend()
plt.show()

#5 question
#Group by Product and calculate total net sales, profit, units sold, and average rating.
# Sort by net sales descending. Plot top 8 products in a bar chart. 
import pandas as pd
import matplotlib.pyplot as plt
a = df.groupby("Product")["Net_Sales_INR"].sum()
print(a)
profit = df["Profit_INR"].sum()
print("Total Profit:", profit)
units_sold = df["Unit_Price_INR"].sum()
print("Units Sold:", units_sold)
average_rating = df["Customer_Rating"].mean()
print("Average Rating:", average_rating)
net_sales = a.sort_values(ascending=False)
print(net_sales)
top_8 = net_sales.head(8)
print(top_8)
plt.figure(figsize=(12, 6))
plt.bar(top_8.index, top_8.values, color="green")
plt.title("Find best-selling products")
plt.xlabel("Product")
plt.ylabel("Net Sales (INR)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


#6 Question
#Group by City and calculate net sales, profit, order count, and average rating.
#Sort cities by net sales. Create a horizontal bar chart and set suitable axis limits and ticks.
import pandas as pd
import matplotlib.pyplot as plt
a = df.groupby("City")["Net_Sales_INR"].sum()
print(a)
profit = df["Profit_INR"].sum()
print("Total Profit:", profit)
order_count = df["Order_ID"].nunique()
print("Total Orders:", order_count)
average_rating = df["Customer_Rating"].mean()
print("Average Rating:", average_rating)
Sort_cities = df.groupby("City")["Net_Sales_INR"].sum().sort_values()
print(Sort_cities)
plt.figure(figsize=(10, 6))
plt.barh(
    Sort_cities.index,
    Sort_cities.values,
    color="skyblue",
    edgecolor="black"
)
plt.title("Compare city performance")
plt.xlabel("Total Net Sales")
plt.ylabel("City")
plt.tight_layout()
plt.show()


# #7 Question
# #Calculate each Category's share of total Net Sales. 
# #Create a pie chart with labels, autopct='%1.1f%%', distinct colors, and startangle=90.
# #Change individual category label colors using the texts returned by plt.pie().
import pandas as pd
import matplotlib.pyplot as plt
category_sales = df.groupby("Category")['Net_Sales_INR'].sum().reset_index()
print(category_sales)
total_sales = category_sales['Net_Sales_INR'].sum()
print("Total Sales:", total_sales)
sales_share = (category_sales['Net_Sales_INR'] / total_sales) * 100
plt.figure(figsize=(8, 6))
plt.pie(
    sales_share,
    labels=category_sales['Category'],
    autopct='%1.1f%%',
    colors=['skyblue', 'orange', 'lightgreen', 'pink', 'yellow'],
    startangle=90
)
plt.title("Analyze category revenue share")
plt.show()
print(sales_share)

#8 Question
#Compare total net sales and order counts across Sales_Channel. 
#Identify the best channel using Pandas.
#Plot a bar chart with title, labels, colors, grid, and legend.
import pandas as nd
import matplotlib.pyplot as plt
total_net_sales=df["Net_Sales_INR"].sum()
print(total_net_sales)
order_counts=df["Order_ID"].count()
print(order_counts)
across_Sales_Channel=df["Sales_Channel"].count()
print(across_Sales_Channel)
best_channel = df.groupby("Sales_Channel")["Net_Sales_INR"].sum()
best_channel = best_channel.sort_values(ascending=False)
print(best_channel)
print("Best Sales Channel:", best_channel.idxmax())
print("Highest Sales:", best_channel.max())
plt.figure(figsize=(10, 6))
plt.bar(
    best_channel.index,
    best_channel.values,
    color=['green', 'skyblue', 'orange', 'red'],
    label='Total Net Sales',
    edgecolor='black'
)
plt.title("Compare sales channels", fontsize=15)
plt.xlabel("Sales Channel")
plt.ylabel("Total Net Sales (INR)")
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.legend()
plt.tight_layout()
plt.show()

#9 Question
#Calculate rating counts and average rating by Product and by City.
#Create a histogram of Customer_Rating using bins=5.
#Explain the overall rating distribution.
import pandas as pd
import matplotlib.pyplot as plt
rating_count = df["Customer_Rating"].value_counts().sort_index()
print("Rating Distribution:")
print(rating_count)
rating_percentage = (
    df["Customer_Rating"].value_counts(normalize=True).sort_index() * 100
)
print("\nRating Percentage:")
print(rating_percentage.round(2))
average_rating = df["Customer_Rating"].mean()
print("\nOverall Average Rating:", round(average_rating, 2))
print("Minimum Rating:", df["Customer_Rating"].min())
print("Maximum Rating:", df["Customer_Rating"].max())
plt.figure(figsize=(8, 5))
bars = plt.bar(
    rating_count.index,
    rating_count.values,
    color="skyblue",
    edgecolor="black",
    label="Rating Count"
)
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height,
        str(int(height)),
        ha="center",
        va="bottom"
    )
plt.title("Understand customer satisfaction")
plt.xlabel("Customer Rating")
plt.ylabel("Number of Customers")
plt.xticks(rating_count.index)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()
plt.show()

#10 Question
#Group by Discount_Rate and calculate total net sales, total profit, and average profit margin.
#Identify the discount level with the highest total profit.
# #Present findings using a bar chart.
import pandas as pd
import matplotlib.pyplot as plt
discount_profit = df.groupby("Discount_Rate")["Profit_INR"].sum()
discount_profit = discount_profit.sort_values(ascending=False)
print("Discount-wise Total Profit:")
print(discount_profit)
best_discount = discount_profit.idxmax()
highest_profit = discount_profit.max()
print("Highest Profit Discount Level:", best_discount)
print("Highest Total Profit:", highest_profit)
plt.figure(figsize=(10, 6))
bars = plt.bar(
    discount_profit.index.astype(str),
    discount_profit.values,
    color="skyblue",
    edgecolor="black",
    label="Total Profit"
)
bars[0].set_color("green")
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height,
        f'{height:,.0f}',
        ha="center",
        va="bottom",
        fontsize=9
    )
plt.title("Investigate discounts", fontsize=14)
plt.xlabel("Discount Rate")
plt.ylabel("Total Profit (INR)")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()
plt.show()

#11 Question
#Compare returned vs non-returned orders. 
#Calculate order counts and net sales by Returned status.
#Calculate return rate by Product and identify products with the highest return rates.
import pandas as pd
import matplotlib.pyplot as plt
return_analysis = df.groupby("Returned").agg({
    "Order_ID": "nunique",
    "Net_Sales_INR": "sum"
})
print(return_analysis)
total_orders = df.groupby("Product")["Order_ID"].nunique()
returned_orders = df[df["Returned"] == "Returned"].groupby("Product")["Order_ID"].nunique()
return_rate = (returned_orders / total_orders * 100).fillna(0)
return_rate = return_rate.sort_values(ascending=False)
print(return_rate)
top5 = return_rate.head(5)
plt.figure(figsize=(8, 5))
plt.bar(top5.index, top5.values, color="orange")
for i, value in enumerate(top5.values):
    plt.text(i, value, f"{value:.1f}%", ha="center")
plt.title("Study returned orders")
plt.xlabel("Product")
plt.ylabel("Return Rate (%)")
plt.xticks(rotation=45)
plt.grid(axis="y", alpha=0.4)
plt.tight_layout()
plt.show()

#12 Question
#Calculate average Shipping_Days by City and Sales_Channel.
#Identify the slowest city and channel.
#Create a bar chart of average shipping days by city.
import pandas as pd
import matplotlib.pyplot as plt
city_shipping = df.groupby("City")["Shipping_Days"].mean().sort_values(ascending=False)
print("City-wise Shipping Days:")
print(city_shipping)
channel_shipping = df.groupby("Sales_Channel")["Shipping_Days"].mean().sort_values(ascending=False)
print("\nChannel-wise Shipping Days:")
print(channel_shipping)
print("Slowest City:", city_shipping.idxmax())
print("Slowest City Average Days:", round(city_shipping.max(), 2))
print("Slowest Channel:", channel_shipping.idxmax())
print("Slowest Channel Average Days:", round(channel_shipping.max(), 2))
plt.figure(figsize=(10, 6))
bars = plt.bar(
    city_shipping.index,
    city_shipping.values,
    color="orange",
    edgecolor="black"
)
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height,
        f"{height:.1f}",
        ha="center",
        va="bottom"
    )
plt.title("Analyze shipping performance")
plt.xlabel("City")
plt.ylabel("Average Shipping Days")
plt.xticks(rotation=45)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()

#13 Question
#Create a scatter plot with Units on X-axis and Net_Sales_INR on Y-axis.
#Discuss the relationship.
#Calculate a Pandas correlation matrix for Units, Unit_Price_INR, Net_Sales_INR, Profit_INR, Customer_Rating, and Shipping_Days.
import pandas as pd
import matplotlib.pyplot as plt
plt.figure(figsize=(8, 5))
plt.scatter(df["Units"], df["Net_Sales_INR"], color="green", alpha=0.6)
plt.title("Study units, sales, and ratings")
plt.xlabel("Units")
plt.ylabel("Net Sales (INR)")
plt.grid(True, alpha=0.4)
plt.show()

#14 Question
#Create one figure with 4 subplots (2 rows × 2 columns):
#(1) monthly net sales line plot, (2) top 8 products bar chart, (3) 
#customer rating histogram, (4) category revenue-share pie chart. 
#Give each subplot a title and suitable labels. Use figsize, plt.tight_layout(), 
#and save as retail_dashboard.png with dpi=300.

import pandas as pd
import matplotlib.pyplot as plt
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
monthly_sales = df.groupby(df["Order_Date"].dt.to_period("M"))["Net_Sales_INR"].sum()
top8 = df.groupby("Product")["Net_Sales_INR"].sum().nlargest(8)
category_sales = df.groupby("Category")["Net_Sales_INR"].sum()
fig, ax = plt.subplots(2, 2, figsize=(14, 10))
ax[0, 0].plot(monthly_sales.index.astype(str), monthly_sales.values,
              marker='o', color='blue')
ax[0, 0].set_title("Monthly Net Sales")
ax[0, 0].set_xlabel("Month")
ax[0, 0].set_ylabel("Net Sales (INR)")
ax[0, 0].tick_params(axis='x', rotation=45)
ax[0, 1].bar(top8.index, top8.values, color='green')
ax[0, 1].set_title("Top 8 Products by Net Sales")
ax[0, 1].set_xlabel("Product")
ax[0, 1].set_ylabel("Net Sales (INR)")
ax[0, 1].tick_params(axis='x', rotation=45)
ax[1, 0].hist(df["Customer_Rating"].dropna(),
              bins=5, color='orange', edgecolor='black')
ax[1, 0].set_title("Customer Rating Distribution")
ax[1, 0].set_xlabel("Customer Rating")
ax[1, 0].set_ylabel("Frequency")
ax[1, 1].pie(category_sales, labels=category_sales.index,
             autopct='%1.1f%%', startangle=90)
ax[1, 1].set_title("Category Revenue Share")
plt.tight_layout()
plt.savefig("retail_dashboard.png", dpi=300, bbox_inches="tight")
plt.show()

#15 Question
#Write 5 evidence-based findings, including best product, 
#best city, best sales channel, return-rate concern, 
#and one recommendation to improve sales or customer satisfaction.

best_product = df.groupby("Product")["Net_Sales_INR"].sum().idxmax()
print("1. Best Product:", best_product)
best_city = df.groupby("City")["Net_Sales_INR"].sum().idxmax()
print("2. Best City:", best_city)
best_channel = df.groupby("Sales_Channel")["Net_Sales_INR"].sum().idxmax()
print("3. Best Sales Channel:", best_channel)
return_rate = (
    df[df["Returned"] == "Returned"].groupby("Product")["Order_ID"].nunique()
    / df.groupby("Product")["Order_ID"].nunique() * 100
).fillna(0)
high_return_product = return_rate.idxmax()
print("4. Highest Return Rate Product:", high_return_product)
print("Return Rate:", round(return_rate.max(), 2), "%")
average_rating = df["Customer_Rating"].mean()
print("5. Recommendation:")
if return_rate.max() > 20:
    print("Improve product quality and inspect products with high return rates.")
elif average_rating < 3.5:
    print("Improve customer service and product quality to increase satisfaction.")
else:
    print("Focus on promoting best-selling products and expanding the best sales channel.")














