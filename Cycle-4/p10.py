import math
def p(n,r):
        res=math.factorial(n)/math.factorial(n-r)
        print("permutation: ",res)
def c(n,r):
        res=math.factorial(n)/(math.factorial(r)*math.factorial(n-r))
        print("combination: ",res)

p(6,3)
c(14,9)


