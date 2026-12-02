
def squareMiddle(art):

'''
	midValues = []

	for n in art:
		if isinstance(n, (list, tuple)):
			size = len(n)//2
			midValues.append((n[size]**2)*2)
		else:
			midValues.append(n)
'''
	midValues = [(n[len(n)//2]**2)*2 for n in art if isinstance(n, (list, tuple))]

	return midValues

def extractLast(art):
	
'''
	lastvalues = []

	for n in art:
		if isinstance(n, (list, tuple)):
			lastvalues.append(n[-1])
		else:
			lastvalues.append(n)
'''
	lastvalues = [n[-1] for n in art if isinstance(n, (list, tuple))]

	return lastvalues

x = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

last = extractLast(x)
mid = squareMiddle(x)

print(last)
print(mid)