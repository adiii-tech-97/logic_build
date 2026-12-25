#veriables and loops
''' 
marks = []

for i in range(5):
    val = int(input("Enter your marks: "))
    marks.append(val)    # add the 5 students marks 

print("Student Marks:", marks)

print("=================================")

total = 0
for i in marks:
    total += i
print(total)       # find the total of all marks 

print("=================================")


average = total / len(marks)
print(average)      # calculate the average of marks 

print("=================================")


highest = max(marks)    #find the highest marks 
lowest = min(marks)     #find the lowest marks 
print(highest)
print(lowest)

print("=================================")

passed = 0
for i in marks:
    if i >= 40:           # find the passed students 
        passed += 1
print(passed)


# functions

def add():
    num1 = int(input("Enter your number"))
    num2 = int(input("Enter ypur number"))
    result = num1 + num2
    return result 

ans = add()
print(ans)


def check_number(num):
    if num % 2 == 0:
        return True
    else:
        return False

if check_number(18):
    print("Number is Even")
else:
    print("Number is Odd")
'''

def number(a,b):
    if a > b:
        print("a is greter than b")
    elif a < b:
        print("b is geretr than a")
    else:
        print("A is quql to B")

number(12,44)
