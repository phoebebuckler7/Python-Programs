# Question 2

# importing module
import sympy as sp

# using sympy to define the equation (had to rearrange beforehand so that f(x) = 0)
x = sp.symbols('x')
f = sp.sin(x**2+3) - sp.exp(x) + 5*x**3 - 6*x**2 + 4

# using sympy to find the first derivative (f'(x)), needed for Newton-Raphson formula
df = sp.diff(f, x)

# chose starting values
guesses = [-1, 1, 0]

# repeats loop for each starting value
for guess in guesses:
    xn = float(guess)

    for i in range(100): # repeats formula until accurate
        xn1 = xn - f.subs(x, xn)/df.subs(x, xn) # Newton-Raphson formula

        if abs(xn1 - xn) < 0.0000000001: # checks whether difference is insignificant enough to stop the formula
            break # can stop when small enough gap

        xn = xn1 # stores the xn1 value as the new xn value, ready for the next iteration

    print(xn) # prints the approximations for each starting value
