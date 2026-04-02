import random

while True:

    valid = ('r','s','p')
    comp = random.choice(valid)
    choice = input('rock,paper or scissors?(r/p/s): ').lower()

    if choice in valid:
        if (comp == 'r') and (choice == 'p'):
            print(f'i chose {comp} and you chose {choice}')
            print('you win')
        elif (comp == 'r') and (choice == 's'):
            print(f'i chose {comp} and you chose {choice}')
            print('you lost')
        else:
            pass
        if (comp == 'p') and (choice == 's'):
            print(f'i chose {comp} and you chose {choice}')
            print('you win')
        elif (comp == 'p') and (choice == 'r'):
            print(f'i chose {comp} and you chose {choice}')
            print('you lost')
        else:
            pass
        if (comp == 's') and (choice == 'r'):
            print(f'i chose {comp} and you chose {choice}')
            print('you win')
        elif (comp == 's') and (choice == 'p'):
            print(f'i chose {comp} and you chose {choice}')
            print('you lost')
        elif choice == comp:
            print(f'i chose {comp} and you chose {choice}')
            print('its a tie!')
        else:
            pass
        cont = input('Do you want to continue? (y/n); ').lower()
        if cont == 'y':
            pass
        elif cont == 'n':
            break
        else:
            print('Invalid Choice')
    else:
        print('invalid choice')
