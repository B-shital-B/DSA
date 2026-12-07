"""n=int(input("Enter a number:"))
if (n%2==0):
    print("even")
else:
    print("odd")
#basic logic

"""

"""if (15%2==1):
    print("false")
else:
    print("true")"""

"""if (44%2==0):
    print("true")
else:
    print("false")"""
def isEven(n):
    rem = n % 2;
    if rem == 0:
       return True
    else:
       return False

if __name__=="__main__":
    n=44
    if isEven(n):
        print("True")
    else:
        print("False")