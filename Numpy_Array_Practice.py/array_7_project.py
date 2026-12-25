import numpy as np

students = np.array([
    ["Umesh", 85, 90, 78],
    ["Rakesh", 72, 65, 80],    
    ["Amit", 90, 88, 95],    
    ["Priya", 55, 60, 58],    
    ["Neha", 92, 95, 90],    
    ["Rahul", 40, 35, 45],    
    ["Sneha", 76, 82, 79],    
    ["Kiran", 65, 70, 68] 
])


#1).
def display():
    for value in students:
        print(value)

display()

print("--------------------")

#2).
def display():
    for names in students:
        print(names[0])
display()

print("--------------------")

#3).
def display():
    for python_marks in students:
        print(python_marks[1])
print("python marks")
display()

print("--------------------")

#4).

def display():
    for SQL_Marks in students:
        print(SQL_Marks[2])
print("SQL Marks")
display()

print("--------------------")

#5).
def display():
    for numpy_marks in students:
        print(numpy_marks[3])
print("Numpy Marks")
display()

print("--------------------")

#6).
print("Total Students:-",len(students))

print("--------------------")

#7).

def display():
    for student in students:
        total = int(student[1]) + int(student[2])+ int(student[3])
        print(student[0], "=", total)

display()

print("--------------------")

#8).
def display():
    for student in students:
        total = int(student[1]) + int(student[2])+ int(student[3])
        avarage = total / 3
        print(student[0], "=",avarage)
display()

print("--------------------")

#9).
def display():
    max_marks = -1
    top_student=" "
    for student in students:
        python_marks = int(student[1])
        if python_marks > max_marks:
            max_marks=python_marks
            top_student = student[0]
    print(f"Highest Python Marks:{top_student}={max_marks}")
display()

print("--------------------")

#10).
def display():
    lowest_student = students[0][0]
    min_marks = int(students[0][1])

    for student in students[1:]:
        python_marks = int(student[1])
        if python_marks < min_marks:
            min_marks = python_marks
            lowest_student = student[0]

    print(f"Lowest Python marks: {lowest_student} = {min_marks}")

display()

print("---------------------")
#11).
def display():
    max_marks = -1
    top_student = ""
    for student in students:
        sql_marks = int(student[2])
        if sql_marks > max_marks:
            max_marks = sql_marks
            top_student = student[0]

    print(f"Highest SQL marks: {top_student} = {max_marks}")
display()

print("-----------------------")
#12
def display():
    lowest_student = students[0][0]
    min_marks = int(students[0][1])

    for student in students[1:]:
        sql_marks = int(student[2])
        if sql_marks< min_marks:
            min_marks = sql_marks
            lowest_student = student[0]

    print(f"Lowest SQL marks: {lowest_student} = {min_marks}")

display()


print("--------------------")

#13).
def display():
    max_marks = -1
    top_student = ""
    for student in students:
        numpy_marks = int(student[3])
        if numpy_marks > max_marks:
            max_marks = numpy_marks
            top_student = student[0]

    print(f"Highest numpy marks: {top_student} = {max_marks}")
display()

print("--------------------")

#14).
def display():
    lowest_student = students[0][0]
    min_marks = int(students[0][1])

    for student in students[1:]:
        numpy_marks = int(student[3])
        if numpy_marks< min_marks:
            min_marks = numpy_marks
            lowest_student = student[0]

    print(f"Lowest numpy marks: {lowest_student} = {min_marks}")

display()

print("--------------------")

#15).
def display():
    total=0
    for student in students:
        total = total+ int(student[1])/8
    print("python avarage:-",total)
display()

print("--------------------")

#16).
def display():
    total=0
    for student in students:
        total = total+ int(student[2])/8
    print("sql avarage:-",total)
display()


print("--------------------")

#17).
def display():
    total=0
    for student in students:
        total = total+ int(student[3])/8
    print("numpy avarage:-",total)
display()

print("--------------------")

#18).
highest = 0
name = ""

for student in students:
    marks = int(student[1])

    if marks > highest:
        highest = marks
        name = student[0]

print("Highest Python marks:", highest)
print("Student:", name)

print("--------------------")

#19).
lowest = 100
name = ""

for student in students:
    marks = int(student[1])

    if marks < lowest:
        lowest = marks
        name = student[0]

print("Lowest Python marks:", lowest)
print("Student:", name)

print("--------------------")

#20).
def display():
    highest = 0
    highest_name =" "
    for student in students:
        total = int(student[1])+int(student[2])+int(student[3])
        avarege = total/8


        if avarege > highest:
            highest = avarege
            highest_name = student[0]

    print("Highest overall avarage:-",highest_name)
    print(highest)
display()

print("--------------------")

#21).
def display():
    lowest = 100
    lowesr_name =" "
    for student in students:
        total=int(student[1])+int(student[2])+int(student[3])
        avarage = total/8

        if avarage < lowest:
            lowest = avarage
            lowest_name = student[0]
    print("lowest overall avarage:",lowest_name)
    print(lowest)
display()

print("--------------------")

#22).
def display():
    for student in students:
        if int(student[1]) >70:
            print(student[0])
display()

print("--------------------")

#23).
def display():
    for student in students:
        if int(student[2]) > 70:
            print(student[0])
display()

print("--------------------")

#24).
def display():
    for student in students:
        if int(student[3]) > 70:
            print(student[0])
display()

print("--------------------")

#25).
def display():
    for student in students:
        total = int(student[1])+int(student[2])+int(student[3])
        avarage = total/3

        if avarage > 75:
            print(student[0],avarage)
display()

print("--------------------")

#26).
def display():
   
    for student in students:
        if  int(student[1]) < 40 or int(student[2]) < 40 or int(student[3]) < 40:
            print(student[0])
display()

print("--------------------")

#27).
def display():
    for student in students:
        if int(student[1]) > 35:
            print(student[0])
    print("passing students:")
display()

print("--------------------")

#28).
def display():
    for student in students:
        if int(student[1]) < 35:
            print(student[0])
    print("No Any One Faild In Python")
display()


print("--------------------")

#29).
def display():
    for student in students:
        total=int(student[1])+int(student[2])+int(student[3])
        avarage=total/3
        if avarage > 40:
            print("Pass:",student[0])
        else:
            print("fail:",student[0])

display()

print("--------------------")

#30).
def display():
       for student in students:
            total=int(student[1])+int(student[2])+int(student[3])
            avarage=total/3
            if avarage > 40:
                print("Pass-",student[0])
            else:
                print("fail-",student[0])
    
display()


print("--------------------")

#31).
def display():
    total = 0
    count = 0

    for student in students:
        for marks in student[1:]:
            total += int(marks)
            count += 1

            average = total / count

    print("Average of all marks:",average)
display()


print("--------------------")

#32).
def display():
    python_marks = students[:, 1].astype(int)
    print(np.std(python_marks))
display()

print("--------------------")

#33)
def display():
    sql_marks = students[:,2].astype(int)
    print(np.std(sql_marks))
display()

print("--------------------")

#34).
def display():
    numpy_marks = students[:,3].astype(int)
    print(np.std(numpy_marks))
display()


print("--------------------")

#35).
def display():
    python_marks = students[:,1].astype(int)
    print(np.median(python_marks))
display()

print("--------------------")

#36).
def display():
    sql_marks = students[:,2].astype(int)
    print(np.median(sql_marks))
display()


print("--------------------")

#37).
def display():
    numpy_marks = students[:,3].astype(int)
    print(np.median(numpy_marks))
display()

print("--------------------")

#38).
def display():
    python_marks = students[:,1].astype(int)
    print(np.sort(python_marks))
display()

print("--------------------")

#39)
def display():
    python_marks = students[:,1].astype(int)
    print(np.sort(python_marks)[::-1])
display()

print("--------------------")

#40).
def display():
    python_marks = students[:,1].astype(int)
    print(np.argmax(python_marks))
display()

print("--------------------")

#41)
def display():
    python_marks = students[:,1].astype(int)
    print(np.argmin(python_marks))
display()

print("--------------------")

#42).
def display():
    python_marks = students[:,1].astype(int)
    bonus_marks=python_marks +5
    print("Python marks after bonus:", bonus_marks)
display()


print("--------------------")

#43).
def display():
    python_marks = students[:, 1].astype(int)

    python_marks[python_marks < 50] += 10

    print("Updated Python marks:", python_marks)

display()

print("--------------------")

#44).
def display():
    python_marks = students[:, 1].astype(int)
    result = python_marks > 70
    print(result)
display()

print("--------------------")

#45).
def display():
    python_marks = students[:, 1].astype(int)
    result = np.where(python_marks >= 40, "Pass", "Fail")
    print(result)

display()

print("--------------------")

#46)
def display():
    marks = students[:, 1:].astype(int)
    average = np.mean(marks, axis=1)
    new_array = marks[average > 70]
    print(new_array)
display()


print("--------------------")

#47).
def display():  
    marks = students[:, 1:].astype(int)
    average = np.mean(marks, axis=1)
    for i in range(3):
        max_index = np.argmax(average)
        print(students[max_index, 0], average[max_index])
        average[max_index] = -1
display()

print("--------------------")

#48).
def display():
    marks = students[:, 1:].astype(int)
    average = np.mean(marks, axis=1)
    for i in range(3):
        min_index = np.argmin(average)
        print(students[min_index, 0], average[min_index])
        average[min_index] = 999
display()

print("--------------------")

#49).
def display():
    marks = students[:, 1:].astype(int)
    total = np.sum(marks, axis=1)
    percentage = (total / 300) * 100
    for i in range(len(students)):
        print(students[i, 0], percentage[i], "%")

display()

print("--------------------")

#50).
def display():
    marks = students[:, 1:].astype(int)
    for i in range(len(students)):
        name = students[i, 0]
        python = marks[i, 0]
        sql = marks[i, 1]
        numpy = marks[i, 2]

        total = np.sum(marks[i])
        average = np.mean(marks[i])

        if np.any(marks[i] < 40):
            result = "Fail"
        else:
            result = "Pass"

        print("\nStudent:", name)
        print("Python:", python)
        print("SQL:", sql)
        print("NumPy:", numpy)
        print("Total:", total)
        print("Average:", round(average, 2))
        print("Result:", result)
        print("-" * 25)
display()

print("--------------------")

#51).

def student_report(student_data):

    name = student_data[0]
    marks = student_data[1:].astype(int)

    
    total = np.sum(marks)

    
    average = np.mean(marks)

    
    if np.any(marks < 40):
        result = "Fail"
    else:
        result = "Pass"

    subjects = ["Python", "SQL", "NumPy"]

    highest_index = np.argmax(marks)
    lowest_index = np.argmin(marks)

    highest_subject = subjects[highest_index]
    lowest_subject = subjects[lowest_index]

    print("\nStudent:", name)
    print("Python:", marks[0])
    print("SQL:", marks[1])
    print("NumPy:", marks[2])
    print("Total:", total)
    print("Average:", round(average, 2))
    print("Result:", result)
    print("Highest Subject:", highest_subject)
    print("Lowest Subject:", lowest_subject)
    print("-" * 30)

for student in students:
    student_report(student)


print("--------------------")
