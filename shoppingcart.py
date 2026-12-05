foods = []
prices = []
total = 0
foodcount = 0
name = "hardik"


while True:
    food = input(("Enter the name of item (press q to quit): "))
    if food.lower() == "q":
        break
    else:
        foods.append(food)
        foodcount += 1
    
    price = input("enter the price of the item: ")
    while price.count("+") >0 or price.count("-")>0:
        print("no symbols or -ve integer please")
        price = input("enter the price of the item: ")
        
    while not price.isdigit():
        print("Enter only numbers")
        price = input("enter the price of the item: ")
    price = int(price)
    while not price >= 0:
                print("No negetive numbers")
                price = input("enter the price of the item: ")
    prices.append(price)

print("-------------- Shopping cart --------------")
print("No Item name \t \t price")
for i in range (0,len(foods)):
    print(f"{i+1}. {foods[i]} \t \t {prices[i]}₹")
    
total = 0
for i in range(0,len(prices)):
    total += prices[i]
    
print("Total cost: ",total)