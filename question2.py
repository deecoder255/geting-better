#i have put 2 inputs score 1 and score 2 this helps the user to be able  to put the scores that will be used to get the mean

score1=int(input("enter the first score"))
score2=int(input("enter yhe second score"))


#this mean tells the program what to do so i old it to add score1 and score2 then to divide the sum by 2


mean = (score1 + score2) /2

 
#this were the things i wanted to be displayed to he programs as the results after the input i just put

print("score1" ,score1)

print("score2",score2)

print(f"{mean:.2f}")