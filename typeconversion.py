#type function
a=10, 23
print(type(a))
print(a.__sizeof__())

a='shri'
print(type(a))
a=3.14
print(type(a))
a=True
print(type(a))
a=None
print(type(a))
a=[1,2,3]
print(type(a))
print(a.__sizeof__())
b=('s','c','a')
print(type(b))
c={2:3.13}
print(type(c))
d={1,2,3}
print(type(d))

# to check size of dataype
str = [1,2,3,4]
print(str.__sizeof__())

a=[1,2]
print(a.__sizeof__())

#Implicit Type Conversion

a='12'
b=35
a=int(a)
c=a+b
print(c)
