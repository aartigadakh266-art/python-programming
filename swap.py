#Swap Without Temp
#Take two variables a = 10 and b = 20. Swap their values without using a third variable.

a= 10
b= 20

print("Before swap")
print("a =",a)
print("b =",b)

a,b = b, a
print("After swap")
print("a =",a)
print("b =",b)
