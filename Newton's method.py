import math

x = 0.0
tol = 1e-10
max_iter = 100

for k in range(max_iter):
    x_new = -math.exp(x)
    print(k+1, x_new)
    if abs(x_new - x) < tol:
        x = x_new
        break
    x = x_new

print("Approximation:", x)
