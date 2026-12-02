
PI = 3.1415926535897932384626

def deg2rad(val):

	return (val*PI)/180

def SIN(val):

	return val - ((val**3)/(3*2)) + ((val**5)/(5*4*3*2)) - ((val**7)/(7*6*5*4*3*2))

def COS(val):

	return 1 - ((val**2)/2) + ((val**4)/(4*3*2)) - ((val**6)/(6*5*4*3*2))

def TAN(val):

	return SIN(val)/COS(val)

def CSC(val):

	return 1/SIN(val)

def SEC(val):

	return 1/COS(val)

def COT(val):

	return COS(val)/SIN(val)

x = float(input("Enter an angle in degree "))

temp = x

x = deg2rad(x)

print(f"The sine of angle {temp:g} degrees is: {SIN(x):.4f}")
print(f"The cosine of angle {temp:g} degrees is: {COS(x):.4f}")
print(f"The tangent of angle {temp:g} degrees is: {TAN(x):.4f}")
print(f"The cosecant of angle {temp:g} degrees is: {CSC(x):.4f}")
print(f"The secant of angle {temp:g} degrees is: {SEC(x):.4f}")
print(f"The cotangent of angle {temp:g} degrees is: {COT(x):.4f}")