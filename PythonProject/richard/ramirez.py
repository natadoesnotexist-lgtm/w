#1
with open("random.txt", "w")as f:
    a=f.write("rame")
print(a)
#2
with open("idk.txt","r")as f2:
     b=f2.read()
     print(f2.read())
     char_count=len(b)
     print(char_count)
#3
with open("idk.txt","a", encoding="utf-8")as f3:
    c=f3.write("grey59")
    print(c)
#4
with open("main.txt", "r", encoding="utf-8") as f4:
    d=f4.read()
with open("copy.txt", "w", encoding="utf-8") as f5:
    f5.write(d)
#5
with open("file1.txt","r",encoding="utf-8") as f6:
    e=f6.read()
with open("file2.txt","r",encoding="utf-8") as f7:
    e2=f7.read()
with open("update.txt","w",encoding="utf-8") as f8:
    f8.write(e)
    f8.write("\n")
    f8.write(e2)
#6
with open("inconnu.txt", "r", encoding="utf-8") as f9:
    g=f9.read()
print(g.upper())
#7
#8

