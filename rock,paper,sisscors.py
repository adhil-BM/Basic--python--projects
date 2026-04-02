import random

while True:
    choice = ('r', 'p', 's')
    user = input('make a choice: ').lower()


    if user not in choice:
        print(' invalid choice')
    
    elif user in choice:
        computer = random.choice(choice) 
        print(f'you choose {user}')
        print(f'computer choose {computer}')

        if(
           (user == 'r' and computer == 's') or
           (user == 'p' and computer == 'r')or
           (user == 's' and computer == 'p')):
            print('you won')
        elif user == computer:
            print('its a tie!')
        else:
            print('you lose')

        cont = input('do you want to continue(y/n): ').lower()

        if cont == 'y':
            pass
        elif cont == 'n':
            break
        else:
            print('invalid choice')
