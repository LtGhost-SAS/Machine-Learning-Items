filee = open(r'/Users/saadman/Desktop/Artifical Intelligence/Notes/main.pdf' ,  encoding="latin-1")
print(filee.read())

filee2 = open(r'list2.py' ,  encoding="latin-1")
print(filee2.read())

file3 = open(r"writefile.txt",'w')
file3.write("Nothing just testing ")

file5 = open(r"writefile.txt",'a')
file5.write("\nAdding with 'a' ")


file4 = open(r"testfilee","x")

