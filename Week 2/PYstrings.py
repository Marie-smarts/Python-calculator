Greetings = "Konichiwa"
 
 #accessing index element
print(Greetings[4])
print(Greetings[-4])
print(Greetings[1:4])

message = 'Hello Friends'
message = 'Hola Amigos'
print(message)


#comparing 2 strings
str1 =  'Hola'
str2 = 'Khamsamida'
str3 = 'Hola'

print(str1==str2)
print(str1==str3)

#concatenation of strings
position= 'Number one is '
name = 'Jack'

announcement = position + name
print(announcement)

for x in name:
    print(x) 

    #finding length
    print(len(announcement))

    #Membership test  lets you check if you have a substring in your string
    print('at' in 'pineapple')

    #escape sequences
    example = "He said, \"What's there?\""
print(example)

#python string formatting
name = 'Papandrios'
country = 'Greece'
print(f'{name} is from {country}')