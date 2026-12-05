rows=int(input("Enter number of rows:\n"))
cols=int(input("Enter number of columns:\n"))
mat=[]
for row in range(rows):
    nums=input(f"Enter the numbers for row {row+1}:\n")
    lst=nums.split(" ")
    digits=[]
    for elem in lst:
        digits.append(int(elem))
    mat.append(digits)
sum_rows=[]
sum_columns=[]
for lst in mat:
    sums=sum(lst)
    sum_rows.append(sums)
for lst in range(rows+1):
    counter=0
    for elem in range(cols-1):
        counter+=mat[elem][lst]
    sum_columns.append(counter)
total_sum=0
for lst in mat:
    for elem in lst:
        total_sum+=elem
print("Row sums:", sum_rows)
print("Column sums:", sum_columns)
print("Total sum:", total_sum)
