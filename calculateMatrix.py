import numpy

def create_matrix():
    rows=int(input("Enter number of rows:\n"))
    cols=int(input("Enter number of columns:\n"))
    mat=[]
    for row in range(rows):
        nums=input(f"Enter the numbers for row {row+1}:\n")
        digits=nums.split(" ")
        empty=[]
        for i in digits:
            num=int(i)
            empty.append(num)
        mat.append(empty)
    if rows-cols==0:
        return mat
    else:
        return 0

print("Matrix A:")
mat_a=create_matrix()
print("Matrix B:")
mat_b=create_matrix()
if mat_a==0 and mat_b==0:
    print("Both matrices A and B are not square and cannot be inverted.")
elif mat_a==0:
    print("Matrix A is not square and cannot be inverted.")
elif mat_b==0:
    print("Matrix B is not square and cannot be inverted.")
else:
    print("Inverse of matrix A:")
    matrix_a=numpy.array(mat_a)
    A_inv=numpy.linalg.inv(matrix_a)
    print(A_inv)
    print("Inverse of matrix B:")
    matrix_b=numpy.array(mat_b)
    B_inv=numpy.linalg.inv(matrix_b)
    print(B_inv)
    print("Product of A_inv and B_inv:")
    final_result=A_inv@B_inv
    print(final_result)
