n=int(input("Enter how many Fibonacci numbers to print:\n"))
if n<=0:
    print("You entered an invalid number.")
else:
    if n==1:
        print(0)
    elif n==2:
        print(0)
        print(1)
    else:
        print(0)
        print(1)
        a=0
        b=1
        for i in range(n-2):
            a,b=b,a+b
            print(b)
