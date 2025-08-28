try:
  C=9
  print(C)
except NameError:
    print("C value is not defined")
    
    i=int(input("Enter a Number:"))
    print(i)
except ValueError:
    print("Enter a Valid number,")

    i=int(input("Enter The Number,"))
    c=int(input("Enter the second  number"))
    print(i/c)
except ZeroDivisionError:
    print("Second should not Be Zero,")

    n,m=eval(input("Enter the Number seperated from The comma:"))
    print(n/m)
except SyntaxError:print("Numbers should be separated from comma,")