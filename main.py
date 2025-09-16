import random
import time
number = random.rantint(1.)
def intro():
    print("may i ask you for your name ")
    global name 
    name  =input()
    print(name + ",we are going to play a game")
    if(number%2==0): 
        x='even'
    else:
        x = 'odd'    
    print("\nThis is an {} number".format(x))
    time.sleep(.5)
print("Go ahead. Guess!")
def pick():
    guesstaken = 0
while guesstaken < 6:
    time.sleep(.25)
    enter = input("guess")
try:
    guess= int(Enter)
    if guess<=100 and guess>=1:
        guesstaken = guesstaken + 1
        if guesstaken <= 6:
            if guess<number:
                print("The guess of the number that you have entered is too low")
            if guess>number:
                print("its high")
            if guess!= number:
                time.sleep(.5)
                print("try again")      
            if guess == number:
                break
 if guess>100 or guess<1: 
	 print("Silly Goose! That number isn't in the range!")
	time.sleep(.25)
     print("Please enter a number between 1 and 100")
except ValueError:
    print("I don't think that "+enter+" is a number. Sorry")
			
	if guess == number:
		guessesTaken = str(guessesTaken)
		print('Good job, {}! You guessed my number in {} guesses!'.format(name, guessesTaken))

	if guess != number:
		print('Nope. The number I was thinking of was ' + str(number))

playagain="yes"
while playagain=="yes" or playagain=="y" or playagain=="Yes":
	intro()
	pick()
	print("Do you want to play again?")
	playagain=input()


