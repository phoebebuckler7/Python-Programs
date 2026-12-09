# importing modules
from matplotlib import pyplot as plt
from math import exp

# defining the function
def f(x,y):
    return 2*x**2*y

# defining the exact solution
def yexact(x):
    return exp((2/3)*x**3)

# storing the initial parameters
x0 = 0
y0 = 1
h = 0.05
steps = 20

# assigning the current x and y values
x = x0
y = y0

# creating a list of x and y values
xvalues = [x]
yvalues = [y]

# generates values of x and y iteratively
for i in range(0,steps):
    xnext = x + h
    ynext = y + h*f(x,y)
    print(f"({xnext}, {ynext})") # prints each pairs of x and y values separately
    xvalues.append(xnext)
    yvalues.append(ynext)
    x = xnext # stores the found x value as the new x value, ready for the next value
    y = ynext # same as x but for y

# creates a list for the exact values
exactvalues = []

for x in xvalues:
    exactvalues.append(yexact(x))

plt.plot(xvalues, yvalues, label="Euler's approximation") # plots the Euler's approximation
plt.plot(xvalues, exactvalues, label="Exact solution") # plots the exact solution

plt.legend()
plt.xlabel("x")
plt.ylabel("y")
plt.title("Comparing Euler's Method with the Exact Solution")
plt.show()

# assigning ytrue to the exact value of y at x=1, and the y values found using Euler's approximation to the yestimate
ytrue = yexact(1)
yestimate = y

# finding the percentage error using the formula and printing it
error = 100*((yestimate-ytrue)/ytrue)
print(f"Percentage error: {error:.2f}% (to 2d.p)")


