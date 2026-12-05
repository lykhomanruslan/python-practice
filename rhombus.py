while True:
    n=int(input())
    if n%2!=0:
        break
counter=n//2+1
counter_2=1
for i in range(n//2):
    print(" "*counter+"* "*counter_2)
    counter-=1
    counter_2+=1
counter_3=1
counter_4=n//2+1
for k in range(n//2+1):
    print(" "*counter_3+"* "*counter_4)
    counter_3+=1
    counter_4-=1
