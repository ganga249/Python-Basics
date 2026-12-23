try:
    n1=int(input("enter number"))
    n2=int(input("enter number"))
    print("number:",n1/n2)
except ValueError:
    print("enter numbers only") 
except ZeroDivisionError:
    print("number cant didvide by zero")