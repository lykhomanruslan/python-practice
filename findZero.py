import numpy

rows=int(input("Enter number of rows:\n"))
cols=int(input("Enter numbers of colums:\n"))
mat=[]
for row in range(rows):
    nums=input(f"Enter row {row+1}:\n")
    digits=nums.split(" ")
    empty=[]
    for i in digits:
        num=int(i)
        empty.append(num)
    mat.append(empty)
cords=[]
for lst in mat:
    try:
        cord_1=lst.index(0)
        cord_2=mat.index(lst)
        cords.append(int(cord_2))
        cords.append(int(cord_1))
    except ValueError:
        continue
print("Modified matrix:")
if len(cords)!=0:
    for k in range(cols):
        mat[cords[0]][k]=0
    for x in mat:
        x[cords[1]]=0
    print(numpy.array(mat))
else:
    print(numpy.array(mat))
