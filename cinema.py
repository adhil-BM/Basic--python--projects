#cinema


films ={ 'Ab': [10,5],
         'Bc': [15,5],
         'Cd': [18,6],
         'De': [21,10]
         }
while True:
    choice = input('which film do you wanna watch?: ').strip().title()

    if choice in films:
        age = int(input('how old are you?: ').strip())

        if age >= films[choice][0]:
            tickets = films[choice][1]
            if tickets > 0:
                print('Enjoy the film!')
                films[choice][1] = films[choice][1] - 1
            else:
                print('tickets are not available')
        else:
            print('You are not old enough')
    
    else:
        print('film is not available')
