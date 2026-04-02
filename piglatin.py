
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