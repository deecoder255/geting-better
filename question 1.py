#i have put the input for the items bought simply to be av=ble to know what item was bought 
item = input("enter the item you bought ")

#i have put the quantity input simply to know what uantity of the items were bought

quantity =int(input("enter the quantity of item you bought "))

#the price input with the int which means intergers this helps the user to put wolenumbers on the output without it the system will have errors

price =int(input("enter th price of the item "))

#this total is very important since it is the one making the total price by multiplying the price and quantity

total =quantity * price
print("item",item)
print("quantity",quantity)
print ("price",price)
print("total",total)
