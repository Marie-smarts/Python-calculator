file= open("blacklist_alive.pdf" ,"w")
file.write("Susan Hargrave, Mattias Solomon")

file = open("blacklist_alive.pdf","r")
content =file.read()
print(content)

#appending content into a file
file= open("blacklist_alive.pdf" , "a")
file.write(" " \
"  , Thomas Keen")