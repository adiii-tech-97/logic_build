import pandas as pd

data = {
    "Emp_ID": [101, 102, 103, 104, 105, 106, 107],
    "Name": ["Amit", "Sneha", "Rahul", "Priya", "Rohit", "Neha", "Akash"],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "IT", "Finance"],
    "Salary": [40000, 50000, 35000, 60000, 45000, 55000, 30000],
    "Age": [25, 28, 24, 30, 26, 29, 23],
    "Experience": [2, 4, 1, 6, 3, 5, 1]
}

df = pd.DataFrame(data)
print(df)


#1.	Display the first 5 records
print(df.head())

#2.Display the last 3 records
print(df.tail(3))

#3.	Display dataset information
print(df.info())

#4.Find the average salary
print(df["Salary"].mean())

#5.Find the maximum salary
print(df["Salary"].max())

#6.	Find the minimum salary
print(df["Salary"].min())

#7.Filter employees with salary greater than 40,000
result = df[
    (df["Salary"]>40000)
]
print(result)

#8.	Display only IT department employees
dep = df[
    (df["Department"] == "IT")
]
print(dep)

#9.Sort employees by salary in descending order

print(df["Salary"].sort_values(ascending = False))

#10.Find the average salary department-wise
print(df.groupby("Department")["Salary"].mean())