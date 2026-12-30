class A:
    lebal= "Class A"
    
    
class B(A):
    lebal ="Class B"
    
class C(A):
    lebal = "Class C"

class D(B,C):
    pass
    
l = D()
print(l.lebal)
print(D.__mro__)
    
