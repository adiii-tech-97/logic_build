Student_name = input("Enter Student Name:-")


Python_Marks = int(input("Enter Python Marks:-"))
Sql_Marks = int(input("Enter Sql Marks:-"))
Statistics_Marks = int(input("Enter Statistics Marks:-"))
Numpy_Marks = int(input("Enter Numpy Marks:-"))
Pandas_Marks = int(input("Enter Pandas Marks:-"))

Marks = []
Marks.append(Pandas_Marks)
Marks.append(Sql_Marks)
Marks.append(Statistics_Marks)
Marks.append(Numpy_Marks)
Marks.append(Pandas_Marks)
print(Marks)

Total_Marks = sum(Marks)
print(Total_Marks)

Average = Total_Marks / len(Marks)
print(Average)

print(max(Marks))

print(min(Marks))


if all(mark >= 35 for mark in Marks):
    print("Student Passed")
else:
    print("Student Failed")



if Average >= 90:
    Grade = "A+"

elif Average >= 80:
    Grade = "A"

elif Average >= 70:
    Grade = "B"

elif Average >= 60:
    Grade = "C"

elif Average >= 35:
    Grade = "D"

else:
    Grade = "Fail"

print("Student Grade:", Grade)