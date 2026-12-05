import copy,time
def read_words(file_name):
    file=open(file_name,"r")
    contents=file.readlines()
    file.close()
    return contents
def quicksort(lst):
    if len(lst)<=1:
        return lst
    else:
        pivot=lst[0]
        below=[]
        above=[]
        for i in lst[1:]:
            if i<pivot:
                below.append(i)
            else:
                above.append(i)
        return quicksort(below)+[pivot]+quicksort(above)
def insertionSort(lst):
    for i in range(1,len(lst)):
        key=lst[i]
        j=i-1
        while j>=0 and key<lst[j]:
            lst[j+1]=lst[j]
            j=j-1
        lst[j+1]=key
list_0=read_words("pseudo_words.txt")
list_1=copy.deepcopy(list_0)
list_2=copy.deepcopy(list_0)
list_3=copy.deepcopy(list_0)
start_1=time.time()
out_1=sorted(list_1)
finish_1=time.time()
duration_1=finish_1-start_1
start_2=time.time()
out_2=quicksort(list_2)
finish_2=time.time()
duration_2=finish_2-start_2
start_3=time.time()
insertionSort(list_3)
finish_3=time.time()
duration_3=finish_3-start_3
print(f"Time taken by sorted(): {duration_1:.6f} seconds")
print(f"Time taken by quicksort(): {duration_2:.6f} seconds")
print(f"Time taken by insertionSort(): {duration_3:.6f} seconds")
