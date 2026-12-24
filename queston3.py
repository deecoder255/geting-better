#this were the bnch of inputs that will help the one using the program to insert the details


idnum = input("Student ID: ")
name = input("Name: ")
course = input("Course: ")


fee = float(input("Total fee: "))
paid = float(input("Amount paid: "))

#this were some set of fuctions i wanted he program to do

balance = fee - paid
fully_paid = balance <= 0


#this were the  outputs i wanted them to appeare so i used print to make sure there are getting dispayed  on the ouput

print("ID:", idnum)
print("Name:", name)
print("Ced on the output ourse:", course)
print("Total Fee:", fee)
print("Paid:", paid)
print("Remaining Balance:", balance)
print("Fully Paid" ,fully_paid) 

#