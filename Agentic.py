class Refresh:
    def __init__(self, integer, string, boolean, listing, dictonary):
        self.integer = integer
        self.string = string
        self.boolean = boolean
        self.listing = listing
        self.dictonary = dictonary

r1 = Refresh(1,"rahul", True, [12,31], {"first" : 1, "second" : 2}) 

for i in r1.dictonary:
    print (r1.dictonary[i])

for j in r1.__dict__.values():
    print (type(j))
    if (isinstance(j, int)):
       print(j)
    else:
        print ("nothing")   


    
check = False

print (isinstance(32, int))
print (type(32))







    