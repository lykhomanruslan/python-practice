def sum_of_digits_recursive(n):
    lst=list(str(n))
    if len(lst)<=1:
        return int(lst[0])
    else:
        return int(sum_of_digits_recursive(n//10))+int(lst[-1])
    
