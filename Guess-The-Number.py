import random
target = random.randint(1,100)
while True:
   userChoice = int(input("Guess the terget:")) 
   if(userChoice == target):
      print("Success:Correct Guess!!")
      break
   elif(userChoice < target):
      print("your number was too small, take a bigger guess...!")
   else:
      print("your number was to big,take a smaller guess..!")

print("-------GAME OVER--------")