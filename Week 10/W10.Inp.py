import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit

data  =np.genfromtxt("curve-data.csv", delimiter=",")
xdata = data [:,0]
ydata = data [:,1]

def cubic_model(x, a, b, c, d):
    return a*(x**3) + b*(x**2) + c*x + d

popt, _ = curve_fit(cubic_model, xdata, ydata)
a, b, c, d = popt

plt.scatter(xdata, ydata, label="Original Data", color="blue", alpha=0.6)
plt.plot(
    xdata,
    cubic_model(xdata, a, b, c, d),
    color="red",
    label=f"Cubic Fit: ${a:.2f}x^3 + {b:.2f}x^2 + {c:.2f}x + {d:.2f}$",
)

plt.legend()
plt.show()

