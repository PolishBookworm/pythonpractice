with open("input1.txt") as f:
	data = f.readlines()

data = map(int, data)

res = [0 for _ in range(1000)]

for num in data:
	res[num] += 1

res = [(i, res[i]) for i in range(1000)]

res = sorted(res, key=lambda x: x[1])

min_start = 0

while res[min_start][1] == 0:
	min_start += 1

print(min_start)

# print(res[-1][0])
# print(res[-2][0])
# print(res[-3][0])

print(res[-1][0]*res[-2][0]*res[-3][0])
print(res[min_start][0]*res[min_start+1][0]*res[min_start+2][0])

