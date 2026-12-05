def contains_duplicates(lst):
    st=set(lst)
    if len(st)<len(lst):
        return True
    else:
        return False

print(contains_duplicates([1,2,3,4]))
