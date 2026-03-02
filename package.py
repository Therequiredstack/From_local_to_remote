import sys

print(type(sys))

print(isinstance(sys, object))

a = dir(sys)
for b in a:
    if b == "path":
        print("yes")

print(type(sys.path[0]) == str)

if type(sys.platform) == str:
    print("yes rahul" )
