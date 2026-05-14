# with open ("output.txt","w") as file:
#     file.writ("hello.python!\n")
#     file.write("Today is Sandesh bithday.\n")

#     file=open("file1.txt","w")
#     file.write("hello this is file handling in python\n")


file=open("file1.txt","w")
file.write("hello this is a text file\n")
file.close()

file=open("file1.txt","a")
file.write("Welcome to Jungle\n")

