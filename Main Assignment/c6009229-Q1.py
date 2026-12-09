# Question 1

# importing modules
import numpy as np
import sympy as sp

# importing data
data = np.genfromtxt("input.csv", delimiter=",")

# separating columns of data
Adata = data[:,0]
Bdata = data[:,1]
Cdata = data[:,2]
Ddata = data[:,3]
Edata = data[:,4]
Fdata = data[:,5]

# splitting column A into separate values, ready for subbing into the equation
a1 = Adata[0]
a2 = Adata[1]
a3 = Adata[2]
a4 = Adata[3]
a5 = Adata[4]

# using sympy to define the equation and sub in the values from column A
x = sp.symbols('x')
f = a1*sp.cos(a2*x+a3) + a4*sp.exp(-a5*x)

# i did this to make my results easier to find, and separate parts
print("(a)")

# subbing 7 into the equation and printing the results
f7 = f.subs(x, 7)
print(f"    (i) f(7) = {f7}")

# finding the second derivative (f''(x)) using sympy and printing the results
derivative2 = sp.diff(f, x, 2)
print(f"    (ii) f''(x) = {derivative2}")

# finding the integration using sympy and printing the results    
integral = sp.integrate(f, (x, sp.pi, 2*(10)**0.5))
print(f"    (iii) The integral of f(x) from pi to 2(10)^0.5 = {integral} = {integral.evalf()} = {integral.evalf(3)} (to 2 d.p)")

# separating parts to the question again
print("(b)")

# creating the matrix of the remaining values using numpy and printing it
A = np.column_stack((Bdata, Cdata, Ddata, Edata, Fdata))
print(f"A = {A}")

# finding A^4 using numpy and printing the results
A4 = np.linalg.matrix_power(A,4)
print(f"(i) A^4 = {A4}")

# finding the determinant of A using numpy and printing the results
detA = np.linalg.det(A)
print(f"(ii) det(a) = {round(detA)}")

# finding the inverse of A using numpy and printing the results
inverseA = np.linalg.inv(A)
print(f"(iii) A^-1 = {inverseA}")

# finding the eigenvalues and eigenvectors using numpy and printing the results
eigenvalues, eigenvectors = np.linalg.eig(A)
eigenvalues = eigenvalues.real # i did this because without it, it had an imaginary part of 0 after every value, which was unneccessary
eigenvectors = eigenvectors.real # same reason as eigenvalues
print(f"(iv) Eignevalues: {eigenvalues}")
print(f"(v) Eigenvectors: {eigenvectors}")
