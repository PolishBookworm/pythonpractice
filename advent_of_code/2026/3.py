with open("input3.txt") as f:
# with open("test3.txt") as f:
	data = f.readlines()

res = 0

for i in range(len(data)):
	if data[i].endswith('\n'):
		data[i] = data[i][:-1]
	for j in range(len(data[i])):
		if data[i][j] == ".":
			continue
		for k in range(j+1, len(data[i])):
			if data[i][k] == ".":
				continue
			if i + (k - j) >= len(data):
				break
			if data[i+(k-j)][j] == "#" and data[i+(k-j)][k] == "#":
				res += 1

print("1: ", res)

# now counting only diagonal and will add

res2 = 0

for i in range(len(data)):
	for j in range(len(data[i])):
		if data[i][j] == ".":
			continue
		for k in range(i+1, len(data)):
			for l in range(j+1, len(data[k])):
				if data[k][l] == ".":
					continue

				x1 = i + (l - j)
				y1 = j - (k - i)
				x2 = k + (l - j)
				y2 = l - (k - i)
				x3 =-1
				y3 =-1
				x4 =-1
				y4 =-1

				if y1 >= 0 and x2 < len(data):
					if data[x1][y1] == "#" and data[x2][y2] == "#":
						res2 += 1
				if x3 >= 0 and y4 < len(data[i]):
					if data[x3][y3] == "#" and data[x4][y4] == "#":
						res2 += 1

print("2: ", res + res2)