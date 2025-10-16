#1 masala

tuple1=("mubina","jinni","nimadr","lashara","salom","dunyo","uzur")
print(tuple1[0])
print(tuple1[1])
print(tuple1[3])

#2 masala
print(tuple1.index("lashara"))

#3 masala
set1={"Ozodbe","Ramazon","Mubina","Abdujalil","Diyar","Elbe"}
elemnt=input("Elimint kiriting: ")
set1.add(elemnt)
print(set1)

#4 masala

set2={"Abdulaziz","Sardor","Azizbek","Abdujalil"}

#1)
ozgaruvchi=set1.intersection(set2)
print(ozgaruvchi)

#2)
farq=set1.difference(set2)
print(farq)

#5 masala
for i in  set1:
    print(i)