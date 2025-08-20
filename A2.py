l=int(input("enter the lower range:"))
u=int(input("enter the upper range:"))
print("the prime numbers are:")
for num in range(l,u+1):
    if num > 1:
        for i in range (2, num):
            if num%i==0:
                break
        else:
            print(num)