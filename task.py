a=["100","200","300"]
print("the list of a")

b=["math","physics","chemistry"]
print(b[2])

c=["apple","banana","orange"]
c[1]="eggs"
print(c)

d=["pencil","eraser","ruler"]
d.append("paper")
print(d)

a1=[50,60,70,80]
a1.insert(1,100)
print(a1)

a2=[10,20,30,40]
a2.remove(10)
print(a2)

a3=[1,2,3,4,4,5]
a3.count(4)
print(a3.count(4))

a4=['dusdb','efuib','erhfu']
a4.reverse()
print(a4)

a5=[9,6,5,7,1,6,3]
a5.sort()
print(a5)

a6=['eavuby','erui','qweffugy']
a7=['wquidbh','ewqfiuu','rebvuhsyi']
b1=a6+a7
print(b1)

a8=[80,100,95,45,13]
print(max(a8))
print(min(a8))

a9=[1,5,47,669,12]
print(sum(a9))

b2=['chn','gbr','usa']
if 'gbr' in b2:
    print("gbr is in the b2")

b3=['ewui','ednvie','qugyd']
b4=b3.copy()
print(b4)

b5=['efwuby','bmjian','ienvfhsey8']
print(b5.clear())

b6=['ebuv','bbine','reni','iyiyadv','vhuen','veruinu']
print(b6[:3])
print(b6[-3:])

b7=['joe','jackson','joey']
print(b7.index('joe'))

c1=[x**2 for x in range(1,6)]
print(c1)

c2=['python','is','good']
c3=" ".join(c2)
print(c3)

k="apple,banana,grape"
h=k.split(",")
h.append("orange")
l="-".join(h)
print("Updated string:",l)
