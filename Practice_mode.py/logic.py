# import numpy as np

# num = np.array([2,5,6,7,9,11])
# for i in num:
#     for j in num:
#         if i+j==9:
#             print(j)


# for i in range(1, 101):
#     num = i
#     digit_sum = 0

#     while num > 0:
#         digit_sum += num % 10
#         num = num // 10

#     if digit_sum % 2 == 0:
#         print(i)

# count = 0
# for i in range(1,501):
#     if i%7 == 0 and i%5 != 0:
#         count += 1
# print(count)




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
