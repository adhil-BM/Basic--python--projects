known_user = ["jaseel" , "adhil" , "nisam" , "moosa" , "aflah"]

while True:
    print("Hello! iam Travis")
    name = input("your name?: ").strip().lower()
    
    if name in known_user:
        print("Hello {}!".format(name))
        remove = input("do you wante to be removed(y/n)?: ").lower()

        if remove == "y":
            known_user.remove(name)
            print("you are out")
            print(known_user)
        elif remove == 'n':
            og = input('say something?: ').lower().split()
            vowels = ('a','e','i','o','u')
            list =[]

            for x in og:
               if x.startswith(vowels):
                   x = x+'yey'
                   list.append(x)
               else:
                   index = 0
                   for i in x:
                       if i not in vowels:
                           index = index+1
                       else:
                           break
            words = x[index:]+x[:index]+'ay'
            list.append(words)
            string = " ".join(list)
            print(f'did you say,  {string}')

    else:
        print("you are not on the list")
        add = input("do you want to be added into this list?: ").lower()
        if add == "y":
            known_user.append(name)
            print("you are added")
            print(known_user)