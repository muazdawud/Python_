
def run(val):
	if (val > -1) and (val < 1):
		output = 1 - val**3 + val**6 - val**9
		print(output)
	else:
		print("The Input Number must be >= -1 or <= 1.")

x = float(input("Enter a Number "))

run(x)