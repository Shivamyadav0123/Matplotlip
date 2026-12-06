# import matplotlib.pyplot as plt
# marks=[68,60,70,80,90]
# name=["Rohit","Aman","Anshul","Ankit","Shivam"]
# plt.xlabel("Marks")
# plt.ylabel("Student Name")
# plt.title("Student Record")
# plt.bar(marks,name)
# plt.show()

# Dataset

# import pandas as pd
# import matplotlib.pyplot as plt

# data = {
#     "Student": ["Aman", "Priya", "Rahul", "Neha", "Rohit",
#                 "Sneha", "Vikas", "Pooja", "Arjun", "Simran"],
#     "Study_Hours": [1, 2, 3, 4, 5, 2, 6, 3, 7, 5],
#     "Marks": [35, 45, 55, 70, 85, 50, 92, 60, 96, 80],
#     "Attendance": [65, 70, 75, 85, 95, 72, 98, 80, 99, 90]
# }

# df = pd.DataFrame(data)

# Tasks

# 1. "Study_Hours" aur "Marks" ka line plot banao.
# 2. Line ka color red, marker circle aur linestyle dashed rakho.
# 3. Chart ka title, X-axis label aur Y-axis label add karo.
# 4. Grid enable karo aur legend display karo.
# 5. Sabhi students ke marks ka bar chart banao. Har student ka naam X-axis par show hona chahiye.
# 6. Bar chart mein Y-axis ki limit 0 se 100 tak set karo aur ticks 20-20 ke gap par rakho.
# 7. Attendance ka histogram banao aur "bins=5" use karo.
# 8. Pass aur Fail students ka pie chart banao. Jinke marks 40 ya usse zyada hain, woh Pass hain.
# 9. Pie chart mein percentage "autopct="%1.1f%%"" se show karo. Pass aur Fail labels ke colors alag-alag rakho.
# 10. Har chart mein suitable title aur labels add karo aur "plt.show()" se display karo.

# Condition: Har chart ke liye alag figure banao. Pandas ka use sirf dataset banane ke liye karo; plotting Matplotlib se hi karni hai.

# import pandas as pd
# import matplotlib.pyplot as plt

# # Dataset
# data = {
#     "Student": ["Aman", "Priya", "Rahul", "Neha", "Rohit",
#                 "Sneha", "Vikas", "Pooja", "Arjun", "Simran"],
#     "Study_Hours": [1, 2, 3, 4, 5, 2, 6, 3, 7, 5],
#     "Marks": [35, 45, 55, 70, 85, 50, 92, 60, 96, 80],
#     "Attendance": [65, 70, 75, 85, 95, 72, 98, 80, 99, 90]
# }

# # Create DataFrame
# df = pd.DataFrame(data)


# # 1. LINE PLOT: Study Hours vs Marks
# plt.figure(figsize=(8, 5))
# plt.plot(
#     df["Study_Hours"],
#     df["Marks"],
#     color="red",
#     marker="o",
#     linestyle="--",
#     label="Study Hours vs Marks"
# )

# plt.title("Study Hours vs Marks")
# plt.xlabel("Study Hours")
# plt.ylabel("Marks")
# plt.grid(True)
# plt.legend()
# plt.show()

# import pandas as pd
# import matplotlib.pyplot as plt

# data = {
#     "Student": ["Aman", "Priya", "Rahul", "Neha", "Rohit",
#                 "Sneha", "Vikas", "Pooja", "Arjun", "Simran"],
#     "Study_Hours": [1, 2, 3, 4, 5, 2, 6, 3, 7, 5],
#     "Marks": [35, 45, 55, 70, 85, 50, 92, 60, 96, 80],
#     "Attendance": [65, 70, 75, 85, 95, 72, 98, 80, 99, 90]
# }

# df = pd.DataFrame(data)
# plt.bar(
#     df["Student"],
#     df["Marks"],
#     color="skyblue",
#     label="Student Marks"
# )
# plt.ylabel("Student Marks")
# plt.xlabel("Student Name")
# plt.title("Student Record")
# plt.show()

# 2. BAR CHART: Student Marks


import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Student": ["Aman", "Priya", "Rahul", "Neha", "Rohit",
                "Sneha", "Vikas", "Pooja", "Arjun", "Simran"],
    "Study_Hours": [1, 2, 3, 4, 5, 2, 6, 3, 7, 5],
    "Marks": [35, 45, 55, 70, 85, 50, 92, 60, 96, 80],
    "Attendance": [65, 70, 75, 85, 95, 72, 98, 80, 99, 90]
}

df = pd.DataFrame(data)
pass_count = (df["Marks"] >= 40).sum()
fail_count = (df["Marks"] < 40).sum()

labels = ["Pass", "Fail"]
sizes = [pass_count, fail_count]
colors = ["lightgreen", "salmon"]

plt.figure(figsize=(7, 7))

plt.subplot(2,2,4)
plt.pie(
    sizes,
    labels=labels,
    colors=colors,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Pass vs Fail Students")
plt.subplot(2,2,2)
plt.pie(
    sizes,
    labels=labels,
    colors=colors,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Pass vs Fail Students")

plt.subplot(2,2,1)
plt.plot(
    sizes,
    labels=labels,
    colors=colors,
    autopct="%1.1f%%",
    startangle=90,
    
)
plt.xlabel(text="helo")


plt.title("Pass vs Fail Students")
plt.subplot(2,2,3)
plt.pie(
    sizes,
    labels=labels,
    colors=colors,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Pass vs Fail Students")
plt.show()
# plt.figure(figsize=(10, 5))

# plt.bar(
#     df["Student"],
#     df["Marks"],
#     color="skyblue",
#     label="Student Marks"
# )

# plt.title("Marks of All Students")
# plt.xlabel("Student Names")
# plt.ylabel("Marks")
# plt.ylim(0, 100)
# plt.yticks(range(0, 101, 20))
# plt.legend()
# plt.show()


# # # 3. HISTOGRAM: Attendance
# plt.figure(figsize=(8, 5))

# plt.hist(
#     df["Attendance"],
#     bins=5,
#     color="orange",
#     edgecolor="black"
# )

# plt.title("Students' Attendance Distribution")
# plt.xlabel("Attendance (%)")
# plt.ylabel("Number of Students")
# plt.grid(axis="y", linestyle="--")
# plt.show()


# # 4. PIE CHART: Pass vs Fail
# pass_count = (df["Marks"] >= 40).sum()
# fail_count = (df["Marks"] < 40).sum()

# labels = ["Pass", "Fail"]
# sizes = [pass_count, fail_count]
# colors = ["lightgreen", "salmon"]

# plt.figure(figsize=(7, 7))

# plt.pie(
#     sizes,
#     labels=labels,
#     colors=colors,
#     autopct="%1.1f%%",
#     startangle=90
# )

# plt.title("Pass vs Fail Students")
# plt.show()
