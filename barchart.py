# import matplotlib.pyplot as plt
# name=["Shivam","Shubh","Ritika","Prajjwal"]
# marks=[40,30,20,50]
# plt.title("Student Data")
# plt.xlabel("Name")
# plt.ylabel("Marks")
# plt.bar(name,marks,color="pink",width=0.50)
# plt.show()

# import matplotlib.pyplot as plt
# name=["Shivam","Shubh","Ritika","Prajjwal"]
# marks=[40,30,20,50]
# plt.title("Student Data")
# plt.xlabel("Name")
# plt.ylabel("Marks")
# plt.grid(True)
# plt.scatter(name,marks)
# plt.show()

# import matplotlib.pyplot as plt
# marks=[40,40,30,20,50]
# plt.title("Student Data")
# plt.xlabel("Name")
# plt.ylabel("Marks")
# plt.hist(marks)
# plt.show()

# import matplotlib.pyplot as plt
# name=["Shivam","Shubh","Ritika","Prajjwal","Anshul","Ankit"]
# marks=[40,30,20,50,60,70]
# plt.title("Student Data")
# plt.pie(marks,labels=name,autopct="%1.1f%%")
# plt.show()

import matplotlib.pyplot as plt
name=["Shivam","Shubh","Ritika","Prajjwal","Anshul","Ankit"]
marks=[40,30,20,50,60,70]
plt.title("Student Data")
plt.pie(marks,labels=name,autopct="%1.1f%%")
plt.show()

# import matplotlib.pyplot as plt
# flip=[10000,12000,13000,14000]
# ama=[11000,12000,12500,15000]
# month=["jan","feb","march","april"]
# plt.plot(month,ama,label="ama")
# plt.plot(month,flip,label="flip")
# plt.legend()
# plt.show()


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

plt.pie(
    sizes,
    labels=labels,
    colors=colors,
    autopct="%1.1f%%",
    
)

plt.title("Pass vs Fail Students")
plt.show()