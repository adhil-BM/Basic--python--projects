
#ask email id

email = input("email id: ").strip()

# slice out user  name

user = email[:email.index("@")]

#slice out domain name

domain = email[email.index("@") + 1 :] 


#format message

output = "your user name is {} and your domain is {} ".format(user,domain)


#display output 

print(output)


                 
