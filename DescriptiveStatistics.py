
def cMean(val):

	temp = 0

	for i in val:
		temp += float(i)

	return temp/len(val)

def cVariance(val):

	vMean = cMean(val)
	temp = 0

	for i in val:
		i = float(i)
		if i < 0:
			i *= -1
		temp += (i-vMean)**2

	return temp/len(val)

def cStd(val):

	return cVariance(val)**0.5

x = input("Enter a list of Numbers ").split()

mean = cMean(x)
variance = cVariance(x)
std = cStd(x)

print(f"Mean is {mean:g}")
print(f"Variance is {variance:g}")
print(f"Standard Deviation is {std:g}")