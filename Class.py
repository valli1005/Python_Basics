class A:
    a=33
    def m(self):
        print("Uncodemy")
#print(A.a)
#A.m() #-----> Class Attribute
obj=A()
print(obj.a)
obj.m() # ---> Instance Attribute