import pandas as pd 


# #1)# Create a dictionary containing student names and marks
# data = {
#         "Name": ["Amit", "Priya", "Rahul"],
#         "Marks": [85, 90, 78] 
#     }
# df = pd.DataFrame(data)    # Convert dictionary into a DataFrame (table) 
# print(df) 

# print("="*20)

#2)# Create a dictionary containing student names and marks
storage ={
        "name": ["Aditya","Akash","Mahesh","Ramesh","Ram"],
        "id" : ["101","102","103","104","105"],
        
    }

df = pd.DataFrame(storage)    # Convert dictionary into a DataFrame (table)
print(df)

print(df.shape)