def analyze_nums(lst):
    tple_lst=[]
    for i in lst:
        tple_lst.append(float(i))
    tple=tuple(tple_lst)
    min_v=min(tple)
    max_v=max(tple)
    num=len(tple)
    unique=tuple(sorted(tuple(set(tple))))
    lst_reverse=[]
    for x in tple:
        lst_reverse.insert(0,x)
    reverse=tuple(lst_reverse)
    summ=0
    for k in tple:
        summ+=k
    mean=round(summ/num, 2)
    dic={"min": min_v, "max": max_v, "count": num, "unique": unique, "reversed": reverse, "mean": mean}
    return dic

print(analyze_nums(['1','2','3','4','5','6','7','8','9','1','1','3','4','5']))
