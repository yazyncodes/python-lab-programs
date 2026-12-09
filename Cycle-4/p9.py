def summ(*a):
        """a is a tuple"""
        s=0 
        for i in a :
                s=s+i
        return s
print(summ(1,2,3,4,5))
print(summ(1,2,3,4,5,6,7))
print(summ.__doc__)
