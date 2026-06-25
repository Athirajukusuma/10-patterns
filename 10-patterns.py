#Square Pattern
n = 4
for i in range(n):
    for j in range(n):
        print("*",end=" ")
    print()
#Right Triangle
n = 5
for i in range(1,n+1):
    for j in range(i):
        print("*",end=" ")
    print()
#Number Triangle
n = 5
for i in range(1,n+1):
    for j in range(1, i+1):
        print(j,end=" ")
    print()
#Repeated Number Triangle
n = 5
for i in range(1,n+1):
    for j in range(i):
        print(i,end=" ")
    print()
#Alphabet Triangle
n = 5
for i in range(n):
    for j in range(i+1):
        print(chr(65 + j), end=" ")
    print()
#Inverted Star Triangle
n = 5
for i in range(n,0,-1):
    for j in range(i):
        print("*",end=" ")
    print()
#Inverted Number Triangle
n = 5
for i in range(n,0,-1):
    for j in range(1, i+1):
        print(j,end=" ")
    print()
#Continuous Number Pattern
n = 5
num = 1
for i in range(1,n+1):
    for j in range(i):
        print(num,end=" ")
        num+=1
    print()
#Right-Aligned Star Triangle
n = 5
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(i):
        print("*",end=" ")
    print()
#Pyramid Pattern
n = 5
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for k in range(2*i-1):
        print("*",end="")
    print()
