from functools import reduce

def efficient_barcode(code):
	uniq = set(code)
	if len(uniq) == 1 or ('?' in uniq and len(uniq) == 2):
		return 1
	res = 2
	while res < len(code):
		candidate = "?" * res
		flag = True
		for i in range(len(code)):
			if code[i] != '?':
				# if candidate[i%res] != "?":
				# 	flag  = False
				# 	break
				candidate = candidate[:(i%res)] + code[i] + candidate[(i%res)+1:]
		if check_if_approx_equal(code, (candidate*((len(code)//res)+1))[:len(code)]):
			return res
		res += 1
	return len(code)

def check_if_approx_equal(s1,s2):
	n = len(s1)
	if len(s2) != n:
		return False
	for i in range(n):
		if s1[i] != s2[i] and s1[i] != '?' and s2[i] != '?':
			return False
	return True


with open("input4.txt") as f:
# with open("test4.txt") as f:
	data = f.readlines()

res = 0

# for datum in data:
# 	if datum.endswith('\n'):
# 		datum = datum[:-1]
# 	res += efficient_barcode(datum)
for i in range(len(data)):
	if data[i].endswith('\n'):
		data[i] = data[i][:-1]
	res += efficient_barcode(data[i])

print("1: ",res)

# giant_barcode = sum(data)
giant_barcode = reduce(lambda x, y: x + y, data)

print(efficient_barcode(giant_barcode))
