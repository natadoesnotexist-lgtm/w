#theory
#1 "r", "w", "a", "r+", "a+"
#2 პროგრამა ახალ ფაილს შექმნის
#3
#4
#-------------------------I CAN'T REMEMBER------------------------
with open("titanic.txt","r")as f:
    for i in f:
        f=list(f.readlines())
        a=str(list(f))
       # b=a.split()
        if a[4] in f=="female":
        print(a)
