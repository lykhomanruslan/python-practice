def fibonacci(n):
    lst=[0, 1]
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        while len(lst)<n+1:
            lst.append(lst[-1]+lst[-2])
        return fibonacci(n-1)+fibonacci(n-2)
