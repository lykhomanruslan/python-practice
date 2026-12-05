stor={}
def fibonacci_with_memo(n):
    if n in stor:
        return stor[n]
    if n==0:
        stor[n]=0
    elif n==1:
        stor[n]=1
    else:
        stor[n]=fibonacci_with_memo(n-1)+fibonacci_with_memo(n-2)
    return stor[n]

print(fibonacci_with_memo(10))
