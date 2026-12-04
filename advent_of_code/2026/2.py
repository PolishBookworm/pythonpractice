def count_distance(data,plane):
	res = 0
	curr = "r"
	curr_index = 0

	for move in data:
		next_index = plane[curr_index+1:].find(move) + curr_index+1
		res += next_index - curr_index
		curr = move
		curr_index = next_index % 6

	return res

with open("input2.txt") as f:
	data = f.readlines()

data = data[0]

# data = "roygbv"
# data = "vbgyor"
# data = "vvvvvv"

plane = "roygbvroygbv"

print(count_distance(data,plane))

# data = "vrvbvg"
# data = "groovyyoyo"

for i in range(len(data)):
	match data[i]:
		case "r":
			data = data[:i] + "a" + data[i+1:]
			# data[i] = "a"
		case "o":
			data = data[:i] + "f" + data[i+1:]
			# data[i] = "f"
		case "y":
			data = data[:i] + "e" + data[i+1:]
			# data[i] = "e"
		case "g":
			data = data[:i] + "d" + data[i+1:]
			# data[i] = "d"
		case "b":
			data = data[:i] + "c" + data[i+1:]
			# data[i] = "c"
		case "v":
			data = data[:i] + "b" + data[i+1:]
			# data[i] = "b"

data = sorted(data)

plane = "afedcbafedcb"

print(count_distance(data,plane))
