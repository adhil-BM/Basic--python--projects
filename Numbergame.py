import random

number_to_guess = random.randint(1,100)

while True:
    try:
     guess = int(input("Guess a number b/w 1 and 100?: "))
     if guess < number_to_guess:
        print( 'too low')
     elif guess > number_to_guess:
        print('too high')
     else:
        print("cangradulations!, you guessed the number")
    except ValueError:
       print('enter a valid number')
