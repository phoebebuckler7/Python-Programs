# importing modules needed
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit

# importing data
data = np.genfromtxt("curve-data.csv", delimiter=",")

# seperating the two columns of data into lists
xdata = data[:,0]
ydata = data[:,1]

# defining a cubic curve
def f(x, a, b, c, d):
    return a * x**3 + b * x**2 + c * x + d
    
# fitting the curve and finding the unknown values
fit = curve_fit(f, xdata, ydata)
print(fit[0])

# saving the unknown values as separate variables
a = fit[0][0]
b = fit[0][1]
c = fit[0][2]
d = fit[0][3]

# seeing the function that curve_fit has come up with
print(f"{a}x**3 + {b}x**2 + {c}x + {d}")

# plotting the function alongside the data
plt.scatter(xdata,ydata)
plt.xlabel("X")
plt.ylabel(f"y = {a:.2f}x**3 - {abs(b):.2f}x**2 + {c:.2f}x + {d:.2f} ")
plt.title("Fitting a Cubic Graph onto a Scatter Graph")
plt.plot(xdata, f(xdata, a, b, c, d))
plt.show()
