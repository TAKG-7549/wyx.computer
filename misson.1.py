a,b=input().split("|")
a=int(a)
b=int(b)
print(a+b,a-b,a*b,a/b,a%b,a//b)

a,b=input().split("|")
a=int(a)
b=int(b)
print(a**2,a**3,a**b)

a,b,c=input().split("|")
a=int(a)
b=int(b)
c=int(c)
print((a+b+c)/3)

a=int(input())
b=a*60
c=a*3600
print(b,c)

a=int(input())
b=a*365

a,b,c=input().split("|")
a=int(a)
b=int(b)
c=int(c)
d=(a+b+c)/100
print(d)

a,b=input("输入长和宽").split("|")
a=int(a)
b=int(b)
c=2*(a+b)
d=a*b
print(c,d)

usa=float(input("美元金额"))
chn=usa*7
print(chn)