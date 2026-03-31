#Half pyramid
'''
n = 5
for i in range(1, n+1):
    print("*" *i)
'''    
#Inverted Half Pyramid
'''
n = 5
for i in range(n):
    for j in range(i,n):
        print("*",end = " ")
    print()
'''
#Full Pyramid
"""
outer loop ->i = rows
inner loop
1.dec pattern
2.inc pattern
3.inc pattern
"""
'''
n=5
for i in range(n):
    for j in range(i,n):
        print("*",end=" ")
#inc
for j in range(i+1):
    print(j,end=" ")

#inc
for j in range(i):
    print(j,end=" ")
print()
'''
#Task
#1
'''
word = "APPLE"

# vertical
for ch in word:
    print(ch)

print()

# horizontal
for ch in word:
    print(ch, end=" ")
'''
#2
'''
n = 5

for i in range(n):
    for j in range(n):
        if i == 0 or i == n-1 or j == 0 or j == n-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
'''
#3
'''
n = 5

for i in range(n):
    for j in range(n):
        print("*", end=" ")
    print()
'''
#4
'''
n = 5
mid = n // 2

for i in range(n):
    for j in range(n):
        if i == mid or j == mid:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
'''
#5
'''
n = 5

for i in range(n):
    for j in range(2*n):
        if j == i or j == (2*n - i - 1):
            print("*", end="")
        else:
            print(" ", end="")
    print()
'''
#6
'''
ch = ord('Z')

for i in range(3):
    for j in range(3):
        print(chr(ch), end=" ")
        ch -= 1
    print()
'''
#7
'''
n = 5

# upper line
for i in range(n*2):
    print("*", end=" ")
print()

# lower V
for i in range(n):
    for j in range(n*2):
        if j == i or j == (2*n - i - 1):
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
'''
#8
'''
n = 5

for i in range(n):
    for j in range(n):
        if i == j or i + j == n - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
'''




























