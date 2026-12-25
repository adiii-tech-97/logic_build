#1)
#Write a Python program to import Pandas using the alias pd.
import pandas as pd

#2)
#Write a Python program to create a Series containing the values 10, 20, 30, 40.
data =pd.Series(
    [10,20,30,40]
)
print(data)

#3)
#Write a Python program to create a Series containing the values 1, 2, 3 with index labels "umesh", "ketan", and "raj".
s=pd.Series(
    [1,2,3],
    index=["umesh","ketan","raj"]
)
print(s)

#4)
#Write a Python program to create a Series containing the values 85, 90, 78 and display it.
s = pd.Series(
    [85,90,78]
)
print(s)

#5)
#Write a Python program to create a Series with custom index labels and display the Series.
data = pd.Series(
    [10,20,30,40,50],
    index=["A","B","C","D","E"]
)
print(data)

#6)
# Write a Python program to create a Series and display its index using the index attribute.
data=pd.Series(
    [11,22,33,44,55],
    index=[101,102,103,104,105]
)
print(data.index)


#7)
#Write a Python program to create a Series and display its values using the values attribute.
s=pd.Series(
    [111,112,113,114,115]
)
print(s.values)

#8)
#Write a Python program to create a Series and display its data type using the dtype attribute.
data = pd.Series(
    [10.22,20.33,30.49,40.22]
)
print(data.dtype)


#9)
#Write a Python program to create a Series and display its shape using the shape attribute.
s = pd.Series(
    [10,20,30,40,50]
)
print(s.shape)

#10)
#. Write a Python program to create a Series and display its total number of elements using the size attribute.
s = pd.Series(
    ["adi","ved","mahi"]
)
print(s.size)


#11)
#Write a Python program to create a Series and display its number of dimensions using the ndim attribute.
s = pd.Series(
    [10,20,30,40,50]
)
print(s.ndim)

#12)
#Write a Python program to create a Series and display its name using the name attribute.
info= pd.Series(
    [85,90,78],
    name="Student_marks"
)
print(info.name)

#13)
# Write a Python program to create an empty Series and check whether it is empty using the empty attribute.
data = pd.Series(
    []
)
print(data.empty)

#14)
#Write a Python program to create a Series and display all its attributes: index, values, dtype, shape, size, ndim, name, and empty.
data = pd.Series(
    ["amit","akash","akshay","ramesh"],
    index=[11,22,33,44],
    name="Employee_info"
)
print(data.index)
print(data.values)
print(data.dtype)
print(data.shape)
print(data.size)
print(data.ndim)
print(data.name)
print(data.empty)

#15)Section 2: Missing-Value Methods
# Write a Python program to create a Series containing 10, None, 30, None, 50 and display it.
data =pd.Series(
    [10,None,30,None,50]
)
print(data.isnull())

#16)
#Write a Python program to check missing values in a Series using isnull().
s =pd.Series(
    [101,102,None,104,None,106]
)
print(s.isnull())

#17)
#Write a Python program to check non-missing values in a Series using notnull().
data = pd.Series(
    [10,20,None,30,None,None]
)
print(data.notnull())

#18)
#Write a Python program to check missing values in a Series using isna().
data = pd.Series(
    [10,20,None,30,None,None]
)
print(data.isna())

#19)
# Write a Python program to replace all missing values in a Series with 0 using fillna().
s = pd.Series(
    [10,20,None,30,None,None]
)
print(s.fillna(0))

#20)
#Write a Python program to remove all missing values from a Series using dropna().
data = pd.Series(
    [10,20,None,30,None,None]

)
print(data.dropna())



#21)
#Write a Python program to replace missing values with the mean of the Series using fillna().
data = pd.Series(
    [10,20,None,30,None,None]
)

print(data.fillna(data.mean()))

#22)
#Write a Python program to replace missing values with the previous valid value using ffill().
data = pd.Series(
    [10,20,None,30,None,None]
)
print(data.ffill())

#23)
#Write a Python program to replace missing values with the next valid value using bfill().
data = pd.Series(
    [10,20,None,30,None,None]
    
)
print(data.bfill())


#24)Section 3: Applied Coding Practice
# Write a Python program to create a Series containing 10, None, 20, None, 30 and replace missing values with 100.
data= pd.Series(
    [10, None, 20, None, 30]
)
print(data.fillna(100))

#25)
# Write a Python program to create a Series containing 5, None, 15, None, 25 and display the missing-value check.
s = pd.Series(
    [ 5, None, 15, None, 25 ]
)
print(s.isnull())


#26)
# Write a Python program to create a Series containing 100, None, 200, None, 300 and display only the non-missing values.
data = pd.Series(
    [100, None, 200, None, 300 ]
)
print(data.dropna())


#27)
# Write a Python program to create a Series containing 100, None, 200, None, 300 and remove the missing values.
data = pd.Series(
    [100, None, 200, None, 300]
)
print(data.dropna())

#28)
#Write a Python program to create a Series containing 10, 20, None, 40, None, 60 and replace missing values with the mean.
s = pd.Series(
    [10, 20, None, 40, None, 60]
)
print(s.fillna(data.mean()))


#29)
#Write a Python program to create a Series containing 10, None, None, 40, None, 60 and replace 
#missing values with the previous valid value.
s = pd.Series(
    [ 10, None, None, 40, None, 60]
)
print(s.ffill())

#30)
#Write a Python program to create a Series containing 10, None, None, 40, None, 60 and replace missing values with the next valid value.
data = pd.Series(
    [10, None, None, 40, None, 60]
)
print(data.bfill())


#31)
#Write a Python program to create a Series containing 10, None, 30, None, 50 and display the results of isnull() and notnull().
data=pd.Series(
    [10,20,None,40,None,60]
)
print(data.isnull())
print("-"*30)
print(data.notnull())

#32
# Write a Python program to create a Series containing 1, None, 3, None, 5 and display the results of isna() and isnull().
data=pd.Series(
    [10,20,None,40,None,60]
)

print(data.isna())
print("-"*30)
print(data.isnull())


#33
#Write a Python program to create a Series containing 10, None, 30, None, 50 and display 
#the original Series and the Series after using fillna(0).
data=pd.Series(
    [10,20,None,40,None,60]
)
print("Original Series:-",data)
print("-"*30)
print("after filna(0):-",data.fillna(0))


#34
# Write a Python program to create a Series containing 10, None, 30, None, 50 and display 
#the original Series and the Series after using dropna().
data=pd.Series(
    [10,None,30,None,50]
)
print("orgianl Series")
print(data)
print("-"*30)
print(data.dropna())


#35
#Write a Python program to create a Series containing 10, None, 30, None, 50 and display 
#the original Series and the Series after filling missing values with the mean.
data=pd.Series(
    [10,None,30,None,50]
)
print("orgianl Series")
print(data)
print("-"*30)
print(data.fillna(data.mean()))


#36
#Write a Python program to create a Series containing 10, None, 30, None, 50 and display 
#the original Series and the Series after using forward filling.
data=pd.Series(
    [10,None,30,None,50]
)
print("orginal series")
print(data)
print("-"*30)
print(data.ffill())


#37
# Write a Python program to create a Series containing 10, None, 30, None, 50 and display 
# the original Series and the Series after using backward filling.
data=pd.Series(
    [10,None,30,None,50]
)
print("orginal series")
print(data)
print("-"*30)
print(data.bfill())



#38
#Write a Python program to create a Series containing 10, None, 20, None, 40, None, 60 and
#replace missing values with 0, the mean, the previous valid value, and the next valid value separately.
data=pd.Series(
    [10,None,20,None,40,None,60]
)

print(data.fillna(0))
print("-"*30)
print(data.fillna(data.mean()))
print("-"*30)
print(data.ffill())
print("-"*30)
print(data.bfill())


#39
# Write a Python program to create a Series containing 10, None, 30, None, 50 and display its 
# index, values, dtype, shape, and size attributes.
data=pd.Series(
    [10,None,30,None,50],
    index=[1,2,3,4,5]
)
print(data.index)
print(data.values)
print(data.dtype)
print(data.shape)
print(data.size)


print("="*30)

#40
#Write a Python program to create a Series containing 10, None, 30, None, 50 and perform all missing-value operations,
#covered in the notes: isnull(), notnull(), isna(), fillna(0), dropna(), filling with the mean, forward filling, and backward filling.
data=pd.Series(
    [10,None,30,None,50],
    index=[1,2,3,4,5]
)
print(data.isnull())
print("-"*30)
print(data.notnull())
print("-"*30)
print(data.fillna(0))
print("-"*30)
print(data.dropna())
print("-"*30)
print(data.fillna(data.mean()))
print("-"*30)
print(data.fillna(data.ffill()))
print("-"*30)
print(data.fillna(data.bfill()))


