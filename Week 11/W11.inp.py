import math

# function
def f(x,y):
    return 2*x**2*y
print(f)

# solution to function 
def y_exact(x):
    return math.exp(2/3*x**3)

# initial paramaters
xn = 0
yn = 1
h = 0.05
num_steps = 20

# Euler's
for i in range(num_steps):
    ynext = yn + h * f(xn, yn)
    xnext = xn + h

    xn = xnext
    yn = ynext

# calculations
y_true = y_exact(xn)
perc_error = 100 * ((yn - y_true) / y_true)

# printing of results
print(f"\nAt x = {xn:.1f}")
print(f" Euler's Estimate : {yn:.5f}")
print(f" Exact solution : {y_true:.5f}")
print(f" Percentage error: {perc_error:.5f}%")
