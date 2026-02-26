L = [10, 20, 30, 40, 50]
c = len(L)
B = [0] * c
for i in range(0, c):
    d = c-i-1
    B[i] = L[d]
    

print(B)

X = [1,2,3,4,5]
c = len(X)
for i in range(c-1, -1, -1):
    print(X[i])    
