
stock_prices={'company':'cyntexa','price':245}
type(stock_prices)              

stock_prices('put option')='Buy'
#print the dictionary variable
print(stock_prices)

daily_price={'company':'Bosch'}
daily_price('prices')={'105','106','107'}
print(daily_price)

student={"name":"Arnav","age":21}
student["grade"]="A"
student["age"]=22
del student("grade")
print('student grade')

prices={"company":"laures","price":40}
item_list=list(prices.items())
print(item_list)


data = {
    1: "a",
    3: "future",
}

choice = int(input("Enter your choice (1 or 2): "))

if choice == 1:
    print(data[1])
elif choice == 2:
    print(data[2])
else:
    print("Invalid choice")
