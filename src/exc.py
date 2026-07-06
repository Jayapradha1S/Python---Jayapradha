a=int(input("enter:"))
try:
    b=int(10/a)
    print(b)
except (ValueError,ZeroDivisionError):
    print("int above 0 is required")
else:
    print("completed successfully")
finally:
    print("comp")
    