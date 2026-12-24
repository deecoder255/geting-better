#some inputs that i put inorder for the user to put his/her details

days = int(input("Enter travel days: "))
daily_fare = int(input("Enter daily fare (TZS): "))
budget = int(input("Enter total budget (TZS): "))

#this were some codes  i needed inorder for the program to work

total_fare = days * daily_fare
remaining = budget - total_fare
within_budget = total_fare <= budget

#here i was coding on how the program to displays and gives results  to the program

print(f"Total fare: {total_fare} TZS")
print(f"Money remaining: {remaining} TZS")
print(f"Within budget: {within_budget}")
