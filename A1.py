a=input("enter a word:")
b=input("enter  letter:")
c=0
d=0
while c<len(a):
    if a[c]==b:
        d=d+1
    c=c+1
print("The character",b,"has appeared",d,"times")