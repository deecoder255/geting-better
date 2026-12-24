#iteration=loop 
#TYPES OF LOOPS/INTERATIONS
# for and while 
# range of 0 to 10

#syntax of for loop
# for variable in iterable
print(range(5))
range(0, 10)

for num in range(0,10):
    if num == 4:
        continue
    print(num)

for a in range(1,6):

    print(f"{a}*3={a*3}")

#while loop when we have knowin number of iterations but we depend on a certain condition 
#syntax while condtion:

marks = int(input("Your favorite number")) 
while marks < 50:
    print(f"failed")

#break and continue

