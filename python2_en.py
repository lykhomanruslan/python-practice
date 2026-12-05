import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import fsolve
from scipy.special import factorial

# Exercise Set 2
# Task 1

# (a)
def f(x):
    return 1/(x**2+1)

x = np.linspace(0,4)
y = f(x)
plt.plot(x,y)
plt.title(r'Task 1(a): Plot of $f(x) = \frac{1}{x^2+1}$')
plt.xlabel('x')
plt.ylabel('y')
plt.show()

# (b)
f = lambda x: 1/(x + .5)**2 + x # Note that this overwrites the previous function f
# The vector x has already been defined before,
# so we just need to update the function values in y
y = f(x)
plt.plot(x,y)
plt.title(r'Task 1(b): Plot of $f(x) = \frac{1}{(x+0.5)^2}+x$')
plt.xlabel('x')
plt.ylabel('y')
plt.show()

# %% Exercise Set 2
# Task 2
print('\n============= Task 2 =============\n')

# (a)
f = lambda x: x**2-4 # Create an objective function (this overwrites the previous f)
sol1 = fsolve(f,-1) # First solution using initial guess x = -1
sol2 = fsolve(f,1)  # Second solution using initial guess x = 1
print('Part (a):\nSolution using scipy.optimize.fsolve: x =',sol1[0],' or x =',sol2[0])
# Alternative method: we can collect the coefficients of the polynomial
# 1 * x**2 + 0 * x + (-4) into the vector [1,0,-4] and use np.roots
sol = np.roots([1,0,-4])
print('Solution using np.roots:',sol)

# (b)
# We can rewrite the system as y-x+1=0 and y+x-1=0. Let's collect
# the left-hand side into a vector-valued function:
f = lambda x: [x[1]-x[0]+1,x[1]+x[0]-1]
sol = fsolve(f,[0,0])
print('\nPart (b):\nSolution to the system of equations: [x,y] =',sol)

# %% Exercise Set 2
# Task 3
print('\n============= Task 3 =============\n')

T3avec = 1/factorial(np.arange(21))
T3a = np.sum(T3avec) # alternatively: T3a = np.sum([1/factorial(k) for k in range(21)])

T3bvec = np.arange(1,6)**2
T3b = np.prod(T3bvec) # alternatively: T3b = np.prod([k**2 for k in range(1,6)]) 

T3cvec = 500 * (1+np.arange(1,61)/12)
T3c = np.sum(T3cvec) # alternatively: T3c = 500*np.sum([1+k/12 for k in range(1,61)]) 

T3dvec = 500 * 1.03**(np.arange(1,61)/12)
T3d = np.sum(T3dvec) # alternatively: T3d = 500*np.sum([1.03**(k/12) for k in range(1,61)])

print('(a): ',T3a,' (b): ',T3b,' (c):',T3c,' (d):',T3d)

# %% Exercise Set 2
# Task 4
print('\n============= Task 4 =============\n')

# Repetititive tasks where only one parameter changes (in this case "n")
# can be implemented using a "for loop", which repeats the same task
# for different values of the parameter n (in this case n = 0,1,...,6)
for n in range(7):
    p = np.sum([1/16**k * (4/(8*k+1) - 2/(8*k+4) - 1/(8*k+5) - 1/(8*k+6)) for k in range(0,n+1)])
    print('n =',n,', |pi-p(n)| =',np.abs(np.pi-p))