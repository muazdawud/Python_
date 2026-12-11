
from numpy import loadtxt
import matplotlib.pyplot as plt

data = loadtxt("C:/Users/USER/Downloads/Test.csv", delimiter=',', skiprows=1)

x = data[:,0]
y = data[:,1]

plt.plot(x, y, 'g')
plt.legend("Nottin'", location='southeast')
plt.xlabel('x-axis')
plt.ylabel('y-axis')
plt.grid('on')
plt.show()