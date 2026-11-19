import numpy as np

num = np.array([2,5,6,7,9,11])
for i in num:
    for j in num:
        if i+j==9:
            print(j)


for i in range(1, 101):
    num = i
    digit_sum = 0

    while num > 0:
        digit_sum += num % 10
        num = num // 10

    if digit_sum % 2 == 0:
        print(i)

count = 0
for i in range(1,501):
    if i%7 == 0 and i%5 != 0:
        count += 1
print(count)




stock_data = [
    {
        "Date": "01-01-2026",
        "Open": 100,
        "High": 105,
        "Low": 98,
        "Close": 103,
        "Volume": 15000
    },
    {
        "Date": "02-01-2026",
        "Open": 103,
        "High": 108,
        "Low": 101,
        "Close": 107,
        "Volume": 18000
    },
    {
        "Date": "03-01-2026",
        "Open": 107,
        "High": 110,
        "Low": 104,
        "Close": 105,
        "Volume": 22000
    },
    {
        "Date": "04-01-2026",
        "Open": 105,
        "High": 112,
        "Low": 103,
        "Close": 111,
        "Volume": 25000
    },
    {
        "Date": "05-01-2026",
        "Open": 111,
        "High": 115,
        "Low": 109,
        "Close": 113,
        "Volume": 30000
    }
]



def display_data():

    

    for data in stock_data:
        print("Date:", data["Date"])
        print("Open:", data["Open"])
        print("High:", data["High"])
        print("Low:", data["Low"])
        print("Close:", data["Close"])
        print("Volume:", data["Volume"])
        print("-----------------------------")




def highest_price():

    highest = stock_data[0]["High"]

    for data in stock_data:
        if data["High"] > highest:
            highest = data["High"]

    print("\nHighest Stock Price:", highest)




def lowest_price():

    lowest = stock_data[0]["Low"]

    for data in stock_data:
        if data["Low"] < lowest:
            lowest = data["Low"]

    print("Lowest Stock Price:", lowest)




def average_closing_price():

    total = 0

    for data in stock_data:
        total += data["Close"]

    average = total / len(stock_data)

    print("Average Closing Price:", average)




def average_volume():

    total = 0

    for data in stock_data:
        total += data["Volume"]

    average = total / len(stock_data)

    print("Average Trading Volume:", average)




def highest_volume_day():

    highest = stock_data[0]

    for data in stock_data:
        if data["Volume"] > highest["Volume"]:
            highest = data

    print("\nHighest Volume Day:")
    print("Date:", highest["Date"])
    print("Volume:", highest["Volume"])




def lowest_volume_day():

    lowest = stock_data[0]

    for data in stock_data:
        if data["Volume"] < lowest["Volume"]:
            lowest = data

    print("\nLowest Volume Day:")
    print("Date:", lowest["Date"])
    print("Volume:", lowest["Volume"])


def daily_price_change():

  

    for data in stock_data:
        change = data["Close"] - data["Open"]

        print(
            data["Date"],
            "Price Change:",
            change
        )



def daily_percentage_change():


    for data in stock_data:

        change = data["Close"] - data["Open"]

        percentage = (change / data["Open"]) * 100

        print(
            data["Date"],
            "Percentage Change:",
            round(percentage, 2),
            "%"
        )



def best_performing_day():

    best = stock_data[0]

    best_percentage = (
        (best["Close"] - best["Open"])
        / best["Open"]
    ) * 100

    for data in stock_data:

        percentage = (
            (data["Close"] - data["Open"])
            / data["Open"]
        ) * 100

        if percentage > best_percentage:
            best_percentage = percentage
            best = data

    print("\nBest Performing Day:")
    print("Date:", best["Date"])
    print("Return:", round(best_percentage, 2), "%")



def worst_performing_day():

    worst = stock_data[0]

    worst_percentage = (
        (worst["Close"] - worst["Open"])
        / worst["Open"]
    ) * 100

    for data in stock_data:

        percentage = (
            (data["Close"] - data["Open"])
            / data["Open"]
        ) * 100

        if percentage < worst_percentage:
            worst_percentage = percentage
            worst = data

    print("\nWorst Performing Day:")
    print("Date:", worst["Date"])
    print("Return:", round(worst_percentage, 2), "%")


def total_return():

    first_open = stock_data[0]["Open"]
    last_close = stock_data[-1]["Close"]

    total = (
        (last_close - first_open)
        / first_open
    ) * 100

    print("\nTotal Return:", round(total, 2), "%")




def highest_closing_price():

    highest = stock_data[0]["Close"]

    for data in stock_data:

        if data["Close"] > highest:
            highest = data["Close"]

    print("Highest Closing Price:", highest)



def lowest_closing_price():

    lowest = stock_data[0]["Close"]
    for data in stock_data:

        if data["Close"] < lowest:
            lowest = data["Close"]

    print("Lowest Closing Price:", lowest)



def analyze_volume():

    total = 0

    for data in stock_data:
        total += data["Volume"]

    average = total / len(stock_data)

   
    print("Total Volume:", total)
    print("Average Volume:", average)

    for data in stock_data:

        if data["Volume"] > average:
            print(
                data["Date"],
                "-> Above Average Volume"
            )

        else:
            print(
                data["Date"],
                "-> Below/Equal Average Volume"
            )




def bullish_days():

    

    for data in stock_data:

        if data["Close"] > data["Open"]:
            print(data["Date"])


def bearish_days():



    for data in stock_data:

        if data["Close"] < data["Open"]:
            print(data["Date"])



def moving_average():

    period = 3


    for i in range(period - 1, len(stock_data)):

        total = 0

        for j in range(i - period + 1, i + 1):
            total += stock_data[j]["Close"]

        average = total / period

        print(
            stock_data[i]["Date"],
            "Moving Average:",
            round(average, 2)
        )



def compare_open_close():

    

    for data in stock_data:

        if data["Close"] > data["Open"]:
            result = "Closing price is higher"

        elif data["Close"] < data["Open"]:
            result = "Closing price is lower"

        else:
            result = "Opening and Closing are equal"

        print(data["Date"], "->", result)


def performance_report():

    print("       STOCK PERFORMANCE REPORT")
    

    display_data()

    highest_price()
    lowest_price()

    average_closing_price()
    average_volume()

    highest_volume_day()
    lowest_volume_day()

    daily_price_change()
    daily_percentage_change()

    best_performing_day()
    worst_performing_day()

    total_return()

    highest_closing_price()
    lowest_closing_price()

    analyze_volume()

    bullish_days()
    bearish_days()

    moving_average()

    compare_open_close()

    print("       REPORT COMPLETED")
    




performance_report()


#==================================================#

import numpy as np
#1)
arr = np.array([12, 25, 38, 45, 50, 67, 80, 91])
print(arr > 40)                   # All numbers greater than 40
print(arr[ arr % 2==0])           # Find all even numbers
print(arr[(arr>=25) & (arr<=70)]) # Find all numbers between 25 and 70 (inclusive).


#2)
data = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
print(data.reshape(3,4))  # Reshape it into a 3 × 4 array.
print(data.reshape(4,3))  # Reshape it into a 4 × 3 array.
print(data.flatten())     # Convert it into a 1D array using flatten().

#3)
marks = np.array([45, 67, 89, 32, 76, 90, 55, 81])
print(marks.mean())      # Mean (average)
print(marks.max())       # Maximum value
print(marks.min())       # Minimum value
print(marks.std())       # standard deviation 
print(np.median(marks))  # Median

#4)
arr = np.array([45, 12, 89, 34, 67, 23, 90])
print(np.sort(arr))        # sorted array in accending order
print(np.sort(arr)[::-1])  # sorted array in desending order
print(np.argmax(arr))      # find the maximum values index
print(np.argmin(arr))      # find the minimum values index


#5)
arr = np.array([[10, 20, 30],
                [40, 50, 60],
                [70, 80, 90]])

print(arr.sum(axis=1))     # Sum of each row
print(arr.sum(axis=0))     # Sum of each column
print(arr[1])              # Extract the second row
print(arr[:,2])            # Extract the third column
print(arr[arr > 50])       # Find values greater than 50


#==================================================#

import pandas as pd 

data = {
    "Name": ["Amit", "Rahul", "Sneha", "Priya", "Karan"],
    "Age": [22, 25, 21, 24, 23],
    "Salary": [25000, 35000, 28000, 40000, 30000],
    "Department": ["IT", "HR", "IT", "Finance", "HR"]
}
df =pd.DataFrame(data)
print(df)
print(df.head())
print(df.info())
